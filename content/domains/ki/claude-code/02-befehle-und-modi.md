---
title: Befehle, Modi und Tastenkürzel
level: L1
summary: Die Slash-Befehle, die du wirklich brauchst, die sechs Rechte-Modi und wann welcher passt, die Tastenkürzel für Stoppen und Zurückspulen sowie Sessions fortsetzen.
competencies: [ki-cc-02]
volatility: hoch
last_verified: 2026-12-14
sources:
  - https://code.claude.com/docs/en/commands (abgerufen 14.12.2026)
  - https://code.claude.com/docs/en/permission-modes (abgerufen 14.12.2026)
  - https://code.claude.com/docs/en/interactive-mode (abgerufen 14.12.2026)
  - https://code.claude.com/docs/en/checkpointing (abgerufen 14.12.2026)
  - https://code.claude.com/docs/en/best-practices (Abschnitte Manage your session, Rewind with checkpoints)
  - https://code.claude.com/docs/en/memory (Abschnitt /memory)
  - claude_code_masterclass (1).docx (Kapitel 3, Stand Mai 2026)
prompts: [mehr, beispiele, pruef-mich, was-ist-neu]
prompt_context: "Claude Code Slash-Befehle (/init, /clear, /compact, /context, /memory, /rewind, /btw, /resume, /model, /permissions, /status, /doctor, /usage), Rechte-Modi (Manual/default, acceptEdits, plan, auto, dontAsk, bypassPermissions), Shift+Tab, Esc, Esc Esc bei leerer Eingabe, Ctrl+G, @Datei, claude --continue/--resume"
---

:::tldr
Fünf Befehle tragen den Alltag: **`/init`** (Start-CLAUDE.md erzeugen), **`/clear`** (frischer Kontext), **`/compact`** (zusammenfassen), **`/context`** (was frisst Platz?) und **`/rewind`** (zurückspulen). Mit **Shift+Tab** wechselst du den Rechte-Modus, **Esc** stoppt Claude ohne Kontextverlust, **Esc Esc** öffnet bei leerer Eingabe das Zurückspulen. Und: Seit v2.1.283 starten interaktive Sessions in Terminal und VS Code standardmässig im **Auto-Modus** – wer jede Aktion freigeben will, wählt **Manual** (Stand 14.12.2026).
:::

## Die wichtigsten Slash-Befehle

| Befehl | Was er tut | Wann |
|---|---|---|
| `/init` | untersucht das Projekt und schreibt eine erste `CLAUDE.md` | einmal pro Projekt, danach von Hand kürzen |
| `/clear [Name]` | neues Gespräch mit leerem Kontext; das alte bleibt über `/resume` erreichbar | zwischen Aufgaben, die nichts miteinander zu tun haben |
| `/compact [Fokus]` | fasst das bisherige Gespräch zusammen, um Platz zu schaffen | mitten in einer grossen Aufgabe, z. B. `/compact Fokus auf die API-Änderungen` |
| `/context` | zeigt, was wie viel vom Kontextfenster belegt und welche Anweisungsdateien geladen sind | wenn Claude «vergesslich» wird oder etwas nicht geladen scheint |
| `/memory` | listet CLAUDE.md-Dateien und Auto Memory, öffnet sie, schaltet Auto Memory ein und aus | wenn eine Regel nicht befolgt wird |
| `/rewind` | Gespräch und/oder Code auf einen früheren Checkpoint zurücksetzen | wenn ein Ansatz in die falsche Richtung ging |
| `/btw <Frage>` | Nebenfrage, deren Antwort **nicht** in den Verlauf kommt | kurze Nachfrage mitten in einer Aufgabe |
| `/resume` | früheres Gespräch auswählen und fortsetzen | nach einer Pause |
| `/model` | Modell wechseln **und als Standard für neue Sessions speichern** | anderes Modell wählen – danach bei Bedarf zurückstellen |
| `/permissions` | Allow-, Ask- und Deny-Regeln ansehen und ändern | Rechte prüfen |
| `/status` | Version, Konto, geladene Settings-Quellen | Diagnose |
| `/doctor` | prüft Installation, Einstellungen, Erweiterungen und `CLAUDE.md`, schlägt Korrekturen vor und wendet sie nach deiner Bestätigung an | wenn etwas nicht funktioniert |
| `/usage` (auch `/cost`, `/stats`) | Sitzungskosten, Plan-Limits und Nutzungsstatistik | Kosten im Blick |

Mit `/` allein siehst du alle verfügbaren Befehle – inklusive der [[Skill|Skills]] deines Teams, die ebenfalls mit `/name` aufgerufen werden.

Für Fortgeschrittene lohnen sich ausserdem `/plan`, `/effort` (Denkaufwand), `/branch` (Gespräch verzweigen), `/background` und `/code-review` (Stand 14.12.2026).

:::falle `/clear` und `/compact` verwechseln
`/clear` wirft den Gesprächsverlauf weg und beginnt neu – richtig, wenn die nächste Aufgabe nichts mit der letzten zu tun hat. `/compact` behält die Essenz als Zusammenfassung – richtig, wenn du mitten in **derselben** Aufgabe Platz brauchst. Wer mitten im Refactoring `/clear` tippt, muss danach alles neu erklären. Wer zwischen zwei Themen nur `/compact` macht, schleppt Ballast mit.
:::

## Die Rechte-Modi

Der Modus bestimmt, was Claude **ohne Rückfrage** tun darf (Stand 14.12.2026, Claude Code v2.1.283+):

| Modus (Konfigurationswert) | Ohne Rückfrage | Passt für |
|---|---|---|
| **Manual** (`default`) | Lesen im Arbeitsverzeichnis und Aktionen, die keine Freigabe brauchen | Einstieg, sensible Arbeit |
| `acceptEdits` | Lesen, Dateien bearbeiten, einfache Dateibefehle (`mkdir`, `mv`, `cp` …) | Code, den du danach im Diff prüfst |
| `plan` | Lesen; wenn der Auto-Modus verfügbar ist, auch vom Klassifikator freigegebene Befehle | Codebasis verstehen, Plan erstellen |
| **`auto`** | alles, mit Hintergrundprüfung durch ein Klassifikator-Modell | lange Aufgaben, weniger Rückfragen |
| `dontAsk` | nur vorab erlaubte Werkzeuge; alles andere wird abgelehnt | gesperrte CI-Läufe und Skripte |
| `bypassPermissions` | alles, mit wenigen Ausnahmen | **nur** isolierte Container oder VMs |

- **Shift+Tab** wechselt im Terminal: von `auto` zu `default`, dann `default` → `acceptEdits` → `plan`. Zusätzlich aktivierte Modi folgen nach `plan`: zuerst `bypassPermissions`, zuletzt `auto`. `dontAsk` erscheint nie im Zyklus.
- **Ohne Bildschirm** (`claude -p`, Agent SDK) ist der eingebaute Startmodus nicht `auto`, sondern `default` – sofern weder Flag noch Settings etwas anderes setzen.
- **Beim Start:** `claude --permission-mode plan`. **Dauerhaft:** `"permissions": { "defaultMode": "acceptEdits" }` in den Settings.
- **Deny-Regeln gelten in jedem Modus**, auch in `bypassPermissions`.

:::bildlich Die Leine
Die Modi sind verschieden lange **Leinen**. Manual: Du hältst die Leine kurz und gibst jeden Schritt frei. `acceptEdits`: Im Garten (deinen Dateien) darf er frei laufen, auf die Strasse (Befehle) nur mit dir. `plan`: Er darf nur schnuppern, nichts anfassen. `auto`: Lange Leine mit einem **Aufpasser**, der eingreift, wenn es gefährlich wird. `bypassPermissions`: keine Leine – nur in einem eingezäunten Gelände vertretbar.
:::

:::falle Auto-Modus ist ein Aufpasser, keine Mauer
Der Auto-Modus blockiert laut Doku standardmässig unter anderem `curl … | bash`, das Senden sensibler Daten nach aussen, Produktions-Deployments, Force-Push und `git reset --hard`. Alles andere läuft ohne deine Freigabe – auch ein Schritt, den eine präparierte Datei per [[Prompt Injection]] ausgelöst hat und den der Klassifikator nicht erkennt. Für sensible Arbeit: Manual oder `acceptEdits`, ergänzt durch Regeln und Sandbox (Lektion [Permissions](#/l/ai-security/permissions)).
:::

:::gem Ein Projekt kann sich nicht selbst «auto» geben
Steht `defaultMode: "auto"` oder `"bypassPermissions"` in der `.claude/settings.json` eines Repos, ignoriert Claude Code den Wert. Bei `bypassPermissions` startet die Session sogar im Modus Manual. So kann ein fremdes Repo sich nicht selbst mehr Rechte geben. Wer standardmässig im Auto-Modus starten will, setzt das in `~/.claude/settings.json`.
:::

## Tastenkürzel und Eingaben

| Eingabe | Wirkung |
|---|---|
| **Esc** | Claude sofort stoppen – der Kontext bleibt, du kannst umlenken |
| **Esc Esc** bei leerer Eingabe (oder `/rewind`) | Menü zum Zurückspulen: nur Gespräch, nur Code, beides oder zusammenfassen («ab hier» bzw. «bis hier») |
| **Esc Esc** mit Text in der Eingabe | löscht den Text; mit der Pfeiltaste nach oben holst du ihn zurück |
| **Shift+Tab** | Rechte-Modus wechseln |
| **Ctrl+G** | Eingabe im Texteditor bearbeiten; im Plan-Modus den vorgeschlagenen Plan |
| `@datei` | Datei referenzieren – Claude liest sie vor der Antwort |
| Bild einfügen | Screenshot per Einfügen oder Drag & Drop mitgeben |

:::gem Checkpoints machen Mut zum Ausprobieren
Jeder Prompt erzeugt einen **Checkpoint**. Claude sichert Dateien, bevor es sie ändert. Statt jeden Schritt vorsichtig zu planen, kannst du sagen: «Probier den radikalen Ansatz» – und bei Misserfolg mit `/rewind` zurückspulen. Aber: Checkpoints erfassen Änderungen über Claudes Datei-Werkzeuge. Was **nur** ein Bash-Befehl ändert, wird nicht erfasst, und Änderungen von Subagents werden meist nicht wiederhergestellt. Behalten werden die Dateistände der letzten 100 Checkpoints, standardmässig rund 30 Tage (Stand 14.12.2026). Git ersetzen sie nicht.
:::

## Sessions fortsetzen

```bash
claude --continue        # letzte Session im aktuellen Ordner fortsetzen
claude --resume          # Session aus einer Liste wählen
```

In der Session benennt `/rename oauth-migration` das Gespräch, damit du es später findest. Gute Praxis: **eine Session pro Arbeitsstrang**, wie ein Branch.

:::berater Im Kundengespräch
Die Frage «Wie autonom soll Claude arbeiten?» ist keine Glaubensfrage, sondern eine Einstellung pro Situation. Empfehlung: Plan-Modus zum Verstehen, `acceptEdits` für die tägliche Arbeit mit Review im Diff, Auto-Modus für klar abgegrenzte Routineaufgaben, `bypassPermissions` nur im Container. Typischer Einwand: «Die vielen Rückfragen nerven.» – Dann nicht die Leine kappen, sondern sichere Befehle per Allow-Regel freigeben und die Sandbox einschalten.
:::

:::spickzettel
- Alltag: **`/init` · `/clear` · `/compact [Fokus]` · `/context` · `/rewind`**
- Diagnose: `/memory` · `/permissions` · `/status` · `/doctor` · `/usage`
- `/btw` = Nebenfrage ohne Kontextverbrauch
- Modi: **Manual (`default`)** · `acceptEdits` · `plan` · **`auto` (Standard seit v2.1.283)** · `dontAsk` · `bypassPermissions` (nur Container)
- **Shift+Tab** wechselt · Deny-Regeln gelten **immer**
- **Esc** stoppt · **Esc Esc** (leere Eingabe) spult zurück · Checkpoints ≠ Git
- `claude --continue` / `--resume`, Sessions mit `/rename` benennen
:::

:::selbstcheck 3
