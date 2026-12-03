---
title: Python-Projekte mit uv – eine Quelle, ein Lock, keine Überraschungen
level: L2
summary: Wie ein sauberes Python-Projekt aufgebaut ist, was pyproject.toml, uv.lock und .venv tun, warum pip install der Vergangenheit angehört, wie setup.sh den frischen Klon einrichtet – und ob man danach die .venv klassisch aktiviert oder mit uv run arbeitet.
competencies: [ki-dev-03]
volatility: mittel
last_verified: 2026-12-03
sources:
  - Skill dev-environment, references/python-projekt.md und references/fallstricke.md (Stand 23.11.2026, geprüft 27.11.2026)
  - Skill dev-environment, SKILL.md v1.5.4 und assets/setup.sh (PR #25 «setup.sh als primärer Onboarding-Weg», Stand 03.12.2026)
  - grundlagen/vs_code.md (Abschnitt 8) und grundlagen/container.md (9.11), Stand 27.11.2026
  - https://docs.astral.sh/uv/concepts/projects/
  - https://docs.astral.sh/uv/concepts/projects/dependencies/
  - https://docs.astral.sh/uv/concepts/projects/sync/ (exact vs. inexact Sync, geprüft 03.12.2026)
  - https://docs.astral.sh/uv/guides/scripts/ (PEP-723-Inline-Metadaten, geprüft 03.12.2026)
  - https://peps.python.org/pep-0735/
  - https://peps.python.org/pep-0668/
prompts: [mehr, beispiele, finde-den-fehler, pruef-mich, was-ist-neu]
prompt_context: "Python-Projekt mit uv: uv init --package, src-Layout, pyproject.toml (requires-python, dependencies, dependency-groups), uv.lock, .python-version, .venv, uv add/sync/run/lock, uv sync --locked in CI, uv export, uv tool install, PEP 668 externally-managed-environment, VS Code Interpreter, committetes setup.sh als primärer Onboarding-Weg, idempotentes Nachinstallieren, chmod +x, Fallback auf requirements.txt, aktivierte .venv vs. uv run im Alltag, exact vs. inexact Sync, uv run --with, PEP 723 Inline-Skript-Metadaten"
---

:::tldr
**uv** ersetzt `pyenv`, `venv`, `pip` und `pip-tools` durch ein einziges, sehr schnelles Werkzeug. Die **Quelle** der Abhängigkeiten ist `pyproject.toml`, die **exakten Versionen** stehen in `uv.lock`, die Python-Version in `.python-version` – alle drei werden committet. Die Umgebung `.venv/` erzeugt uv selbst und sie kommt **nie** ins Git. Pakete kommen mit **`uv add`**, Befehle laufen mit **`uv run`**, und in CI oder Container gilt **`uv sync --locked`**. Für einen frischen Klon ist seit Version 1.5.4 des Skills **`./setup.sh`** der **primäre** Weg – ein committetes Skript, das `.env` anlegt und `uv sync --locked` darunter aufruft; `uv sync` von Hand bleibt als sekundärer Weg für CI, Container und erfahrene uv-Nutzer bestehen. Die so entstandene `.venv` bedient danach **zwei gleichberechtigte Alltagswege**: klassisch mit `source .venv/bin/activate` oder ganz ohne Aktivieren mit `uv run`/`uv add`/`uv remove` – `setup.sh` bereitet beide vor, keiner der beiden ist «der neue, einzig richtige».
:::

## Warum nicht einfach pip?

Der klassische Weg – `python -m venv .venv`, aktivieren, `pip install`, `requirements.txt` von Hand pflegen – hat drei Schwächen: Man vergisst das Aktivieren, die Liste weicht von dem ab, was wirklich installiert ist, und zwei Rechner bekommen unterschiedliche Versionen von Unter-Abhängigkeiten.

:::bildlich Einkaufsliste und Kassenbon
`pyproject.toml` ist die **Einkaufsliste**: «Brot, Milch, mindestens Version 2 von httpx». `uv.lock` ist der **Kassenbon**: genau welches Brot, welche Marke, welche Packungsgrösse – inklusive allem, was automatisch mit in den Wagen kam. Wer nach dem Kassenbon einkauft, hat zu Hause exakt dasselbe im Kühlschrank wie du.
:::

## Wie ein Projekt aussieht

```
~/projekte/rechnungen/
├── .python-version      Python-Version            → committen
├── pyproject.toml       Abhängigkeiten (Quelle)   → committen
├── uv.lock              exakte Versionen           → committen, nie von Hand ändern
├── .venv/               Umgebung, von uv erzeugt   → NIE committen
├── src/rechnungen/      dein Code (src-Layout)
│   ├── __init__.py
│   └── settings.py
├── tests/
├── .env.example         Namen der Variablen        → committen
├── .env                 lokale Werte, Secrets      → NIE committen
└── .gitignore  .gitattributes
```

:::gem Warum das src-Layout
Liegt der Code unter `src/<paket>/`, laufen Tests gegen das **installierte Paket** statt gegen zufällig importierbare Dateien im Projektordner. Packaging-Fehler («im Test geht's, installiert nicht») fallen dadurch sofort auf. `uv init --package <name>` legt diese Struktur an; für reine Skriptsammlungen gibt es `uv init --no-package`.
:::

## Der Alltag mit uv

| Ziel | Befehl | Nicht so |
|---|---|---|
| Projekt anlegen | `uv init --package rechnungen` | Ordner und `python -m venv` von Hand |
| Python-Version festlegen | `uv python pin 3.13` | System-Python von Ubuntu nutzen |
| Paket hinzufügen | `uv add httpx` | `pip install httpx` |
| Entwicklungswerkzeug | `uv add --dev pytest` | in die normalen Abhängigkeiten mischen |
| **Frischen Klon einrichten (primär)** | **`./setup.sh`** | manuell `venv` + `pip install` je Rechner |
| Umgebung herstellen, manuell/sekundär | `uv sync` | `pip install -r requirements.txt` |
| In CI und Container, manuell/sekundär | **`uv sync --locked`** | `uv sync` ohne Flag |
| Befehl ausführen | `uv run pytest` | Aktivieren vergessen |
| Ein Paket aktualisieren | `uv lock --upgrade-package httpx` | Versionen im Lock editieren |
| Paket entfernen | `uv remove httpx` | |
| Globales Werkzeug | `uv tool install ruff` oder einmalig `uvx ruff check` | `sudo pip install` |
| `requirements.txt` für ein Ziel, das sie verlangt | `uv export --format requirements-txt > requirements.txt` | von Hand pflegen |

`uv run` sorgt selbst dafür, dass die Umgebung zum Lock passt – kein `source .venv/bin/activate` nötig.

:::falle `uv sync` ohne `--locked` in CI
Ohne Flag darf `uv sync` den Lock anpassen, wenn er nicht zur `pyproject.toml` passt. In CI und im Container willst du das Gegenteil: **abbrechen**, wenn jemand vergessen hat, den aktualisierten Lock zu committen. `uv sync --locked` tut genau das – und macht «bei mir läuft's» sichtbar, bevor es in Produktion geht.
:::

## `setup.sh` – der primäre Weg für einen frischen Klon

Seit Skill-Version 1.5.4 bekommt jedes neue Projekt (`neues-projekt.sh`) ein committetes, ausführbares `setup.sh` (Vorlage `assets/setup.sh`) mit. Es ist der **primäre** Onboarding-Weg – nicht mehr das einzelne `uv sync --locked`:

```
git clone <repo-url> && cd <projekt>
./setup.sh
```

`setup.sh` macht in einem Schritt, was ein frischer Klon braucht:

1. Legt `.env` aus `.env.example` an – eine **bestehende** `.env` fasst es nie an.
2. Ruft, wenn `pyproject.toml` vorhanden ist, `uv sync --locked` auf (fehlt `uv`, bricht es mit einer Installationsanleitung ab statt still auf System-pip auszuweichen).
3. Aktiviert `pre-commit install`, falls `.pre-commit-config.yaml` existiert.
4. Fehlt `pyproject.toml`, aber es gibt eine `requirements.txt` (Altprojekt oder ein Zielformat, das sie zwingend verlangt), weicht es automatisch auf `python -m venv` + `pip install -r requirements.txt` aus und weist auf die Migration hin.

`uv sync --locked` oder `uv run ...` direkt bleiben als **sekundärer, manueller Weg** bestehen – für CI- und Container-Definitionen, zum gezielten Nachziehen eines einzelnen Pakets, oder für wer uv bereits im Schlaf beherrscht.

:::gem `setup.sh` ist idempotent
Erneutes Ausführen – typischerweise nach `git pull` – baut nichts neu auf, sondern holt nur die Differenz nach: `uv sync` installiert und entfernt lediglich das, was sich seit dem letzten Lauf in `pyproject.toml`/`uv.lock` geändert hat. Eine vorhandene `.env` bleibt dabei immer unverändert. Statt nach jedem Pull von Hand nachzuinstallieren, reicht `./setup.sh` erneut.
:::

:::falle `setup.sh` ohne Ausführrecht committet
`git clone` erhält das Ausführbit normalerweise, ein Download als Zip o. Ä. nicht – dann meldet der frische Klon `Permission denied: ./setup.sh`. Vor dem ersten Commit darum `chmod +x setup.sh` setzen (oder nachträglich `git update-index --chmod=+x setup.sh`) und mit `git ls-files -s setup.sh` prüfen: Modus muss `100755` sein, nicht `100644`.
:::

## Alltag danach: aktivierte `.venv` oder `uv run`?

`setup.sh` entscheidet nicht, **wie** du anschliessend arbeitest – es legt nur die `.venv` an, aus der `pyproject.toml` und `uv.lock` schon gezogen sind. Ab da stehen dir zwei gleichwertige Wege offen, und beide lesen und schreiben dieselben drei Dateien (`pyproject.toml`, `uv.lock`, `.venv/`):

**Weg A – klassisch aktivieren:** `source .venv/bin/activate` (unter Windows `.venv\Scripts\activate`), danach `python …`, `pytest`, `pip install …` direkt in der Shell. Vorteil: Jedes Werkzeug, das «einfach die aktive virtuelle Umgebung» erwartet – ältere Editor-Integrationen, manche Debugger, interaktive Shells – funktioniert ohne Umweg. Nachteil: **Niemand gleicht automatisch ab.** Hat ein `git pull` die `pyproject.toml` geändert, merkt die bereits aktivierte `.venv` davon nichts – `python skript.py` endet im schlimmsten Fall mit `ModuleNotFoundError`, weil du vergessen hast, vorher `uv sync` nachzuziehen. Verantwortung für den aktuellen Stand liegt bei dir.

**Weg B – `uv run <befehl>`, ohne Aktivieren:** Kein `source`, kein `deactivate`. uv findet die `.venv` im Projektordner selbst und führt den Befehl darin aus. Vor jedem einzelnen Aufruf macht `uv run` automatisch einen zweistufigen, meist nur wenige Millisekunden dauernden Check: Erstens gleicht es `pyproject.toml` gegen `uv.lock` ab und aktualisiert den Lock bei Bedarf; zweitens prüft es, ob alle Pakete aus `uv.lock` in der `.venv` installiert sind, und zieht Fehlendes sofort nach. Ein `git pull`, der eine neue Abhängigkeit mitbringt, wird so beim nächsten `uv run pytest` automatisch aufgelöst – ohne dass du daran denken musst. Wer diesen Check einmal bewusst überspringen will (z. B. für eine schnelle Testschlaufe), nutzt `uv run --no-sync`.

Ein feiner, aber wichtiger Unterschied zwischen den beiden **Synchronisationsbefehlen** selbst:

| | `uv sync` | `uv run <befehl>` |
|---|---|---|
| Sync-Art | **exact** (Standard) | **inexact** (Standard) |
| Pakete, die nicht mehr in `pyproject.toml` stehen | werden aus der `.venv` **entfernt** | bleiben stehen, werden nicht angerührt |
| Gegenteil erzwingen | `uv sync --inexact` behält Überzähliges | `uv run --exact …` räumt ebenfalls auf |
| Typischer Ort | CI, Container, «frisch wie im Lock» herstellen | Alltag: nur das Nötigste ändern, nichts kaputt machen |

Das erklärt, warum `setup.sh` und CI bewusst `uv sync --locked` aufrufen (Umgebung **exakt** wie im Lock, ohne Überraschungen) und der Alltag mit `uv run` bewusst zurückhaltender ist: Ein lokal zum Testen installiertes Zusatzpaket (`uv pip install …` oder `uv run --with …`) verschwindet nicht einfach beim nächsten `uv run pytest`.

:::gem Temporäre Pakete ohne das Projekt zu verändern
`uv run --with rich python skript.py` stellt `rich` nur für diesen einen Durchlauf bereit, ohne `pyproject.toml` oder `uv.lock` anzufassen. Praktisch zum schnellen Ausprobieren, bevor du dich mit `uv add` endgültig festlegst. Für einzelne Skripte **ganz ohne Projektordner** geht das sogar ohne jede `.venv` im Projekt: Trägt das Skript PEP-723-Inline-Metadaten (ein `# /// script …` Kopfblock mit `dependencies`), erzeugt `uv run skript.py` eine isolierte, temporäre Umgebung im zentralen uv-Cache (`~/.cache/uv/environments-v2/…`) – weder `pyproject.toml` noch `uv.lock` noch `.venv` entstehen dabei im Ordner. Liegt dagegen eine `pyproject.toml` im aktuellen Ordner, installiert `uv run` zuerst das Projekt selbst, auch wenn das Skript es gar nicht braucht; das lässt sich mit `uv run --no-project` überspringen.
:::

:::falle Nach `git pull` mit aktivierter `.venv` weiterarbeiten
Wer Weg A gewählt hat, muss nach jedem `git pull`, der `pyproject.toml`/`uv.lock` ändert, **von Hand** `uv sync` nachziehen – sonst meldet `python …` irgendwann `ModuleNotFoundError`, obwohl die Pakete «doch installiert sein sollten». Mit `uv run` passiert das nicht, weil der Abgleich bei jedem Aufruf automatisch mitläuft. Das ist der Hauptgrund, warum Teams, die oft gemeinsam an einer `pyproject.toml` arbeiten, `uv run` statt der klassischen Aktivierung empfehlen.
:::

**Welcher Weg wofür:**

| Situation | Empfehlung |
|---|---|
| Normale Entwicklung, Tests, Skripte ausführen | `uv run …` – Abgleich läuft automatisch mit |
| Lange interaktive Shell-Sitzung, Debugger ohne `uv run`-Unterstützung | Aktivierte `.venv` (Weg A) |
| Einzelnes Skript ohne Projektordner, mit PEP-723-Metadaten | `uv run skript.py` – keine `.venv` im Ordner nötig |
| CI, Container, frischer Klon | `uv sync --locked` bzw. `./setup.sh` (exact) |
| Kurz ein Paket zum Ausprobieren, ohne `pyproject.toml` zu ändern | `uv run --with <paket> …` |

Egal für welchen Alltagsweg du dich entscheidest: Abhängigkeiten kommen **immer** über `uv add`/`uv remove`, nie über ein direktes `pip install` in der aktivierten `.venv` – sonst weicht die `.venv` lautlos von `pyproject.toml` und `uv.lock` ab, und die nächste Person (oder der nächste Agent) erbt die Lücke.

## Die `pyproject.toml` lesen

```toml
[project]
name = "rechnungen"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = [
    "httpx>=0.27",            # Untergrenzen, keine harten Pins – die macht der Lock
    "pydantic-settings>=2.5",
]

[dependency-groups]
dev = ["pytest>=8", "ruff>=0.6"]   # nur für Entwicklung, nie im ausgelieferten Paket

[project.scripts]
rechnungen = "rechnungen.cli:main"  # Befehl «rechnungen» nach der Installation

[build-system]                     # von uv init --package gesetzt, nicht löschen
requires = ["uv_build>=…"]      # Versionsbereich trägt uv selbst ein
build-backend = "uv_build"
```

- **`requires-python`** ist eine Untergrenze und muss zur `.python-version` passen.
- **`[dependency-groups]`** (PEP 735) ist der Ort für Test- und Linting-Werkzeuge. `[project.optional-dependencies]` ist für echte optionale Funktionen eines Pakets gedacht.

## Typische Fehler

| Symptom | Ursache | Lösung |
|---|---|---|
| `externally-managed-environment` bei `pip install` | Ubuntu schützt das System-Python (PEP 668) | nie System-pip; `uv add` im Projekt, `uv tool install` für Werkzeuge |
| `ModuleNotFoundError`, obwohl installiert | falsche Umgebung (System-Python, alter `venv/`) | `uv run …`; in VS Code den Interpreter `.venv/bin/python` wählen |
| CI installiert andere Versionen als lokal | `uv.lock` fehlt im Git oder CI ohne `--locked` | Lock committen, `uv sync --locked` |
| `requirements.txt` und `pyproject.toml` widersprechen sich | zwei Quellen | nur `pyproject.toml` + `uv.lock`; requirements höchstens per `uv export` |
| `.venv/` oder `__pycache__/` im Repo | `.gitignore` fehlte | `.gitignore` ergänzen, `git rm -r --cached .venv` |
| Python-Version weicht zwischen Rechnern ab | keine `.python-version` | `uv python pin`, `requires-python` setzen |

:::gem Ein bestehendes Projekt in zehn Minuten umstellen
`uv init --bare` (nur `pyproject.toml`), dann `uv add -r requirements.txt` und `uv add --dev -r requirements-dev.txt`. Danach `uv sync`, `uv run pytest` – und die alten `requirements*.txt` und `venv/` löschen. Ab jetzt gibt es eine Quelle.
:::

### VS Code findet die Umgebung

VS Code erkennt `.venv` meist von selbst. Falls nicht: `Strg+Shift+P` → «Python: Select Interpreter» → `.venv/bin/python`. Erst dann stimmen Autovervollständigung, Tests und Debugger.

:::berater Im Kundengespräch
«Reproduzierbarkeit» klingt technisch, ist aber ein Geschäftsargument: Wenn ein KI-Agent oder eine neue Entwicklerin ein Projekt klont, muss `uv sync` in Sekunden **exakt** die Umgebung herstellen, mit der getestet wurde. Ohne Lock-Datei sucht man bei jedem Fehler zuerst, ob es an anderen Versionen liegt. Typischer Einwand: «pip funktioniert doch.» – Für ein Skript ja. Für ein Projekt, das mehrere Menschen und Agenten anfassen, ist eine einzige, gesperrte Quelle die günstigere Versicherung.
:::

:::spickzettel
- Committen: **`pyproject.toml` + `uv.lock` + `.python-version`** · nie: **`.venv/`**, `.env`
- `uv init --package` → src-Layout
- **`uv add`** / `uv add --dev` · **`uv run`** · `uv remove`
- Frischer Klon, primär: **`./setup.sh`** (committet, ausführbar, idempotent) · `uv sync --locked` manuell bleibt sekundär
- Danach zwei Alltagswege: **`source .venv/bin/activate`** (manuell nachsynchronisieren) oder **`uv run …`** (synchronisiert vor jedem Aufruf automatisch)
- `uv sync` = **exact** (entfernt Überzähliges) · `uv run` = **inexact** (lässt Überzähliges stehen) · `--inexact`/`--exact` kehren das jeweils um
- CI und Container: **`uv sync --locked`**
- Aktualisieren: `uv lock --upgrade-package <p>` bzw. `uv lock --upgrade`
- Werkzeuge: `uv tool install` / `uvx`, nie `sudo pip`
- `requirements.txt` nur per **`uv export`**; `setup.sh` fällt bei fehlendem `pyproject.toml` automatisch darauf zurück
- VS Code: Interpreter `.venv/bin/python`
:::

:::selbstcheck 3
