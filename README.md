# 🧭 Knowledge Hub

Wissensdatenbank und Fragekatalog, die aus einem Anfänger einen **AI-Profi** machen – zuerst für die Domäne **Künstliche Intelligenz**. Vier Stufen führen dahin, von den Grundlagen (L1) bis zur Beratung auf Senior-Consultant-Niveau (L4) – nicht jede Lektion oder jede Person muss bis L4.

**Credo:** Was auf jeder Stufe sitzen muss, steht in der [Kompetenzmatrix](content/domains/ki/competencies.yaml). Jede Kompetenz braucht eine Lektion und genügend geprüfte Fragen. Die App zeigt die Abdeckung, die Wochen-Tasks schliessen die Lücken.

## Was die App kann

- **Lektionen** mit Bausteinen: In einem Satz, Bildlich, Hidden Gem, Stolperfalle, Beraterblick, Spickzettel, Diagramme, Glossar-Tooltips
- **Prompt-Buttons** (Mehr, Beispiele, Einfach erklärt, Prüf mich, Kundengespräch, Finde den Fehler, Elevator Pitch, Was ist neu): Ein Klick kopiert einen präzisen Prompt, den du in einem LLM deiner Wahl einfügst
- **Fragekatalog** mit sechs Typen (Single, Mehrfach, Richtig/Falsch, Reihenfolge, Szenario, Fallstudie)
- **Daily 5** im Wechsel (jede geprüfte Frage kommt einmal dran, bevor eine wiederkommt), **Wiederholen** nach dem Karteikasten-Prinzip, **Quiz**, **Prüfungsmodus**, **Selbstcheck** in jeder Lektion
- **Suche** über Lektionen, Abschnitte und Glossar
- **Kompetenz-Radar**, **Lernpfade**, **Was ist neu**, **Abdeckungsbericht**
- **Sync über Geräte** mit Supabase (optional, Login per E-Mail-Link)

## Aufbau

```
content/          Inhalte (Markdown + YAML) – hier wird gearbeitet
  domains/ki/     Domäne KI: _domain.yaml, competencies.yaml, je Thema _topic.yaml + Lektionen
  questions/      eine Frage pro Datei
  prompts.yaml    Vorlagen der Prompt-Buttons
  glossary.yaml   Glossar
  paths/          Lernpfade
  changelog/      «Was ist neu»
schema/           JSON-Schemas, gegen die der Build prüft
scripts/build.py  Validierung, Rendering, Suchindex, Abdeckung → dist/
scripts/new_topic.py  Gerüst für ein neues Thema (Ordner, Kompetenzen, Reihenfolge)
src/              App (HTML/CSS/JS ohne Framework)
supabase/         Datenbankschema mit Row Level Security
docs/             Wochen-Tasks, Ablauf für neue Themen
```

## Lokal

```bash
pip install -r requirements.txt
python scripts/build.py --report          # validieren + dist/ bauen + Abdeckung
python -m http.server -d dist 8000        # http://localhost:8000
```

## Einrichtung (einmalig)

### GitHub Pages
Repo → **Settings → Pages → Source: GitHub Actions**. Danach veröffentlicht jeder Push auf `main` automatisch (Workflow `deploy.yml`).

### Sync über Geräte (Supabase)
1. Projekt auf supabase.com anlegen (bestimmte Region wählen, z. B. «Central Europe (Zurich)» oder «Central EU (Frankfurt)»; die allgemeine Gruppe «Europe» kann auch London oder Zürich sein).
2. SQL Editor → Inhalt von `supabase/migrations/20261126000000_progress.sql` ausführen.
3. Authentication → Providers → **Email** aktiv (Magic Link).
4. Authentication → URL Configuration: **Site URL** und **Redirect URLs** auf die Pages-Adresse setzen (z. B. `https://githomashub.github.io/knowledge-hub/`).
5. Project Settings → API Keys: **Project URL** und **Publishable key** (`sb_publishable_…`, Nachfolger des anon key, der laut Supabase bis Ende 2026 abgelöst wird) in `src/config.js` eintragen und committen. Den **Secret key** nie ins Frontend. Der Publishable key ist öffentlich gedacht; den Zugriff schützt Row Level Security (jede Person sieht nur ihren eigenen Fortschritt).

Gespeichert werden nur E-Mail-Adresse und Lernstand. Ohne Konfiguration bleibt der Fortschritt lokal im Browser (Export/Import als JSON möglich).

## Pflege

- **Wochen-Tasks** (Inhalts-Review am Montag, Fragen und Abdeckung am Donnerstag): siehe [docs/wochen-tasks.md](docs/wochen-tasks.md). Sie erstellen nur Draft-PRs.
- **Neue Fragen** kommen als `status: draft` und erscheinen in Daily 5 und Prüfung erst, wenn sie auf `reviewed` stehen – gesetzt von einem Menschen, von Claude nach eigenem Review (in interaktiven Sitzungen immer) oder vom Donnerstags-Task für seine eigenen Fragen. Veröffentlicht werden sie erst, wenn ein Mensch den PR merged.
- **Offene Fragen reviewen:**
  1. Offene Fragen finden: `grep -l "status: draft" content/questions/*/*/*.yaml`. `python scripts/build.py --check --report` zeigt unter «Abdeckung», welche Kompetenzen noch geprüfte Fragen brauchen.
  2. Jede Frage gegen ihre Lektion prüfen (Feld `source`): Stimmt die richtige Antwort? Sind die falschen Optionen plausibel, aber klar falsch? Erklärt die Erklärung auch, warum die anderen falsch sind? Keine Positionsbezüge («Option B»), richtige Option nicht systematisch die längste, Wahr/Falsch ausgewogen.
  3. Gut → `status: draft` auf `reviewed` setzen. Fraglich → korrigieren oder auf `draft` lassen.
  4. `python scripts/build.py --check` ausführen, dann per Branch und Draft-PR einreichen.
  5. In interaktiven Sitzungen reviewt Claude seine Fragen ohnehin selbst; für ältere Entwürfe genügt «Review der offenen Fragen». Claude erstellt und reviewt in **getrennten Schritten** und macht das Review **selbst** (keine Subagents): jede Frage gegen ihre Lektion lesen, formale Werte prüfen (Positionen, Länge der richtigen Option, Wahr/Falsch), schwache Optionen verbessern, `reviewed` nur bei guten Fragen setzen und die Änderungen im PR begründen.
- **Neue Themen:** Vorschlag als Issue «Themenvorschlag», Gerüst mit `scripts/new_topic.py`, Ablauf in [docs/neues-thema.md](docs/neues-thema.md).
- Regeln für Claude: [CLAUDE.md](CLAUDE.md) · Schreibanleitung: [CONTRIBUTING.md](CONTRIBUTING.md)

## Herkunft

Dieses Repo ersetzt `grundlagen` als Wissensquelle (Entscheid 26.11.2026). Die Inhalte von `grundlagen` (Container, Git/WSL, VS Code, Diverses) werden schrittweise in die Themen `container`, `git-github` und `dev-environment` überführt.
