---
date: 2026-12-01
title: Datenfrage Schweiz – blockReadsOutsideWorkingDirectories korrigiert
kind: korrektur
---

In der Lektion **Datenfrage Schweiz** stand, `blockReadsOutsideWorkingDirectories` sorge dafür, dass Claude nur das Projekt sieht. Richtig (Stand 30.11.2026): Die Einstellung löst bei Lesezugriffen ausserhalb des Projekts eine Rückfrage aus, sie sperrt nicht. Für harte Verbote braucht es `Read`-Deny-Regeln und die Sandbox-Leseliste.
