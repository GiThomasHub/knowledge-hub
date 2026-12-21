---
date: 2026-12-21
title: 'Devcontainer-Lektion: Firewall-Allowlist konkretisiert und verlinkt'
kind: update
---
Die Lektion **Devcontainer – VS Code und Claude Code im Container** erklärte die Egress-Firewall (`init-firewall.sh`, `NET_ADMIN`/`NET_RAW`) bisher nur in der Nachbarlektion «Container härten und KI-Agenten einsperren». Neu verweist das `:::tldr` direkt dorthin, und ein neuer Abschnitt «Die Firewall: was sie konkret zulässt» listet die tatsächliche Default-Allowlist der Anthropic-Referenz (Claude-API, GitHub-IP-Bereiche, npm-Registry, Telemetrie, VS-Code-Dienste, DNS/SSH) samt einer Falle für eigene, nicht gelistete Domains. Spickzettel und Quellen entsprechend ergänzt, `last_verified` aktualisiert.
