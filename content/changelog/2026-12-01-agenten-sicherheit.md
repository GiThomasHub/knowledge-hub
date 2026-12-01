---
date: 2026-12-01
title: Drei neue Lektionen zu KI-Angriffen, LLMjacking und Agenten-Inventar – plus Korrekturen
kind: neu
---

**Neu:**

- **KI-beschleunigte Angriffe und das schrumpfende Patch-Fenster:** Wie Angreifer mit KI-Agenten Patches auswerten (Google Threat Intelligence Group, 16.11.2026), die ersten bestätigten Fälle in der Schweiz und die BACS-Empfehlung, kritische Updates auf Systemen mit Internetzugang spätestens 24 Stunden nach Veröffentlichung einzuspielen (24.11.2026).
- **LLMjacking:** gestohlene API-Schlüssel und welche Kontrollen die Anthropic-Plattform bietet (Ablaufdatum, Workspaces, Ausgabenlimits, IP-Allowlist).
- **Agenten-Inventar und Agenten-Governance:** Register mit Owner, Werkzeugen, Rechten, Schlüsseln und Stopp-Mechanismus, verbunden mit OWASP ASI03 und FINMA 08/2024.

Dazu drei neue Kompetenzen (ki-sec-09, ki-sec-10, ki-ber-07), fünf Glossarbegriffe und acht Fragen (Entwurf).

**Korrekturen und Präzisierungen** (Stand 01.12.2026, gegen die Claude-Code-Doku geprüft):

- `permissions.blockReadsOutsideWorkingDirectories`: Die **Datei-Tools verweigern** Lesen ausserhalb der Arbeitsordner, erkannte Lesebefehle in der Shell lösen eine **Rückfrage** aus. Die Formulierung im Eintrag vom 30.11.2026 («fragt nach, statt zu sperren») war für die Datei-Tools zu weit gefasst. Lektionen «Sandbox» und «Datenfrage Schweiz» angepasst.
- `sandbox.credentials`: Ein Deny für Umgebungsvariablen wirkt in jeder Settings-Datei; nur umleitende Teile (mask, awsPairs, sigv4) und `strictAllowlist` wirken nicht in Projektdateien.
- `--restricted`: entfernt WebFetch und die Werkzeuge, die Befehle oder Code ausführen, lädt nur Managed Settings und `--settings`.
- Hooks im Bypass-Modus: Die Aussage, ein PreToolUse-Deny greife dort, ist nicht belegt und wurde entfernt; Deny-Regeln gelten in jedem Modus.
