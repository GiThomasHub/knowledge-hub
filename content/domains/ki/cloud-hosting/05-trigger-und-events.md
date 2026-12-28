---
title: Trigger und Events in der Cloud – HTTP, Zeitplan, Webhook, Warteschlange, Datenbank
level: L3
summary: Welche Auslöser eine Cloud-Anwendung starten können, wie du für jeden Fall den passenden wählst und wie du Webhooks und Hintergrundaufgaben mit Signaturprüfung, schneller Antwort, Idempotenz, Wiederholung und Budget absicherst.
competencies: [ki-cld-05]
volatility: mittel
last_verified: 2026-12-01
sources:
  - https://cloud.google.com/scheduler/docs/overview
  - https://cloud.google.com/pubsub/docs/overview
  - https://cloud.google.com/tasks/docs/dual-overview
  - https://docs.aws.amazon.com/scheduler/latest/UserGuide/what-is-scheduler.html
  - https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/welcome.html
  - https://supabase.com/docs/guides/database/webhooks (Database Webhooks = Trigger + pg_net)
  - https://supabase.com/docs/guides/functions/schedule-functions (pg_cron + pg_net)
  - https://supabase.com/docs/guides/functions/auth-headers (Secret Key im Header apikey, geprüft 28.12.2026)
  - https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries (Signaturprüfung)
  - Lektionen automation/trigger-und-cron und automation/unbeaufsichtigt-absichern
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Cloud-Auslöser: HTTP-Anfrage, Zeitplan (Cloud Scheduler, EventBridge Scheduler, pg_cron, GitHub Actions cron), Webhook (fremder Dienst ruft deine URL), Warteschlange/Queue (Pub/Sub, Cloud Tasks, SQS), Speicher-Ereignis (Datei hochgeladen), Datenbank-Ereignis (Supabase Database Webhooks über Trigger und pg_net, Firestore-Trigger); Absicherung: Signatur prüfen (HMAC, z. B. X-Hub-Signature-256), schnell mit 200 antworten und Arbeit in Warteschlange legen, Idempotenz-Schlüssel, Wiederholung mit Backoff, Dead-Letter-Queue, mindestens-einmal-Zustellung erzeugt Duplikate, Budget und Limits für KI-Agenten"
---

:::tldr
Cloud-Anwendungen laufen selten von selbst – sie werden **ausgelöst**: durch eine **HTTP-Anfrage**, einen **Zeitplan**, einen **Webhook** eines fremden Dienstes, eine Nachricht in einer **Warteschlange**, eine hochgeladene **Datei** oder eine Änderung in der **Datenbank**. Für alle gilt dieselbe Grundhaltung: Ereignisse können **doppelt**, **verspätet** oder **gefälscht** ankommen. Darum: **Signatur prüfen**, **schnell antworten** und die Arbeit in eine Warteschlange legen, jede Verarbeitung **[[Idempotenz|idempotent]]** bauen und bei KI-Agenten ein **Budget** setzen.
:::

## Die sechs Auslöser

| Auslöser | Wer startet | Google Cloud | AWS | Supabase / andere |
|---|---|---|---|---|
| **HTTP-Anfrage** | Nutzer, App, anderer Dienst | Cloud Run, Cloud Run functions | Lambda-URL, API Gateway | Edge Functions |
| **Zeitplan** | die Uhr | Cloud Scheduler | EventBridge Scheduler | `pg_cron`, GitHub Actions `schedule` |
| **[[Webhook]]** | ein fremder Dienst (Zahlung, GitHub, Formular) | HTTP-Endpunkt auf Cloud Run | Lambda hinter API Gateway | Edge Function |
| **[[Warteschlange]]** | eine Nachricht von dir selbst | Pub/Sub, Cloud Tasks | SQS, SNS | – |
| **Speicher-Ereignis** | neue Datei im Bucket | Cloud Storage → Eventarc | S3-Ereignis → Lambda | Storage-Webhook |
| **Datenbank-Ereignis** | neue oder geänderte Zeile | Firestore-Trigger | DynamoDB Streams | **Database Webhooks** (Trigger + `pg_net`) |

:::bildlich Türklingel, Wecker, Briefkasten
Ein **HTTP-Aufruf** ist die **Türklingel**: Jemand steht davor und wartet. Ein **Zeitplan** ist der **Wecker**. Ein **Webhook** ist der **Pöstler**, der klingelt, weil er etwas für dich hat. Eine **Warteschlange** ist der **Briefkasten**: Briefe warten, bis du Zeit hast, und gehen nicht verloren, wenn du kurz weg bist.
:::

## Der robuste Webhook in fünf Schritten

```mermaid
sequenceDiagram
  participant D as Fremder Dienst
  participant E as Endpunkt (Funktion)
  participant Q as Warteschlange
  participant W as Worker / Agent
  D->>E: POST /webhook + Signatur
  E->>E: 1. Signatur prüfen
  E->>Q: 2. Auftrag einreihen (mit Ereignis-ID)
  E-->>D: 3. sofort 200 OK
  Q->>W: 4. Auftrag zustellen
  W->>W: 5. Ereignis-ID schon erledigt? → überspringen
```

1. **Signatur prüfen.** Seriöse Absender signieren jede Zustellung mit einem gemeinsamen Geheimnis (z. B. GitHub im Header `X-Hub-Signature-256` als HMAC-SHA256). Ohne gültige Signatur: ablehnen.
2. **Einreihen statt sofort arbeiten.** Lange Arbeit (ein KI-Agent, ein Bericht) gehört in eine Warteschlange.
3. **Schnell antworten.** Absender warten nur kurz und wiederholen sonst – dann kommt dasselbe Ereignis mehrfach.
4. **Wiederholen mit Backoff.** Scheitert die Verarbeitung, versucht die Warteschlange es später erneut; nach mehreren Fehlversuchen landet der Auftrag in einer **Dead-Letter-Queue** zur manuellen Prüfung.
5. **Idempotent verarbeiten.** Die meisten Systeme garantieren «mindestens einmal», nicht «genau einmal». Jede Ereignis-ID wird gespeichert; ein zweiter Durchlauf mit derselben ID bewirkt nichts.

:::falle Offener Endpunkt, teurer Agent
Ein öffentlicher Webhook-Endpunkt ohne Signaturprüfung, hinter dem ein KI-Agent arbeitet, ist eine Einladung: Wer die URL kennt oder errät, kann beliebig viele Läufe auslösen – auf deine Kosten und mit deinen Werkzeugen. Darum immer: Signatur prüfen, **Rate Limit**, **Budget pro Lauf und Tag**, **maximale Instanzen** (Lektion [Unbeaufsichtigt absichern](#/l/automation/unbeaufsichtigt-absichern)).
:::

## Datenbank als Auslöser bei Supabase

**Database Webhooks** sind bei Supabase laut Dokumentation eine komfortable Hülle um normale PostgreSQL-**Trigger** und die Erweiterung **`pg_net`**: Bei `insert`, `update` oder `delete` in einer Tabelle ruft die Datenbank asynchron eine URL oder eine Edge Function auf. Mit **`pg_cron`** plus `pg_net` lassen sich Edge Functions zudem nach Zeitplan starten – ohne separaten Scheduler.

```sql
-- Jeden Montag 06:17 UTC eine Edge Function aufrufen
select cron.schedule('wochenbericht', '17 6 * * 1', $$
  select net.http_post(
    url := 'https://<projekt>.supabase.co/functions/v1/wochenbericht',
    headers := jsonb_build_object('apikey', <secret_key_aus_vault>)
  );
$$);
```

Der Secret Key gehört laut Supabase in den Header `apikey`, nicht als `Bearer` in `Authorization`; die Funktion prüft ihn selbst (Lektion [Edge Functions deployen](#/l/cloud-hosting/edge-functions-deployen)).

:::gem Datei hochladen, Agent startet
Ein bewährtes Muster für KI-Verarbeitung: Nutzer lädt ein PDF in einen Bucket → Speicher-Ereignis legt einen Auftrag in die Warteschlange → ein Worker lässt ein Modell zusammenfassen und schreibt das Ergebnis in die Datenbank → die App zeigt es an. Niemand wartet auf eine offene Verbindung, Fehlversuche werden wiederholt, und die Last lässt sich über die Zahl der Worker steuern.
:::

## Welcher Auslöser wofür?

| Bedarf | Auslöser |
|---|---|
| Nutzer wartet auf Antwort (< wenige Sekunden) | HTTP direkt |
| Nutzer startet lange KI-Verarbeitung | HTTP nimmt an → **Warteschlange** → Worker; Ergebnis per Abfrage oder Benachrichtigung |
| Regelmässiger Bericht, Aufräumen, Synchronisation | **Zeitplan** |
| Ereignis in einem fremden System | **Webhook** mit Signatur |
| Reaktion auf neue Daten | **Datenbank-** oder **Speicher-Ereignis** |

:::berater Im Kundengespräch
Viele Integrationen scheitern nicht an der Logik, sondern am Fehlerfall: Was passiert, wenn der Webhook doppelt kommt, der Agent abstürzt oder der Absender fünf Minuten lang nicht erreichbar ist? Die drei Antworten, die man im Konzept sehen will: **Warteschlange mit Wiederholung**, **idempotente Verarbeitung**, **Alarm bei der Dead-Letter-Queue**. Fehlen sie, ist das System eine Demo, kein Betrieb.
:::

:::spickzettel
- Auslöser: **HTTP · Zeitplan · Webhook · Warteschlange · Speicher · Datenbank**
- Google: Cloud Scheduler, Pub/Sub, Cloud Tasks · AWS: EventBridge Scheduler, SQS · Supabase: `pg_cron`, Database Webhooks (`pg_net`)
- Webhook: **Signatur prüfen → einreihen → sofort 200 → Worker → idempotent**
- «Mindestens einmal» → **Duplikate** sind normal → Ereignis-ID speichern
- Wiederholung mit **Backoff**, danach **Dead-Letter-Queue** mit Alarm
- KI hinter Trigger: **Rate Limit, Budget, max. Instanzen**
:::

:::selbstcheck 3
