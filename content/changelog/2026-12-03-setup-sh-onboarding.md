---
date: 2026-12-03
title: setup.sh als primärer Onboarding-Weg nachgezogen (PR #25 des Skills)
kind: update
---

Der ai-pro-toolkit-Skill **dev-environment** hat in Version 1.5.4 (PR #25) ein committetes `setup.sh` als **primären** Weg eingeführt, um einen frischen Klon einzurichten – `uv sync --locked`/`uv run` von Hand bleibt sekundär. Drei Lektionen wurden entsprechend nachgezogen:

- **[Python-Projekte mit uv](#/l/dev-environment/python-projekt-uv)**: neue Sektion zu `setup.sh` (Ablauf, Idempotenz, Fallback auf `requirements.txt`, `chmod +x`-Falle), Tabelle und Spickzettel ergänzt.
- **[Team-Umgebungen standardisieren](#/l/dev-environment/team-standards)**: TL;DR und Definition of Done von «zwei Befehlen» auf `./setup.sh` als primären Weg aktualisiert.
- **[Konfiguration und Secrets trennen](#/l/dev-environment/config-und-secrets)**: Hinweis ergänzt, dass `setup.sh` `.env` automatisch aus `.env.example` anlegt, ohne eine bestehende `.env` zu überschreiben.

Dazu drei neue Fragen zu `ki-dev-03` (`dev-0016`–`dev-0018`), von Claude in derselben Sitzung auf ausdrücklichen Auftrag erstellt und geprüft.
