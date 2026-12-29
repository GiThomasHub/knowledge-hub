---
title: Zugriffsrechte bauen – Rollen, Mandanten und Row Level Security
level: L3
summary: Wie du Rechte dort durchsetzt, wo die Daten liegen – Regeln je Operation, Rollen und Mandanten, die typischen Umgehungen über Views und Funktionen und Tests mit zwei Konten.
competencies: [ki-auth-03]
volatility: mittel
last_verified: 2026-12-29
sources:
  - https://supabase.com/docs/guides/database/postgres/row-level-security (Policies, Views, security definer, Tests, geprüft 29.12.2026)
  - https://www.postgresql.org/docs/current/ddl-rowsecurity.html (Standard-Verbot, Besitzer und BYPASSRLS)
  - https://www.postgresql.org/docs/current/sql-createpolicy.html (USING und WITH CHECK)
  - https://www.postgresql.org/docs/14/ddl-rowsecurity.html (permissive mit ODER, restriktive mit UND)
  - https://supabase.com/docs/guides/api/securing-your-api (GRANT und RLS, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/api/custom-claims-and-role-based-access-control-rbac (Rollen im Token)
  - https://supabase.com/docs/guides/auth/auth-mfa (MFA in Policies verlangen)
  - https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html (standardmässig verbieten)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Zugriffsrechte mit PostgreSQL Row Level Security in Supabase: GRANT plus Policy, USING und WITH CHECK je Operation, TO authenticated, permissive und restriktive Policies, Rollen und Mandanten mit Mitgliedschaftstabelle, security definer Funktion in privatem Schema gegen Rekursion, Views mit security_invoker, user_metadata nie für Rechte, Secret Key umgeht RLS, Tests mit zwei Konten und erwarteten Fehlschlägen"
---

:::tldr
Prüfe Rechte **dort, wo die Daten liegen**, nicht nur in der Oberfläche. Grundsatz: **alles verboten, was nicht ausdrücklich erlaubt ist.** Bei PostgreSQL heisst das: [[Row Level Security]] einschalten, je Operation eine enge Regel schreiben und mit **zwei Konten** beweisen, dass das Falsche wirklich scheitert.
:::

## Zwei Schlösser: GRANT und Policy

| Schloss | Frage | Werkzeug |
|---|---|---|
| Erstes | Darf diese Rolle die Tabelle überhaupt ansprechen? | `grant` / `revoke` |
| Zweites | Welche **Zeilen** darf sie sehen oder ändern? | Policy (`create policy`) |

Ist Row Level Security aktiv und keine Policy vorhanden, sieht eine normale Rolle **keine Zeile**. Das ist richtig so: erst verboten, dann gezielt erlauben.

## Je Operation eine Regel

| Operation | `using` (welche bestehenden Zeilen) | `with check` (wie die neue Zeile aussehen darf) |
|---|---|---|
| `select` | ja | – |
| `insert` | – | ja |
| `update` | ja | ja |
| `delete` | ja | – |

Ein `update` braucht bei Supabase zusätzlich eine `select`-Policy. Fehlt bei `update` das `with check`, gilt die `using`-Bedingung auch für die neue Zeile. Schreib beides trotzdem hin, dann sieht man die Absicht.

```sql
create table public.aufgabe (
  id        bigint generated always as identity primary key,
  firma_id  uuid not null,
  titel     text not null
);
alter table public.aufgabe enable row level security;
grant select, insert, update, delete on public.aufgabe to authenticated;
```

Mit `to authenticated` sagst du, für welche Rolle eine Policy gilt. Ohne Angabe gilt sie für alle, auch für anonyme Anfragen.

## Rollen und Mandanten

Eine [[Mandantenfähigkeit|mandantenfähige]] App bedient mehrere Firmen aus **einer** Datenbank. Niemand darf je die Zeilen einer anderen Firma sehen. Dazu kommt eine Tabelle, die sagt, wer wo welche Rolle hat:

```sql
create table public.mitglied (
  firma_id uuid not null,
  user_id  uuid not null references auth.users (id) on delete cascade,
  rolle    text not null check (rolle in ('leitung', 'team')),
  primary key (firma_id, user_id)
);
create index on public.mitglied (user_id);
alter table public.mitglied enable row level security;

create schema if not exists private;

create function private.meine_firmen(nur_leitung boolean default false)
returns setof uuid
language sql stable security definer
set search_path = ''
as $$
  select firma_id from public.mitglied
  where user_id = (select auth.uid())
    and (not nur_leitung or rolle = 'leitung')
$$;

revoke execute on function private.meine_firmen(boolean) from public;
grant usage on schema private to authenticated;
grant execute on function private.meine_firmen(boolean) to authenticated;

create policy "team liest" on public.aufgabe for select to authenticated
  using (firma_id in (select private.meine_firmen()));
create policy "team erfasst" on public.aufgabe for insert to authenticated
  with check (firma_id in (select private.meine_firmen()));
create policy "team aendert" on public.aufgabe for update to authenticated
  using (firma_id in (select private.meine_firmen()))
  with check (firma_id in (select private.meine_firmen()));
create policy "leitung loescht" on public.aufgabe for delete to authenticated
  using (firma_id in (select private.meine_firmen(true)));
```

:::bildlich Bürogebäude mit Empfang
Alle Firmen sind im selben Gebäude (eine Datenbank). Der Empfang schaut im **Mieterverzeichnis** nach (`mitglied`), welche Stockwerke zu deinem Badge gehören. Die Kontrolle steht an jeder Stockwerktür, nicht nur auf dem Wegweiser in der Lobby (Oberfläche).
:::

Warum die Funktion? Eine Policy, die direkt in einer anderen geschützten Tabelle nachschaut, kann in eine Schleife geraten (`infinite recursion detected in policy`). Eine **`security definer`**-Funktion läuft mit den Rechten ihres Besitzers und durchbricht das. Darum gelten für sie strenge Regeln: in einem Schema, das die API **nicht** freigibt, mit leerem `search_path`, ausgeschriebenen Tabellennamen und einer Bedingung auf `auth.uid()`.

## Die typischen Umgehungen

:::falle View gibt alles preis
Eine View läuft standardmässig mit den Rechten ihres Erstellers und **umgeht** damit meist die Policies. Ab PostgreSQL 15 setzt du `with (security_invoker = true)`; sonst gehört die View in ein nicht freigegebenes Schema.
:::

:::falle Rolle im falschen Feld
`user_metadata` kann jede angemeldete Person **selbst ändern**. Steht dort `rolle: admin`, macht sich jeder zum Admin. Rechte gehören in eine eigene Tabelle oder in `app_metadata`, das nur der Server setzt.
:::

- **[[Secret Key]] / `service_role`:** umgeht RLS vollständig. Code, der ihn nutzt, muss selbst prüfen, wer fragt.
- **Veraltete Token:** Liest eine Policy die Rolle aus dem [[JWT]] (z. B. per Auth Hook gesetzt), wirkt ein Entzug erst beim nächsten erneuerten Token. Eine Nachschau in der Tabelle wie oben wirkt sofort.
- **Dateien:** Der Speicher für Dateien braucht **eigene** Policies.

## Zusätzlich MFA verlangen

Eine **restriktive** Policy gilt **zusätzlich** zu den erlaubenden. Erlaubende Policies werden mit ODER verknüpft, restriktive mit UND:

```sql
create policy "loeschen nur mit MFA" on public.aufgabe
  as restrictive for delete to authenticated
  using ((select auth.jwt()->>'aal') = 'aal2');
```

`aal2` heisst: In dieser Session wurde ein zweiter Faktor geprüft.

## Tempo

- Jede Spalte indexieren, nach der eine Policy filtert (`firma_id`, `user_id`). Ein Primärschlüssel `(firma_id, user_id)` hilft beim Suchen nach `user_id` allein nicht.
- `(select auth.uid())` statt `auth.uid()` schreiben: PostgreSQL wertet den Ausdruck dann einmal pro Abfrage aus statt pro Zeile.

## Beweisen statt glauben

Lege zwei Testkonten in **zwei** Firmen an und prüfe vor allem, was **nicht** gehen darf:

| Versuch als Konto B auf Daten von Firma A | Erwartet |
|---|---|
| lesen | 0 Zeilen |
| einfügen mit `firma_id` von A | Fehler `42501` |
| ändern oder löschen | **kein Fehler**, aber 0 Zeilen betroffen |
| eigene Zeile nach Firma A verschieben | Fehler `42501` |

:::gem Stille ist kein Beweis
Ein verbotenes `update` meldet keinen Fehler, es trifft einfach nichts. Ein Test, der nur «kein Absturz» prüft, ist wertlos. Hänge `returning` an und kontrolliere danach, dass die Zielzeile **unverändert** ist.
:::

:::falle Im SQL Editor getestet
Im SQL Editor arbeitest du als `postgres`. Diese Rolle umgeht RLS – du siehst alles und glaubst, die Policy sei kaputt oder egal. Wechsle zum Testen die Rolle:
:::

```sql
begin;
set local role authenticated;
-- ID von Testkonto B einsetzen
set local request.jwt.claim.sub = '00000000-0000-0000-0000-00000000000b';
select * from public.aufgabe;  -- darf nur Zeilen der eigenen Firma zeigen
rollback;
```

Für die Dauer lohnen sich automatische Tests mit `supabase test db`, damit eine spätere Migration keine Regel unbemerkt aufweicht.

:::berater
Lass dir vor dem Programmieren eine **Rechtematrix** auf einer Seite bestätigen: Rollen in den Spalten, Aktionen in den Zeilen. Sie ist Anforderung, Testplan und Abnahmeprotokoll zugleich. Fehlt sie, streitet man später darüber, ob ein Verhalten ein Fehler ist.
:::

:::spickzettel
- **GRANT** (Tabelle ansprechen) + **Policy** (welche Zeilen); ohne Policy: nichts
- `using` = bestehende Zeilen, `with check` = neue Werte; Rolle mit `to` nennen
- Mandanten: Mitgliedschaftstabelle + `security definer` im **privaten** Schema
- Umgehungen: **Views**, `user_metadata`, **Secret Key**, alte Token
- Testen: zwei Konten, **erwartete Fehlschläge**, nicht im SQL Editor als `postgres`
:::

:::selbstcheck 3
:::
