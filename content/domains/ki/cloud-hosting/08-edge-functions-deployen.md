---
title: Edge Functions deployen – was wo läuft und was die Befehle tun
level: L2
summary: Warum eine App mit statischer Seite und Supabase drei getrennte Auslieferungswege hat, was supabase functions deploy genau macht, was die Optionen --remote, --use-api und --no-verify-jwt bewirken und wie du das Ergebnis prüfst.
competencies: [ki-cld-09]
volatility: hoch
last_verified: 2026-12-28
sources:
  - https://supabase.com/docs/reference/cli (functions deploy, functions list, secrets set, link; geprüft 28.12.2026)
  - https://supabase.com/docs/guides/local-development/cli/migrating-to-v3 (Optionen und Rückfrage in v3, geprüft 28.12.2026)
  - https://github.com/supabase/cli/releases/tag/v3.0.0 (Version 3 vom 02.11.2026)
  - https://supabase.com/docs/guides/functions/deploy (Deploy, config, GitHub Actions)
  - https://supabase.com/docs/guides/functions/quickstart (Deploy ohne Docker)
  - https://supabase.com/docs/guides/functions/quickstart-dashboard (Editor im Dashboard, keine Versionskontrolle)
  - https://supabase.com/docs/guides/functions/auth-headers (was verify_jwt prüft, geprüft 28.12.2026)
  - https://supabase.com/docs/guides/functions/auth (Funktionen absichern)
  - https://supabase.com/docs/guides/functions/secrets (Secrets setzen, gelten sofort)
  - https://supabase.com/docs/guides/functions/limits (Laufzeitgrenzen, geprüft 28.12.2026)
  - https://supabase.com/docs/guides/functions/development-tips (Ordner _shared)
  - https://supabase.com/docs/guides/functions/cors (CORS und Preflight, geprüft 29.12.2026)
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS (Funktionsweise von CORS)
  - https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages
prompts: [mehr, einfach, beispiele, pruef-mich, finde-den-fehler]
prompt_context: "Supabase Edge Functions deployen: statische Seite auf GitHub Pages, App im Browser, Datenbank mit RLS, Edge Functions als Server-Code; drei Auslieferungswege (Merge/GitHub Actions, Migration im SQL Editor oder supabase db push --remote, supabase functions deploy); CLI v3 seit 02.11.2026 mit --remote statt --project-ref und Rückfrage vor jedem Deploy (Standard Nein, --yes in CI); --use-api ohne Docker, --no-verify-jwt bzw. verify_jwt in config; verify_jwt ersetzt keine eigene Prüfung; Secrets mit supabase secrets set; Funktionen laufen nur auf Aufruf; _shared-Ordner; Windows"
---

:::tldr
Eine App aus statischer Seite und Supabase hat **drei Teile, die getrennt ausgeliefert werden**: die Oberfläche (per Merge), die Datenbank (per Migration) und die **Server-Funktionen** (per `supabase functions deploy`). Dieser Befehl lädt den Code aus deinem **lokalen Ordner** zu Supabase und ersetzt die laufende Version. An den Daten ändert er nichts. Er ist nur nötig, wenn sich etwas unter `supabase/functions/` geändert hat.
:::

## Was wo läuft

Als Beispiel dient eine kleine Todo-App: Oberfläche auf GitHub Pages, Daten bei Supabase, dazu ein Abgleich mit GitHub, der einen geheimen Token braucht.

| Ort | Was dort läuft | Beispiel |
|---|---|---|
| **GitHub Pages** | nichts – liefert nur Dateien aus | HTML, CSS, JavaScript |
| **Browser** | die App selbst | Ansichten, Sortieren, Eingaben prüfen |
| **Supabase: Datenbank, Login, Dateien** | läuft ohne eigenen Server-Code | Todo speichern, anmelden |
| **Supabase: [[Edge Function|Edge Functions]]** | dein eigener Server-Code | GitHub abfragen, Sprachmodell aufrufen |

```mermaid
flowchart LR
  P["🌐 GitHub Pages<br/>liefert Dateien"] --> B["👤 Browser<br/>hier läuft die App"]
  B -- "Todo speichern" --> D[("Datenbank<br/>mit RLS")]
  B -- "Abgleich starten" --> F["⚙️ Edge Function<br/>kennt den Token"]
  F -- "mit geheimem Token" --> G["GitHub"]
  F --> D
```

**Nicht alles bei Supabase ist also eine Funktion.** Ein normales Todo schreibt der Browser direkt in die Datenbank; [[Row Level Security]] entscheidet, ob er darf. Eine Funktion brauchst du vor allem aus zwei Gründen:

1. **Geheimnisse.** Ein Token oder API-Schlüssel im Browser-Code ist für alle lesbar. Die Funktion verwendet ihn auf dem Server und gibt nur das Ergebnis zurück.
2. **Erreichbarkeit von aussen.** Ein fremder Dienst braucht eine Adresse, die antwortet, auch wenn dein Browser zu ist.

:::bildlich Restaurant mit Küche
**GitHub Pages** ist die gedruckte Speisekarte: für alle gleich, sie kocht nichts. Der **Browser** ist der Gast am Tisch. Die **Datenbank** ist das Regal mit Schliessfächern, an das jeder Gast selbst geht – aber nur an sein eigenes Fach (Row Level Security). Die **Edge Function** ist die Küche: Dort liegt das Geheimrezept, der Gast sieht nur den fertigen Teller. **Deployen** heisst, der Küche das neue Rezept zu bringen. Die neue Speisekarte allein ändert nichts am Essen.
:::

## Drei Teile, drei Wege

| Was hat sich geändert? | Ordner (üblich) | So wird es ausgeliefert |
|---|---|---|
| Oberfläche | z. B. `src/` | Merge auf `main`, ein Workflow veröffentlicht auf GitHub Pages |
| Tabellen, Spalten, Zugriffsregeln | `supabase/migrations/` | [[Migration]]: `supabase db push --remote` oder die SQL-Datei im **SQL Editor** ausführen |
| Server-Code | `supabase/functions/` | `supabase functions deploy` |

**Kann ich Funktionen im SQL Editor deployen?** Nein. Der SQL Editor führt SQL in der **Datenbank** aus. Edge Functions sind TypeScript-Programme **ausserhalb** der Datenbank. Im Dashboard gibt es dafür einen eigenen Bereich «Edge Functions» mit Editor. Für einen ersten Versuch ist er praktisch, für ein Projekt in Git nicht: Laut Supabase hat er **keine Versionskontrolle**, und «Deploy updates» überschreibt die laufende Version. Was dort geändert wird, fehlt im Repo und verschwindet beim nächsten Deploy.

**Reihenfolge bei einem Update:** zuerst die Migration, dann Funktionen und Oberfläche. So findet neuer Code die Spalten vor, die er braucht. Voraussetzung ist, dass die Migration abwärtskompatibel ist, also nur ergänzt.

## Der Deploy Schritt für Schritt

Die Befehle sind in PowerShell und WSL gleich. Stand 28.12.2026, Supabase-CLI Version 3 (`supabase --version`):

```bash
git switch main
git pull
supabase login
supabase functions deploy github-sync --use-api --remote=<projekt-ref>
supabase functions list --remote=<projekt-ref>
```

| Befehl | Was er genau tut |
|---|---|
| `git switch main`, `git pull` | holt den gemergten Stand. Deployt wird, was **lokal** liegt – nicht, was auf GitHub steht |
| `supabase login` | verbindet das Programm auf deinem PC mit deinem Supabase-Konto |
| `supabase functions deploy <name>` | packt den Code dieser Funktion samt Importen, lädt ihn hoch und ersetzt die laufende Version. **Ohne Namen** werden alle Funktionen im Ordner deployt |
| `supabase functions list` | zeigt die Funktionen im Projekt, ändert nichts |

Vor dem Hochladen zeigt die CLI das Ziel und fragt nach. **Die Vorgabe ist Nein** – wer nur Enter drückt, hat nichts deployt.

### Die Optionen

| Option | Bedeutung |
|---|---|
| `--remote=<projekt-ref>` | in welches Projekt deployt wird. Der Ref ist der erste Teil der Projekt-Adresse und **kein Geheimnis**. Nach `supabase link` kann die Option entfallen |
| `--use-api` | Supabase packt den Code auf seinen Servern, darum braucht es **kein Docker** |
| `--no-verify-jwt` | schaltet für diese Funktion die vorgelagerte Prüfung der Anmeldung aus (nächster Abschnitt) |
| `--prune` | **löscht** Funktionen im Projekt, die lokal nicht existieren – nur bewusst einsetzen |
| `--yes` | bestätigt die Rückfrage, nötig in Skripten und CI |

:::falle Anleitungen für Version 2
Am 02.11.2026 erschien Version 3 der CLI. `--project-ref` und `--linked` funktionieren noch, gelten aber als veraltet und werden durch **`--remote`** ersetzt. Wichtiger: Datenbank-Befehle wie `supabase db push` zielen ohne `--remote` neu auf die **lokale** Test-Datenbank. Wer die alte Zeile kopiert, sieht keine Wirkung in der Cloud. Und eine Pipeline ohne `--yes` bricht ab.
:::

## Wer darf die Funktion aufrufen?

Vor jeder Funktion sitzt eine Prüfung der Plattform, **`verify_jwt`**. Sie ist standardmässig **an** und lehnt Aufrufe ohne gültige `Authorization`-Angabe mit **401** ab, bevor dein Code startet. Ein [[JWT]] ist der signierte Ausweis, den eine Person nach dem Login erhält.

| Wer ruft auf? | `verify_jwt` | Wer prüft? |
|---|---|---|
| deine App, Person ist angemeldet | **an** lassen | Plattform prüft die Signatur, dein Code die Rechte |
| fremder Dienst ohne Supabase-Login ([[Webhook]], KI-Connector) | **aus** | **dein Code** prüft Signatur oder eigenen Schlüssel |

Dauerhaft gehört die Einstellung in die Konfigurationsdatei im Repo, dann kann sie beim nächsten Deploy niemand vergessen:

```toml
# supabase/config.toml
[functions.webhook-zahlung]
verify_jwt = false      # prüft die Signatur des Zahlungsanbieters selbst
```

:::falle Prüfung ausgeschaltet, keine eigene gebaut
Mit der Option ist die Funktion für **das ganze Internet** offen. Das ist richtig, wenn dein Code als Erstes selbst prüft, wer anfragt – und gefährlich, wenn die Option nur gesetzt wurde, «damit der Fehler 401 verschwindet». Verschwindet ein 401 erst mit dieser Option, lautet die nächste Frage immer: Wo prüft jetzt mein Code?
:::

:::gem «An» heisst nicht «sicher»
`verify_jwt` lässt laut Supabase aus Gründen der Umstellung auch **Publishable und Secret Keys** durch. Der Publishable Key steht aber öffentlich im Browser. Die Prüfung sagt also nicht, dass eine **angemeldete Person** anfragt. Jede Funktion muss selbst feststellen, wer das ist und was er darf.
:::

## CORS: wenn der Browser die Funktion aufruft

Liegt die Oberfläche auf einer anderen Adresse als die Funktion (z. B. GitHub Pages und `supabase.co`), lässt der Browser die Antwort nur durch, wenn die Funktion diese Herkunft erlaubt. Das Verfahren heisst **CORS**. Oft fragt der Browser zuerst mit einer Vorab-Anfrage (`OPTIONS`, «Preflight»), ob der eigentliche Aufruf erlaubt ist.

```typescript
import { corsHeaders } from 'npm:@supabase/supabase-js@^2/cors'

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS')
    return new Response('ok', { headers: corsHeaders })

  // hier zuerst prüfen, wer anfragt, dann arbeiten
  return Response.json({ ok: true }, { headers: corsHeaders })
})
```

Den Import `corsHeaders` gibt es ab `supabase-js` 2.95.0 (Stand 29.12.2026). Die Header gehören an **jede** Antwort, auch an Fehlermeldungen; sonst zeigt der Browser nur einen CORS-Fehler statt deiner Meldung. CORS ist **keine** Zugriffskontrolle: Die Regel gilt im Browser, ein Skript ausserhalb ruft die Funktion trotzdem auf. Wer anfragt, prüft weiterhin dein Code.

## Secrets und Laufzeit

- **Secrets** kommen nicht in den Code, sondern in die Umgebung der Funktion: im Dashboard oder mit `supabase secrets set NAME=wert`. Ein neuer Wert gilt **sofort**, ohne neuen Deploy.
- **Funktionen laufen nur auf Aufruf.** Sie starten, antworten und werden wieder beendet. Ruft niemand auf, passiert nichts. Für Regelmässiges brauchst du einen Zeitplan (Lektion [Trigger und Events](#/l/cloud-hosting/trigger-und-events)).
- **Grenzen** (Stand 28.12.2026): 256 MB Speicher, 2 Sekunden Rechenzeit pro Anfrage, Antwort innert 150 Sekunden; Gesamtdauer 150 Sekunden im Gratisplan, 400 in bezahlten Plänen. Warten auf eine fremde API zählt nicht als Rechenzeit.

:::falle Geteilter Code, nur eine Funktion deployt
Gemeinsame Dateien liegen üblicherweise in `supabase/functions/_shared/`. Der Unterstrich kennzeichnet einen Ordner, der keine eigene Funktion ist; sein Code wird in jede Funktion eingepackt, die ihn importiert. Änderst du dort etwas, müssen **alle** betroffenen Funktionen neu deployt werden – sonst laufen zwei Versionen nebeneinander.
:::

## Hat es geklappt?

1. `supabase functions list` zeigt die Funktion mit neuem Zeitpunkt.
2. Adresse aufrufen: `https://<projekt-ref>.supabase.co/functions/v1/<name>`.

| Antwort | Bedeutung |
|---|---|
| **404**, Funktion nicht gefunden | nicht deployt, falscher Name oder falsches Projekt |
| **401**, bevor dein Code läuft | `verify_jwt` ist an und die Anmeldung fehlt – bei einer Funktion für angemeldete Personen richtig |
| eine Meldung aus **deinem** Code | die Funktion läuft |
| **500** | dein Code ist abgestürzt: Logs im Dashboard ansehen, oft fehlt ein Secret oder die Migration |

**Zurück auf die alte Version:** den früheren Stand aus Git holen und erneut deployen. Auch darum gehört der Code ins Repo.

**Automatisch statt von Hand:** Ein GitHub-Actions-Workflow kann `supabase functions deploy --yes` bei jedem Push auf `main` ausführen. Der Zugangstoken liegt dann als Secret `SUPABASE_ACCESS_TOKEN` bei GitHub. Damit entfällt die häufigste Fehlerquelle: gemergt, aber nicht deployt.

:::berater Im Kundengespräch
«Wir haben es doch gemergt, warum geht es nicht?» – Weil ein Merge nur ausliefert, was ein Automatismus abholt. Frag bei jeder App nach allen drei Wegen: Wie kommen **Oberfläche**, **Datenbankschema** und **Server-Code** in Produktion, und wer macht es? Fehlt bei einem die Antwort, liegt dort der nächste Ausfall. Typischer Einwand: «Statische Seite, da gibt es doch keinen Server.» – Doch, sobald ein geheimer Schlüssel im Spiel ist. Er steht nur bei einem anderen Anbieter.
:::

:::spickzettel
- **Pages** liefert aus · **Browser** führt aus · **Datenbank** speichert mit RLS · **Edge Function** = eigener Server-Code
- Drei Wege: **Merge** (Oberfläche) · **Migration / SQL Editor** (Datenbank) · **`functions deploy`** (Server-Code)
- Deployt wird der **lokale** Stand → zuerst `git pull`; Daten bleiben unberührt
- CLI v3: **`--remote`** statt `--project-ref`, Rückfrage mit Vorgabe **Nein**, `--yes` in CI
- `--use-api` = ohne Docker · Projekt-Ref ist **kein** Geheimnis
- `--no-verify-jwt` nur, wenn **dein Code selbst prüft**; auch mit `verify_jwt` prüft der Code die Rechte
- Secrets: `supabase secrets set`, gelten sofort · Funktionen laufen **nur auf Aufruf**
- Aufruf aus dem Browser: **CORS**-Header und `OPTIONS` behandeln · CORS ersetzt **keine** Prüfung
- `_shared` geändert → **alle** betroffenen Funktionen deployen
:::

:::selbstcheck 3
