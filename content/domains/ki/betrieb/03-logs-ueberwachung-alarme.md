---
title: Logs, Überwachung und Alarme
level: L3
summary: Von aussen prüfen, Fehler sammeln und Logs lesen – was du misst, welcher Alarm jemanden wecken darf, was nie in ein Log gehört und wo die Grenzen der Gratisangebote liegen.
competencies: [ki-ops-03]
volatility: hoch
last_verified: 2026-12-29
sources:
  - https://sre.google/sre-book/monitoring-distributed-systems/ (Alarme und vier Kennzahlen)
  - https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html (was nicht ins Log gehört)
  - https://supabase.com/docs/guides/observability/logs (Aufbewahrung je Plan, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/platform/manage-your-usage/log-drains (Log Drains, Preis, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/observability (Advisors und Berichte)
  - https://supabase.com/docs/guides/platform/cost-control (Ausgabendeckel und Ausnahmen)
  - https://supabase.com/docs/guides/functions/secrets (Schlüssel in Edge Functions)
  - https://uptimerobot.com/pricing/ (Gratisplan, geprüft 29.12.2026)
  - https://sentry.io/pricing.md (Developer-Plan, geprüft 29.12.2026)
  - https://docs.sentry.io/organization/data-storage-location/ (Datenregion EU oder USA)
  - https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows (geplante Workflows, geprüft 29.12.2026)
  - https://status.supabase.com/uptime (Statusmeldungen abonnieren)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Überwachung kleiner Web-Apps: Prüfung von aussen (UptimeRobot), Health-Endpunkt mit Datenbankabfrage als Edge Function, Fehlersammlung mit Sentry (EU-Region wählbar), Supabase-Logs und Advisors, Aufbewahrung Free 1 Tag Pro 7 Tage, vier Kennzahlen Latenz Verkehr Fehler Sättigung, Alarmmüdigkeit, keine Tokens und Personendaten im Log; Windows, Schweiz"
---

:::tldr
Du brauchst drei Blickwinkel: **von aussen** (antwortet die App?), **von innen** (welche Fehler treten auf?) und **im Protokoll** (was ist passiert?). Ein Alarm ist nur dann gut, wenn jemand **jetzt** etwas tun muss. Und ein Log darf nie zur zweiten Datenbank voller Geheimnisse werden.
:::

## Drei Blickwinkel

| Blickwinkel | Frage | Werkzeug (Beispiel) | Gratisgrenze (Stand 29.12.2026) |
|---|---|---|---|
| **von aussen** | Erreichbar? | UptimeRobot | 50 Prüfungen, alle 5 Minuten |
| **Fehler** | Was stürzt ab, wie oft? | Sentry | 5’000 Fehler im Monat, **ein** Benutzer |
| **Protokoll** | Was geschah um 14:02? | Logs im Supabase-Dashboard | Aufbewahrung **1 Tag** (Pro: 7) |

UptimeRobot nennt den Gratisplan auf der Preisseite auch für kommerzielle Projekte geeignet. Solche Bedingungen ändern sich, darum vor dem Einsatz für Kunden nachlesen. Bei Sentry wählst du beim Anlegen, ob die Daten in den **USA oder der EU** liegen; später lässt sich das nicht ändern.

:::bildlich Auto
Die Warnlampe am Armaturenbrett ist der **Alarm**, Tacho und Tankanzeige sind die **Kennzahlen**, der Fehlerspeicher für die Werkstatt ist das **Log**. Niemand liest beim Fahren den Fehlerspeicher – aber ohne ihn sucht die Werkstatt im Dunkeln.
:::

## Ein Lebenszeichen, das etwas beweist

Eine statische Seite auf GitHub Pages antwortet auch dann, wenn die Datenbank steht. Prüfe darum einen Weg, der **durch** die Datenbank geht:

```sql
create table public.lebenszeichen (id int primary key);
alter table public.lebenszeichen enable row level security;
grant select on public.lebenszeichen to anon;
create policy "lesen" on public.lebenszeichen for select to anon using (true);
```

```typescript
import { createClient } from 'npm:@supabase/supabase-js@2'

const keys = JSON.parse(Deno.env.get('SUPABASE_PUBLISHABLE_KEYS')!)

Deno.serve(async () => {
  const db = createClient(Deno.env.get('SUPABASE_URL')!, keys['default'])
  const { error } = await db.from('lebenszeichen').select('id').limit(1)
  if (error) console.error('health', error.code)
  return new Response(error ? 'fehler' : 'ok', { status: error ? 503 : 200 })
})
```

Die Funktion braucht `verify_jwt = false`, damit der Prüfdienst sie ohne Anmeldung aufrufen kann ([Edge Functions](#/l/cloud-hosting/edge-functions-deployen)). Sie gibt bewusst **nur** `ok` oder `fehler` zurück und liest nichts Schützenswertes.

:::gem Auch das Ausbleiben überwachen
Ein nächtlicher Job, der nicht mehr läuft, wirft keinen Fehler – er schweigt. Lass ihn nach jedem erfolgreichen Lauf ein Signal senden und alarmiere, wenn es **fehlt**. Das heisst Heartbeat-Überwachung; je nach Dienst kostet sie extra.
:::

:::falle Überwachung per geplantem GitHub-Workflow
Naheliegend und gratis, aber unzuverlässig: Geplante Läufe können sich bei hoher Last verspäten oder ausfallen. In **öffentlichen** Repos schaltet GitHub sie nach **60 Tagen** ohne Aktivität ab. Die Überwachung schweigt dann, und du glaubst, alles sei gut.
:::

## Was messen

Die vier Kennzahlen aus der Praxis von Google sind ein guter Start:

| Kennzahl | Bedeutet | Beispiel |
|---|---|---|
| **Latenz** | wie lange eine Anfrage dauert | Seite braucht 8 statt 1 Sekunde |
| **Verkehr** | wie viel los ist | plötzlich zehnmal so viele Anfragen |
| **Fehler** | wie viele Anfragen scheitern | 500er nach dem Deploy |
| **Sättigung** | wie voll eine Ressource ist | Datenbank bei 480 von 500 MB |

Bei Supabase helfen dazu die **Advisors** (Sicherheit und Leistung), die auf fehlende Zugriffsregeln oder langsame Abfragen hinweisen.

## Welcher Alarm darf wecken?

| Stufe | Wann | Wie |
|---|---|---|
| **sofort** | Nutzer können nicht arbeiten | SMS, Anruf oder Push |
| **bald** | wird zum Problem, z. B. Speicher zu 80 % | Mail, nächster Arbeitstag |
| **nur notieren** | einzelner Fehler, der sich selbst erholt | Log |

:::falle Alarmmüdigkeit
Wer täglich zwanzig Mails bekommt, liest die einundzwanzigste nicht – das ist die wichtige. Jeder Alarm braucht eine **Handlung**. Fällt dir keine ein, ist es kein Alarm.
:::

Teste jeden Alarm einmal absichtlich. Ein Alarm, der nie ausgelöst hat, ist eine Vermutung.

## Was ins Log gehört – und was nie

| Ja | Nein |
|---|---|
| Zeitpunkt, Funktion, Ergebnis | Passwörter |
| interne Nutzer-ID | Access- und Refresh-Token, Session-IDs |
| Fehlercode, Dauer | API-Schlüssel, Datenbank-Zugangsdaten |
| Kennung zum Verfolgen einer Anfrage | Gesundheitsdaten, Ausweisnummern, ganze Formularinhalte |

`console.log(req.headers)` schreibt den `Authorization`-Header mit – und damit den Ausweis der Person ins Log. Logs sind Daten: Sie brauchen Zugriffsschutz und eine Löschfrist.

## Aufbewahren

Ein Tag reicht nicht, um am Montag zu klären, was am Freitag geschah. Pro verlängert auf sieben Tage. Für länger gibt es **Log Drains**, die die Logs weiterleiten: USD 60 pro Ziel und Projekt im Monat, plus Verbrauch (Stand 29.12.2026). Für kleine Apps ist es meist günstiger, die wenigen wichtigen Ereignisse (Anmeldungen als Admin, Löschungen, Zahlungen) in eine **eigene Tabelle** zu schreiben.

## Kosten sind auch ein Signal

Der **Ausgabendeckel** von Supabase Pro ist standardmässig an, erfasst aber nicht alles: Rechenleistung, Preview Branches, Point-in-Time-Recovery und Log Drains laufen daran vorbei. Schau monatlich auf die Verbrauchsübersicht. Zusätzlich lohnt sich, die Statusmeldungen deiner Anbieter zu **abonnieren** – dann weisst du, ob der Fehler bei dir liegt.

:::berater
Biete Überwachung als **sichtbare Leistung** an: ein Monatsblatt mit Erreichbarkeit, Fehlern und Kosten. Sonst sieht der Kunde nur eine Rechnung für «nichts passiert».
:::

:::spickzettel
- **Aussen, Fehler, Protokoll**
- Lebenszeichen **durch die Datenbank**, nicht nur die Startseite
- Latenz, Verkehr, Fehler, Sättigung
- Jeder Alarm braucht eine **Handlung**; Alarme testen
- Nie ins Log: Passwörter, Token, Schlüssel, heikle Personendaten
- Gratis-Logs: **1 Tag**
:::

:::selbstcheck 3
:::
