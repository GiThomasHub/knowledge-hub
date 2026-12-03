---
date: 2026-12-03
title: Alltag nach setup.sh – aktivierte .venv oder uv run erklärt
kind: update
---

Die Lektion **[Python-Projekte mit uv](#/l/dev-environment/python-projekt-uv)** erklärte bisher, wie `setup.sh` einen frischen Klon einrichtet, aber nicht, wie der **Alltag danach** aussieht. Neue Sektion «Alltag danach: aktivierte `.venv` oder `uv run`?» ergänzt:

- Die beiden gleichwertigen Wege nach dem Einrichten: klassisch `source .venv/bin/activate` + direkte Befehle, oder `uv run …` ohne Aktivieren.
- Wie `uv run` vor jedem Aufruf automatisch Lockfile und Umgebung abgleicht (Lockfile-Check, Umgebungs-Check), und warum das bei der klassisch aktivierten `.venv` niemand automatisch tut.
- Den Unterschied zwischen **exact** (`uv sync`, Standard) und **inexact** (`uv run`, Standard) Sync – wer überzählige Pakete entfernt und wer nicht, inkl. `--inexact`/`--exact` zum Umkehren.
- `uv run --with` für temporäre Pakete sowie PEP-723-Inline-Skript-Metadaten für einzelne Skripte ganz ohne Projektordner (isolierte Umgebung im uv-Cache statt lokaler `.venv`).
- Eine Entscheidungstabelle, wann welcher Weg passt, und die Regel, dass Abhängigkeiten in beiden Wegen immer über `uv add`/`uv remove` laufen, nie über direktes `pip install` in der aktivierten `.venv`.

Fachlich abgesichert gegen die offizielle uv-Dokumentation (`concepts/projects/sync`, `guides/scripts`, Stand 03.12.2026).

Dazu drei neue Fragen zu `ki-dev-03` (`dev-0019`–`dev-0021`), von Claude in derselben Sitzung auf ausdrücklichen Auftrag erstellt und geprüft.
