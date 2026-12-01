---
date: 2026-12-01
title: 'Fragen: Antwortpositionen gemischt, richtige Option nicht mehr die längste'
kind: korrektur
---

Bei Einfach-, Szenario- und Mehrfachfragen war die Lösung zu vorhersehbar. Das ist jetzt behoben:

- **Position der richtigen Antwort:** Bei Einfach- und Szenariofragen stand sie in 177 von 203 Fällen an zweiter Stelle. Jetzt ist sie gleichmässig auf alle vier Positionen verteilt. Bei Mehrfachfragen sind die Optionen ebenfalls gemischt.
- **Länge der richtigen Option:** Sie war in 90 Fällen die alleinige längste Option. Bei 46 Fragen wurden plausible falsche Optionen ausführlicher formuliert; jetzt ist die richtige Option in rund 24 % der Fragen die alleinige längste, ungefähr der Zufallswert.
- **Inhalt unverändert:** Die richtigen Aussagen, Erklärungen und alle übrigen Felder bleiben gleich. In der App werden die Optionen weiterhin bei jeder Anzeige neu gemischt.
- **Dauerhafte Kontrolle:** Die Validierung (`build.py --check`) warnt jetzt, wenn Positionen, Optionslängen, Mehrfachfragen oder Wahr/Falsch wieder schief werden.
