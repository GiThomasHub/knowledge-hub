---
date: 2026-12-02
title: App-Feedback eingearbeitet – 17 Punkte aus dem ersten Nutzertest
kind: korrektur
---

Ein erster ausführlicher Nutzertest hat mehrere App-Fehler und unklare Stellen aufgedeckt. Behoben:

- **Falsche Lösung bei einer Frage:** `skp-0005` (Skills & Plugins) zeigte die Beschreibung mit «IMMER VERWENDEN, WENN MÖGLICH!» als richtig an, obwohl laut Erklärung die Description mit konkreten Auslösern («Use when: Offerte, Angebot, Kostenvoranschlag») korrekt ist. `answer` korrigiert.
- **Daily 5 ohne Ende:** Pro Tag wurde bei jedem Aufruf eine neue Zufallsauswahl aus allen noch nie gesehenen Fragen gezogen, statt eine feste Tagesauswahl zu zeigen. Jetzt liegt die Auswahl für den Tag fest; sind alle fünf beantwortet, erscheint ein Hinweis statt neuer Fragen.
- **Selbstcheck sprang zum Seitenanfang:** «Weiter» in einem in die Lektion eingebetteten Selbstcheck scrollte die ganze Seite nach oben. Nur eigenständige Quiz-/Prüfungs-/Daily-5-Seiten scrollen jetzt nach oben, der Selbstcheck bleibt an Ort und Stelle.
- **«Als gelesen» liess sich nicht rückgängig machen:** Der Button ist jetzt ein Umschalter.
- **«Mit KI weiterlernen» doppelt auf der Lektionsseite:** Der Block erschien zweimal; jetzt nur noch einmal, nach dem Lektionstext.
- **Überflüssiger «ansehen»-Button bei den Prompt-Buttons entfernt:** Ein Klick auf z. B. «Mehr» oder «Beispiele» kopiert direkt den fertigen Prompt – der separate «ansehen»-Button war redundant.
- **Anzahl Fragen bei Quiz und Prüfung:** Auswahlliste (5/10/15/20/30/alle) statt manueller Zahleneingabe.
- **Uneinheitliche Fragen-Zählung:** Fusszeile und Build-Report zeigten unterschiedlich benannte Gesamtzahlen. Beide zeigen jetzt «X geprüfte Fragen» und nennen die Gesamtzahl inkl. Entwürfe nur, wenn sie abweicht.
- **Unklare Zahlen bei Kompetenzen (z. B. «4/3») und bei «% gemeistert»:** Tooltips ergänzt, die erklären, dass die erste Zahl die vorhandenen geprüften Fragen sind (mehr als nötig ist kein Fehler) und dass «gemeistert» mehrfach richtig beantwortet in Folge meint, nicht einmal richtig.
- **Positionierung:** Das Ziel ist jetzt durchgehend «AI-Profi werden» (vier Stufen L1–L4), «Senior Consultant» bleibt die Bezeichnung der obersten Stufe L4, aber nicht mehr das einzige kommunizierte Ziel (README, CLAUDE.md, Startseite, Themenseite, Meta-Beschreibung, Domänen-Text).

Nicht geändert, weil bereits wie gewünscht vorhanden: Fallstudien-Fragen (Typ `case`) sind bereits offene Fragen mit Musterlösung und Bewertungsraster zum Selbstabgleich; die Karteikasten-Logik (Fach/`due`-Datum) sorgt bereits dafür, dass einmal gesehene Fragen entsprechend ihres Erfolgs später wiederkommen.
