---
title: Kapazität planen und Lasttests – Zahlen statt Bauchgefühl
level: L4
summary: Last aus Nutzerzahlen abschätzen, mit k6 unter Windows gefahrlos testen, Ergebnisse lesen und einem Kunden ehrlich sagen, was die Reserve kostet und was sie nicht abdeckt.
competencies: [ki-skl-04]
volatility: hoch
last_verified: 2026-12-29
sources:
  - https://grafana.com/docs/k6/latest/set-up/install-k6/ (Installation unter Windows, geprüft 29.12.2026)
  - https://grafana.com/docs/k6/latest/using-k6/thresholds/ (Grenzwerte)
  - https://sre.google/workbook/implementing-slos/ (Zielwerte)
  - https://supabase.com/pricing.md (Rechenstufen, geprüft 29.12.2026)
  - https://owasp.org/projects/api-security-project (API4 unbegrenzter Ressourcenverbrauch)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Kapazitätsplanung kleiner Apps: Anfragen pro Sekunde aus Nutzerzahlen schätzen, Spitzenfaktor, Lasttest mit k6 unter Windows (winget), Smoke, Last, Stress, Spike, Schwellen p95 und Fehlerquote, nur eigene Systeme und Testumgebung, Rate Limiting, Kosten in CHF"
---

:::tldr
Schätze die **Spitzenlast**, lege **vorher** fest, was «gut genug» heisst, und teste in der **Testumgebung** mit wachsender Last, bis ein Grenzwert reisst. So weisst du, wo die erste Grenze liegt – und was sie verschiebt.
:::

## Last abschätzen

Beispiel Buchungsportal eines Vereins:

| Annahme | Wert |
|---|---|
| Personen, die beim Anmeldestart kommen | 600 |
| Zeitfenster | 5 Minuten (300 s) |
| Anfragen pro Person | 20 |
| Durchschnitt | 600 × 20 / 300 = **40 pro Sekunde** |
| Spitzenfaktor (Annahme) | 3 → **rund 120 pro Sekunde** |

:::gem Der Anmeldestart ist der wahre Test
Die Tageslast ist harmlos. Gefährlich ist der **gemeinsame Moment**: Ticketverkauf, Kursanmeldung, Newsletter mit Link. Frag immer: «Wann kommen alle gleichzeitig?»
:::

## Vorher festlegen, was genügt

Ohne Ziel ist jeder Test «ganz gut». Beispiel: **p95 unter 800 ms** und **weniger als 1 % Fehler** bei 120 Anfragen pro Sekunde.

## Testen mit k6

Installation in PowerShell:

```powershell
winget install k6 --source winget
```

Datei `last.js`:

```javascript
import http from 'k6/http';
import { sleep } from 'k6';

export const options = {
  stages: [
    { duration: '1m', target: 20 },
    { duration: '3m', target: 150 },
    { duration: '1m', target: 0 },
  ],
  thresholds: {
    http_req_duration: ['p(95)<800'],
    http_req_failed: ['rate<0.01'],
  },
};

export default function () {
  http.get('https://test.example.ch/kurse');
  sleep(1);
}
```

```powershell
k6 run .\last.js
```

`target` sind **gleichzeitige virtuelle Benutzer**, nicht Anfragen pro Sekunde. Jeder wartet auf die Antwort und dann eine Sekunde: Bei 0,2 Sekunden Antwortzeit ergeben 150 Benutzer rund 125 Anfragen pro Sekunde. Wird der Server langsamer, sinkt die Rate – prüfe sie darum im Ergebnis.

| Testart | Frage |
|---|---|
| **Smoke** (1–2 Benutzer) | läuft das Skript? |
| **Last** | hält die erwartete Spitze? |
| **Stress** | wo bricht es? |
| **Spike** | was passiert bei plötzlichem Ansturm? |

:::falle Fremde oder produktive Systeme testen
Ein Lasttest sieht für den Empfänger wie ein Angriff aus. Teste **nur eigene** Systeme, in der **Testumgebung**, und lies vorher die Bedingungen deiner Anbieter. Pass auf Kosten auf: Jede Anfrage kann Verbrauch auslösen, und echte E-Mails oder Zahlungen dürfen nicht ausgelöst werden.
:::

## Ergebnis lesen

Schau während des Tests auf **beide** Seiten: k6 zeigt Antwortzeiten und Fehler, das Dashboard des Anbieters CPU, Speicher und Verbindungen. Was zuerst voll ist, ist der Engpass. Ändere **eine** Sache und teste erneut.

```mermaid
flowchart LR
  A[Ziel festlegen] --> B[Testen] --> C[Engpass finden] --> D[Eine Änderung] --> B
```

## Schutz statt nur Grösse

Gegen Missbrauch und Fehler in Schleifen hilft keine grössere Maschine. Begrenze Anfragen pro Person und Zeit (**[[Rate Limiting]]**, Antwort `429`), Seitengrössen, Upload-Grössen und Ausgaben. «Unbegrenzter Ressourcenverbrauch» steht in der OWASP-Liste der API-Risiken.

## Kosten ehrlich rechnen

Wechsel von Micro auf Medium bei Supabase: USD 50 mehr pro Monat, mit 0.87 rund **CHF 44** (Stand 29.12.2026). Wird die Reserve nur an zwei Tagen im Jahr gebraucht, lohnt es sich zu prüfen, ob du die Stufe **kurz vorher** hochsetzt und danach zurück – inklusive Test, dass der Wechsel und der kurze Unterbruch passen.

:::bildlich Brücke mit Gewichtstafel
Man wartet nicht, bis die Brücke nachgibt. Man rechnet, was darüberfährt, belastet sie zur Probe und schreibt die Grenze an.
:::

:::berater
Verkaufe kein «skaliert unbegrenzt». Sag: «Getestet bis 120 Anfragen pro Sekunde mit p95 von x ms. Darüber ist zuerst die Datenbank voll.» Ein geprüfter Satz mit Grenze ist mehr wert als ein Versprechen ohne.
:::

:::spickzettel
- Spitze schätzen: Personen × Anfragen / Sekunden × Spitzenfaktor
- Ziel **vor** dem Test: p95 und Fehlerquote
- k6: `winget install k6`, Schwellen im Skript
- Nur eigene Testsysteme
- Eine Änderung je Durchlauf
- Limits schützen, Grösse allein nicht
:::

:::selbstcheck 3
:::
