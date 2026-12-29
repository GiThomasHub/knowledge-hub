---
title: Supabase und Firebase – Backend-as-a-Service richtig einrichten
level: L2
summary: Was Supabase und Firebase fertig liefern (Datenbank, Login, Dateien, Funktionen), wie sie sich unterscheiden, welche Schlüssel öffentlich sein dürfen und warum Row Level Security bzw. Security Rules über die Sicherheit der ganzen App entscheiden.
competencies: [ki-cld-03]
volatility: hoch
last_verified: 2026-12-01
sources:
  - https://supabase.com/docs/guides/getting-started/api-keys (Publishable und Secret Keys, Ablösung anon/service_role Anfang 2027, geprüft 25.12.2026)
  - https://supabase.com/docs/guides/database/postgres/row-level-security
  - https://supabase.com/kb/faqs/platform/database-only-cost (Gratisplan, Pausieren nach einer Woche)
  - https://supabase.com/docs/guides/platform/regions (Region Zürich)
  - https://firebase.google.com/docs/projects/billing/firebase-pricing-plans (Spark und Blaze)
  - https://cloud.google.com/firestore/pricing (Gratiskontingent Firestore)
  - https://firebase.google.com/docs/firestore/locations (europe-west6 Zürich)
  - https://firebase.google.com/docs/rules
  - Repo knowledge-hub, supabase/migrations/20261126000000_progress.sql und src/config.js
  - https://supabase.com/changelog/45329-breaking-change-tables-not-exposed-to-data-and-graphql-api-automatically (GRANT für neue Tabellen)
  - https://supabase.com/docs/guides/api/securing-your-api (GRANT und RLS, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/platform/billing-on-supabase (Gratisprojekte über alle Organisationen, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/platform/backups (keine automatischen Backups im Gratisplan, geprüft 29.12.2026)
  - https://firebase.google.com/docs/functions/faq-and-troubleshooting (Cloud Functions brauchen Blaze, geprüft 29.12.2026)
  - https://firebase.google.com/docs/storage/faqs-storage-changes-announced-sept-2024 (Cloud Storage braucht Blaze, geprüft 29.12.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Backend-as-a-Service: Supabase (PostgreSQL, Auth, Storage, Edge Functions, Realtime, automatische REST-API, Row Level Security mit Policies und auth.uid(); Publishable Key sb_publishable_ darf öffentlich sein, Secret Key sb_secret_ umgeht RLS und gehört nur auf den Server; anon/service_role werden Anfang 2027 abgelöst; Gratisplan 500 MB, 2 aktive Projekte, Pause nach einer Woche Inaktivität; Region Zürich eu-central-2) vs. Firebase (Firestore als Dokument-Datenbank, Security Rules, Auth, Hosting, Cloud Functions; Spark ohne Kosten vs. Blaze nutzungsbasiert mit Rechnungskonto; Firestore Gratis 1 GiB, 50 000 Lese- und 20 000 Schreibvorgänge pro Tag; Standort europe-west6 Zürich); Lock-in, Vergleichstabelle"
---

:::tldr
**Supabase** und **Firebase** liefern das Backend fertig: Datenbank, Login, Dateispeicher und Funktionen. Der Browser oder die App spricht **direkt** mit ihnen. Darum hängt die Sicherheit an einer Stelle: bei Supabase an **[[Row Level Security]]** (Regeln pro Zeile in PostgreSQL), bei Firebase an den **Security Rules**. Öffentlich darf nur der dafür vorgesehene Schlüssel sein (bei Supabase der **Publishable Key**); der **Secret Key** umgeht alle Regeln und gehört ausschliesslich auf einen Server. Supabase basiert auf **PostgreSQL** und ist damit portabel; Firebase setzt auf **Firestore**, eine proprietäre Dokument-Datenbank mit starker Echtzeit- und Offline-Unterstützung.
:::

## Was beide liefern

| Baustein | Supabase | Firebase |
|---|---|---|
| Datenbank | **PostgreSQL** (relational, SQL) | **Cloud Firestore** (Dokumente, NoSQL) |
| Zugriffsschutz | **Row Level Security**-Policies in SQL | **Security Rules** in eigener Regelsprache |
| Login | Supabase Auth (E-Mail-Link, Passwort, OAuth …) | Firebase Authentication |
| Dateien | Storage (mit Policies) | Cloud Storage for Firebase (nur mit Blaze-Plan) |
| Server-Code | Edge Functions | Cloud Functions for Firebase (nur mit Blaze-Plan) |
| Echtzeit | Realtime auf Tabellenänderungen | Echtzeit-Listener, Offline-Cache in den SDKs |
| API | automatisch aus den Tabellen (REST, Client `supabase-js`) | SDKs für Web, iOS, Android |
| Offenheit | Open Source, selbst hostbar | proprietär, Teil von Google Cloud |

## Supabase: Schlüssel und Row Level Security

Stand 01.12.2026 laut Supabase-Dokumentation:

| Schlüssel | Form | Datenbankrolle | Wo verwenden |
|---|---|---|---|
| **Publishable Key** | `sb_publishable_…` | `anon` bzw. nach Login `authenticated` | Browser, Mobile-App, öffentlicher Code |
| **Secret Key** | `sb_secret_…` | `service_role` – **umgeht RLS** | nur Server, Edge Functions, Worker |

Die älteren Schlüssel `anon` und `service_role` funktionieren noch, werden laut Supabase aber **Anfang 2027 abgelöst** (Stand 25.12.2026; früher war «bis Ende 2026» angekündigt). Wer noch die alten Schlüssel nutzt, stellt jetzt um.

Mit dem Publishable Key ist die Datenbank nur so sicher wie ihre Policies. Beispiel aus diesem Repo – jede Person sieht und ändert nur ihren eigenen Lernstand:

```sql
alter table public.progress enable row level security;

create policy "progress_select_own" on public.progress
  for select using (auth.uid() = user_id);
create policy "progress_update_own" on public.progress
  for update using (auth.uid() = user_id) with check (auth.uid() = user_id);

grant select, update on table public.progress to authenticated;
```

Die letzte Zeile ist neu nötig. **Stand 29.12.2026:** Neue Tabellen im Schema `public` sind für die API nicht mehr automatisch freigegeben: seit dem 30.05.2026 in neuen Projekten, ab dem 30.10.2026 auch in bestehenden. Ein **`GRANT`** legt fest, ob eine Rolle die Tabelle überhaupt ansprechen darf, die Policy, **welche Zeilen** sie sieht. Fehlt der `GRANT`, meldet die API «permission denied for table …» (Code `42501`). Bereits bestehende Tabellen behalten ihre Freigaben.

:::falle Tabelle ohne RLS
Eine Tabelle im öffentlichen Schema ohne aktivierte Row Level Security ist mit dem Publishable Key für **alle** lesbar und je nach Rechten auch schreibbar – der Schlüssel steht ja im Browser. Darum: RLS auf **jeder** Tabelle einschalten, Policies so eng wie möglich schreiben und mit einem zweiten Testkonto prüfen, ob es fremde Daten sieht.
:::

:::gem Den Build auf Secret Keys prüfen
Ein versehentlich ins Frontend gebauter Secret Key ist ein Vollzugriff auf die Datenbank. Eine einfache Gegenprobe nach jedem Build: im Ausgabeordner nach `sb_secret` und `service_role` suchen (`grep -R "sb_secret" dist/`). Es darf nichts gefunden werden.
:::

**Gratisplan** (Stand 29.12.2026): 500 MB Datenbank, zwei aktive Projekte, und Projekte **pausieren nach einer Woche** geringer Aktivität. Für eine Demo, die selten aufgerufen wird, heisst das: Vor dem Termin prüfen, ob das Projekt läuft.

Die Grenze von zwei Projekten zählt über **alle** Organisationen, in denen du Owner oder Admin bist; eine zweite Gratis-Organisation bringt also keinen zusätzlichen Platz. Pausierte Projekte zählen nicht mit. **Automatische Backups gibt es im Gratisplan nicht** – wie du selbst sicherst, steht in der Lektion [Index, Transaktion, Migration](#/l/datenbanken/index-transaktion-migration).

**Region:** Supabase bietet unter anderem «Central Europe (Zurich)» (`eu-central-2`) an.

Wie du eigenen Server-Code zu Supabase bringst, zeigt die Lektion [Edge Functions deployen](#/l/cloud-hosting/edge-functions-deployen).

## Firebase: Spark, Blaze und Security Rules

- **Spark** ist der kostenlose Plan ohne Zahlungsangaben. **Blaze** ist nutzungsbasiert und verbindet das Projekt mit einem Google-Cloud-Rechnungskonto; erst damit stehen bezahlte Google-Cloud-Dienste und höhere Kontingente zur Verfügung.
- **Stand 29.12.2026:** **Cloud Functions** und **Cloud Storage** setzen den Blaze-Plan voraus. Gratiskontingente gelten dort weiter, aber das Projekt braucht ein Rechnungskonto. Wer eine Firebase-App mit Server-Code oder Datei-Uploads plant, ist also nicht rein auf Spark unterwegs.
- **Firestore** hat ein tägliches Gratiskontingent (Stand 01.12.2026): 1 GiB gespeicherte Daten, **50 000 Lese-** und **20 000 Schreibvorgänge pro Tag**. Darüber wird pro Vorgang abgerechnet – eine Abfrage, die tausend Dokumente liest, zählt tausendfach.
- **Standort:** Firestore lässt sich unter anderem in **Zürich** (`europe-west6`) anlegen. Der Standort ist bei der Erstellung zu wählen.
- **Security Rules** legen fest, wer welches Dokument lesen und schreiben darf. Regeln wie «alles erlaubt», wie sie für schnelle Tests verlockend sind, machen die Datenbank öffentlich.

:::bildlich Hotel mit Zimmerkarten
Backend-as-a-Service ist ein Hotel. Der **Publishable Key** ist die Adresse des Hotels – die darf jeder kennen. Die **Policies bzw. Rules** sind die Zimmerkarten: Sie entscheiden, wer welche Tür öffnet. Der **Secret Key** ist der Generalschlüssel des Hauswarts. Den gibt man keinem Gast, und man klebt ihn nicht an die Eingangstür.
:::

## Supabase oder Firebase?

| Wenn … | dann eher |
|---|---|
| Daten mit Beziehungen, Auswertungen, SQL-Know-how, späterer Umzug möglich sein soll | **Supabase** |
| mobile App mit Offline-Betrieb und Echtzeit-Sync, Team kennt Google-Ökosystem | **Firebase** |
| strenge Vorgaben zum Datenstandort | beide mit Region Zürich – Vertrag und Datenfrage separat prüfen (Lektion [Datenfrage Schweiz](#/l/ai-security/datenfrage-schweiz)) |
| Selbst-Hosting als Option wichtig | **Supabase** (Open Source) |

:::berater Im Kundengespräch
«Ist es nicht gefährlich, dass der Browser direkt auf die Datenbank zugreift?» – Nur, wenn die Regeln fehlen. Mit Row Level Security bzw. Security Rules prüft die Datenbank bei **jeder** Anfrage, wer fragt und was diese Person darf. Das ist oft sicherer als ein selbst geschriebenes Backend, in dem eine Prüfung vergessen geht – vorausgesetzt, die Regeln werden getestet und reviewt wie Code.
:::

:::spickzettel
- BaaS = **Datenbank + Login + Dateien + Funktionen** fertig; Browser spricht direkt mit dem Dienst
- Sicherheit = **RLS-Policies** (Supabase) bzw. **Security Rules** (Firebase)
- Supabase: **Publishable Key** öffentlich ok · **Secret Key** umgeht RLS → nur Server; `anon`/`service_role` werden **Anfang 2027** abgelöst
- **RLS auf jeder Tabelle**, mit zweitem Testkonto prüfen; Build nach `sb_secret` durchsuchen
- Neue Tabellen: **`GRANT`** (darf die Rolle ran?) **und Policy** (welche Zeilen?)
- Supabase Gratis: 500 MB, 2 Projekte (über alle Organisationen), **Pause nach 1 Woche**, **keine Backups**; Region **Zürich**
- Firebase: **Spark** (gratis) vs. **Blaze** (nutzungsbasiert, nötig für **Functions** und **Storage**); Firestore gratis **1 GiB, 50 000 Lese-, 20 000 Schreibvorgänge/Tag**; Standort **europe-west6**
- Supabase = PostgreSQL, portabel · Firebase = Firestore, proprietär, stark bei Mobile/Offline
:::

:::selbstcheck 3
