---
title: Nach dem Livegang – was Betrieb heisst
level: L1
summary: Die App ist online, und jetzt beginnt die Arbeit – was zum Betrieb gehört, warum es Test und Produktion getrennt braucht und wer sich kümmert, wenn nachts etwas ausfällt.
competencies: [ki-ops-01]
volatility: mittel
last_verified: 2026-12-29
sources:
  - https://supabase.com/docs/guides/deployment/maturity-model (lokal, Test, Produktion; Änderungen nur per Migration, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/deployment/shared-responsibility-model (geteilte Verantwortung, geprüft 29.12.2026)
  - https://supabase.com/pricing (Gratisplan ohne Backups, Pause, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/observability/logs (Aufbewahrung der Logs, geprüft 29.12.2026)
  - https://sre.google/sre-book/monitoring-distributed-systems/ (wozu überwachen)
  - https://www.fedlex.admin.ch/eli/cc/2022/491/de (Datenschutzgesetz, Art. 6 und 8)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Betrieb einer kleinen Web-App nach dem Livegang: Entwicklung, Test und Produktion trennen, Backups, Überwachung, Updates, Zuständigkeit, geteilte Verantwortung mit dem Anbieter; Beispiel GitHub Pages und Supabase, Windows, Schweiz"
---

:::tldr
**Deployen** bringt eine App online. **Betreiben** heisst, sie online, richtig und sicher zu **halten**. Dazu braucht es mindestens vier Dinge: eine **Testumgebung**, in der Fehler niemandem schaden, **Backups**, die sich wiederherstellen lassen, eine **Überwachung**, die sich von selbst meldet, und eine **Person**, die zuständig ist.
:::

## Vorher und nachher

| Beim Bauen | Im Betrieb |
|---|---|
| Fehler sieht nur du | Fehler trifft Kundschaft |
| Daten sind erfunden | Daten sind echt und unersetzlich |
| «Ich starte kurz neu» | jemand merkt den Ausfall vor dir |
| du weisst noch, was du geändert hast | in einem halben Jahr weiss es nur das Repo |

:::bildlich Restaurant nach der Eröffnung
Die Eröffnung ist der Livegang. Danach beginnt der Alltag: Neue Gerichte probiert man in der **Testküche**, nicht am vollen Tisch. Der **Rauchmelder** meldet sich selbst. Es gibt einen **Ersatzschlüssel** und jemanden, dessen Telefonnummer an der Tür hängt.
:::

## Drei Umgebungen

Eine **[[Umgebung]]** ist eine vollständige Kopie deiner App mit eigenen Daten und eigenen Schlüsseln.

| Umgebung | Wo | Daten | Wer darf kaputtmachen |
|---|---|---|---|
| **Entwicklung** | auf deinem PC | erfundene | jeder, jederzeit |
| **Test** (Staging) | online, wie Produktion | erfundene | beim Ausprobieren erlaubt |
| **Produktion** | online | echte | **niemand** |

Supabase empfiehlt für Projekte in Produktion genau diese Kette: lokal, Test, Produktion. Das lokale Supabase läuft auf deinem PC in Docker Desktop.

:::falle «Ich teste schnell in Produktion»
Ein `update` ohne `where`, eine gelöschte Spalte oder ein Testmail an alle Kundinnen: In Produktion gibt es keinen Knopf «Rückgängig».
:::

:::gem Echte Daten gehören nicht in den Test
Eine Kopie der Produktionsdaten ist bequem und heikel: Die Testumgebung ist meist schlechter geschützt, und die Personen haben ihre Daten nicht zum Ausprobieren gegeben. Erzeuge **erfundene Testdaten** als Skript im Repo. So hat jede neue Umgebung in Minuten denselben Stand.
:::

## Die sechs Aufgaben

| Aufgabe | Frage | Vertieft in |
|---|---|---|
| **Ausliefern** | Wie kommt eine Änderung sicher online? | [Umgebungen und Deploys](#/l/betrieb/umgebungen-und-deploys) |
| **Sichern** | Kommen die Daten zurück? | [Index, Transaktion, Migration](#/l/datenbanken/index-transaktion-migration) |
| **Überwachen** | Wer merkt den Ausfall? | [Logs, Überwachung, Alarme](#/l/betrieb/logs-ueberwachung-alarme) |
| **Aktualisieren** | Wer spielt Sicherheitsupdates ein? | [Secrets und Lieferkette](#/l/secure-coding/secrets-und-lieferkette) |
| **Kosten im Blick** | Was läuft gerade auf? | [Hosting beraten](#/l/cloud-hosting/hosting-beraten) |
| **Reagieren** | Wer tut was, wenn es brennt? | [Störungen und Betriebsvertrag](#/l/betrieb/stoerungen-und-betriebsvertrag) |

## Was der Anbieter übernimmt – und was nicht

Ein gehosteter Dienst nimmt dir die Server ab, nicht die Verantwortung. Bei Supabase liegen laut deren Modell der geteilten Verantwortung immer bei dir: dein Konto, **wer auf was zugreifen darf**, die Daten selbst und das Anwenden der Sicherheitsfunktionen.

| Meist beim Anbieter | Bei dir |
|---|---|
| Hardware, Netz, Grundbetrieb der Datenbank | Zugriffsregeln und Schlüssel |
| Wartung der Betriebssysteme | Updates **deiner** Abhängigkeiten |
| Backups **in bestimmten Plänen** | prüfen, ob es welche gibt und ob sie sich einspielen lassen |

Im **Gratisplan** von Supabase gibt es keine automatischen Backups, Projekte pausieren nach einer Woche ohne Aktivität, und Logs bleiben nur **einen Tag** (Stand 29.12.2026). Für ein Lernprojekt ist das in Ordnung.

## Die Minimalausstattung

Für eine kleine App mit echten Daten:

1. Getrennte Projekte oder mindestens lokal und Produktion.
2. Backup **und** einmal geübte Wiederherstellung.
3. Eine Überwachung von aussen, die dir eine Mail schickt.
4. Eine halbe Seite Notizen: Wo liegt was, wer hat Zugang, was tun bei Ausfall.
5. Ein zweiter Mensch, der Zugang hat oder weiss, wie man ihn bekommt.

:::berater
Kunden fragen nach Funktionen, selten nach Betrieb – und sind dann überrascht, dass «fertig» nicht «erledigt» heisst. Sprich es **vor** der Offerte an: «Wer kümmert sich in einem Jahr darum, und was darf ein Ausfalltag kosten?»
:::

:::spickzettel
- Deployen = online bringen · **Betreiben = online, richtig und sicher halten**
- **Entwicklung → Test → Produktion**, je eigene Daten und Schlüssel
- Keine echten Personendaten in Test
- Sechs Aufgaben: ausliefern, sichern, überwachen, aktualisieren, Kosten, reagieren
- Anbieter betreibt Server, **Zugriffe und Schlüssel bleiben deine Sache**
:::

:::selbstcheck 3
:::
