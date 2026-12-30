---
title: Kosten und Prompt-Cache im Alltag
level: L3
summary: Was in Claude Code wirklich Geld kostet, welche Handgriffe den Prompt-Cache verwerfen, wann du mit clear, compact oder rewind aufräumst und wie du die Trefferquote nachmisst.
competencies: [ki-cc-08]
volatility: hoch
last_verified: 2026-12-30
sources:
  - https://code.claude.com/docs/en/prompt-caching (abgerufen 30.12.2026)
  - https://code.claude.com/docs/en/costs (abgerufen 30.12.2026)
  - https://code.claude.com/docs/en/context-window (abgerufen 30.12.2026)
  - https://code.claude.com/docs/en/headless (abgerufen 30.12.2026)
  - https://code.claude.com/docs/en/fast-mode (abgerufen 30.12.2026)
  - https://code.claude.com/docs/en/best-practices (btw, Kontext; abgerufen 30.12.2026)
  - https://platform.claude.com/docs/en/about-claude/pricing (abgerufen 30.12.2026)
prompts: [mehr, beispiele, finde-den-fehler, pruef-mich, was-ist-neu]
prompt_context: "Claude Code Kosten und Prompt-Cache, Stand 30.12.2026: Cache-Schichten, was den Cache verwirft (Modellwechsel, Aufwand, Fast Mode, MCP, Compaction) und was nicht (Dateien, CLAUDE.md, Modi, Skills, rewind), TTL je Anmeldeart, promptCacheTtl, /usage, /context, /clear, /compact, /rewind, Subagents, Agent Teams, --max-budget-usd"
---

:::tldr
Claude Code schickt bei **jeder** Anfrage den ganzen Kontext erneut. Bezahlbar macht das der **[[Prompt Caching|Prompt-Cache]]**: Der unveränderte Anfang wird zu einem Bruchteil des Preises gelesen. Wer **Modell, Werkzeuge und Kontext** bewusst wechselt statt nebenbei, spart am meisten.
:::

## Wofür du bezahlst

Eine Anfrage besteht aus drei Schichten, von stabil nach veränderlich:

| Schicht | Inhalt | ändert sich |
|---|---|---|
| Systemprompt | Grundanweisungen, Werkzeugdefinitionen | wenn sich die geladenen Werkzeuge ändern |
| Projektkontext | CLAUDE.md, Auto Memory, allgemeine Regeln | bei neuer Session, `/clear`, `/compact` |
| Gespräch | Nachrichten, Antworten, Werkzeugergebnisse | mit jedem Zug |

Der Cache vergleicht den **Anfang** der Anfrage. Ändert sich weit vorne etwas, muss alles Folgende neu verarbeitet werden. Was neu in den Cache geschrieben wird, kostet bei 5 Minuten Haltbarkeit das **1,25-fache** des Eingabepreises. Gelesen kostet es bei Sonnet und Opus 5.5/5.6 nur **0,05×**, bei Haiku 0,1× (Stand 30.12.2026).

:::bildlich Das Dossier auf dem Tisch
Stell dir einen Berater vor, der vor jeder Antwort das ganze Dossier liest. Liegt es noch aufgeschlagen mit seinen Markierungen da, überfliegt er es in Sekunden – das ist der Cache-Treffer. Tauschst du den Berater (Modell) oder geht er zu lange weg (Haltbarkeit abgelaufen), liest der Nächste wieder alles von vorne, und du bezahlst die volle Lesezeit.
:::

**Rechenbeispiel** (150'000 Tokens Kontext, 5-Minuten-Cache, Annahme 1 USD = 0.86 CHF, ohne Ausgabe):

| Modell | aus dem Cache lesen | neu schreiben |
|---|---|---|
| Sonnet 5.6 | 0.015 USD ≈ **CHF 0.013** | 0.375 USD ≈ **CHF 0.32** |
| Opus 5.6 | 0.03 USD ≈ **CHF 0.026** | 0.75 USD ≈ **CHF 0.65** |

## Was den Cache verwirft – und was nicht

| Verwirft ganz oder teilweise | Lässt ihn intakt |
|---|---|
| Modell wechseln (`/model`, `opusplan`, Skill mit eigenem `model`) | Dateien im Repo bearbeiten |
| [[Aufwand (Effort)|Aufwand]] wechseln (Ausnahmen unten) | CLAUDE.md während der Session ändern |
| Fast Mode ein- oder ausschalten | Berechtigungsmodus wechseln (ausser mit `opusplan`) |
| Werkzeuge ändern, die direkt im Prompt stehen (etwa MCP ohne Tool Search) | Skills und Befehle aufrufen |
| `/compact` und automatische Verdichtung | `/rewind` auf einen früheren Stand |
| Update von Claude Code (nächste neue Session) | [[Subagent]] starten |

Beim Aufwand kommt es aufs Modell an: Ab Opus 5.5, Sonnet 5.5, Haiku 5.5 und Fable 5.1 bleibt der Cache mit API-Key oder Abo standardmässig erhalten. Auf Bedrock, Googles Agent Platform oder über das Claude apps gateway braucht es dafür Claude Code ab v2.1.347.

Eine geänderte CLAUDE.md bricht den Cache nicht – sie **wirkt** aber auch erst nach `/clear`, `/compact` oder Neustart.

:::falle Für die kleine Frage kurz das Modell wechseln
Nach langer Arbeit mit Opus wechselst du für eine Nebenfrage auf Sonnet, «weil es billiger ist». Sonnet hat für dieses Gespräch keinen Cache und liest alles neu: Im Beispiel oben kostet allein das Einlesen rund CHF 0.32 statt CHF 0.026 beim Bleiben. Besser: Modell zu Beginn einer Aufgabe wählen, Nebenfragen mit `/btw`, abgegrenzte Recherche an einen Subagenten mit günstigerem Modell.
:::

## Wie lange der Cache hält

Jeder Treffer setzt die Uhr zurück. Die Standard-Haltbarkeit hängt davon ab, wie du angemeldet bist (Stand 30.12.2026):

| Anmeldung | Hauptgespräch | Subagents und übrige Anfragen |
|---|---|---|
| Abo, innerhalb des Kontingents | 1 Stunde | 5 Minuten |
| API-Key, Bedrock oder andere Cloud, Zusatzverbrauch | **5 Minuten** | 5 Minuten |

Mit API-Key oder Cloud kannst du eine Stunde verlangen: Setting `promptCacheTtl: "1h"` (für Subagents `subagentPromptCacheTtl`, beides ab v2.1.242) oder `ENABLE_PROMPT_CACHING_1H=1` für beides. Das Schreiben kostet dann **2×** statt 1,25×. Es lohnt sich, wenn zwischen deinen Nachrichten oft mehr als fünf Minuten vergehen, nicht bei pausenlosem Arbeiten.

:::gem Die Cache-Uhr in VS Code
Die VS-Code-Erweiterung schätzt im Eingabefeld, wie viele Minuten der Cache noch warm ist. Läuft sie ständig ab, während du liest oder testest, ist die Stunden-Haltbarkeit einen Versuch wert.
:::

## Richtig aufräumen

```mermaid
flowchart TD
  A{Was ist los?} -->|neues Thema| C["/clear"]
  A -->|gleiches Thema, viel Ballast| K["/compact mit Fokus"]
  A -->|Irrweg| R["/rewind"]
  A -->|kurze Nebenfrage| B["/btw"]
  A -->|viel zu durchsuchen| S["Subagent"]
```

- **`/clear`** kostet selbst nichts. Die nächste Anfrage enthält nur noch die Startinhalte (Systemprompt, Memory, CLAUDE.md, Werkzeugnamen) – das sind einige tausend Tokens, nicht null. Das alte Gespräch lässt sich wieder aufnehmen.
- **`/compact`** ist eine eigene grosse Anfrage. Bei warmem Cache ist sie günstig; nach einer langen Pause oder beim Fortsetzen einer alten Session bezahlst du den ganzen Verlauf ohne Cache-Rabatt.
- **`/rewind`** schneidet auf einen früheren Stand zurück, der meist noch im Cache liegt.

:::falle Die Pause vor dem Verdichten
Vor dem Mittag bei 70 % Kontext aufhören und danach `/compact` tippen heisst: Der Cache ist mit API-Key oder Bedrock längst abgelaufen. Verdichte **vor** der Pause, am Ende eines Teilschritts – oder starte danach mit `/clear` und einer kurzen Übergabenotiz in einer Datei.
:::

## Die weiteren Hebel

| Hebel | Warum es wirkt |
|---|---|
| Aufwand senken (`/effort`) | Denk-Tokens werden als **Ausgabe** bezahlt |
| `/context` ansehen | zeigt, was den Platz belegt |
| nicht benötigte MCP-Server abschalten (`/mcp`), CLI-Tools wie `gh` nutzen | weniger Werkzeugballast |
| CLAUDE.md unter 200 Zeilen, Abläufe in Skills | wird in jeder Anfrage mitgeschickt |
| Hooks, die lange Logs vorfiltern | nur Relevantes landet im Verlauf |
| Plugins für Code Intelligence | gezielte Sprünge statt ganze Dateien lesen |
| Subagents mit `model: haiku` für einfache Recherche | eigener, günstiger Kontext |
| Agent Teams sparsam einsetzen | im Plan-Modus rund **7×** so viele Tokens |

Auch im Hintergrund fallen kleine Kosten an, etwa für Session-Zusammenfassungen und Prompt-Vorschläge. Die Vorschläge lassen sich in `/config` oder mit `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=false` abstellen.

**Fast Mode** (`/fast`) ist ein Tempo-Schalter, kein Sparschalter: Er kostet pro Token mehr und ist auf Amazon Bedrock gar nicht verfügbar.

In Skripten setzt `claude -p` mit `--max-budget-usd` und `--max-turns` Grenzen. Das Budget wird zwischen den Antworten geprüft und kann leicht überschritten werden.

## Nachmessen statt schätzen

- **`/usage`** zeigt nach der ersten Antwort die Zeile `Prompt cache (main)` mit Trefferquote, Fehlschlägen und Zustand (ab v2.1.251), oft mit der vermuteten Ursache des letzten Fehlschlags.
- Die Kostenangabe ist eine **lokale Schätzung** zu Listenpreisen, sofern die Organisation keine eigenen Preise hinterlegt hat. Verbindlich ist die Rechnung des Anbieters.
- Viel `cache_creation_input_tokens` Zug für Zug bedeutet: Im Anfang der Anfrage ändert sich ständig etwas.

:::berater Im Kundengespräch
«Unsere Kosten sind plötzlich hoch – sollen wir auf das kleinste Modell wechseln?» Zuerst messen: Welches Modell ist der Standard, werden Sessions je geleert, wie hoch ist die Trefferquote? Die Kostendoku nennt lange, nie geleerte Sessions und ein teures Modell als Standard als typische Ursachen. Ein Modellwechsel mitten in der Arbeit kann die Rechnung sogar erhöhen. Typischer Einwand: «Caching macht doch alles automatisch.» – Ja, bis jemand es unbemerkt verwirft.
:::

:::spickzettel
- Jede Anfrage enthält **alles**; Lesen aus dem Cache kostet einen Bruchteil
- Bricht den Cache: **Modell, Fast Mode, Werkzeugliste, Compaction**, je nach Modell der Aufwand
- Bricht ihn nicht: Dateien, **CLAUDE.md**, Berechtigungsmodus, Skills, `/rewind`, Subagents
- Haltbarkeit: Abo **1 h** · API-Key und Bedrock **5 min** (1 h wählbar, Schreiben 2×)
- `/clear` neues Thema · `/compact` vor der Pause · `/rewind` Irrweg · `/btw` Nebenfrage
- Messen: **`/usage`** (`Prompt cache (main)`) und `/context`
:::

:::selbstcheck 3
