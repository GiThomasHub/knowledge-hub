---
title: Datenschutz beraten – DSGVO, Gesundheitsdaten, Haftung und das ehrliche Restrisiko
level: L4
summary: Wann für eine Schweizer Firma zusätzlich die DSGVO gilt, worin sich die beiden Regelwerke praktisch unterscheiden, wer für Verstösse haftet und wie du einen Kunden begleitest, ohne Anwalt zu spielen.
competencies: [ki-dsg-04]
volatility: mittel
last_verified: 2026-12-29
sources:
  - https://www.kmu.admin.ch/kmu/de/home/fakten-trends/digitalisierung/datenschutz/eu-regelung-zum-datenschutz.html (Anwendbarkeit der DSGVO, geprüft 29.12.2026)
  - https://edpb.europa.eu/sites/edpb/files/files/file1/edpb_guidelines_3_2018_territorial_scope_after_consultation_de.pdf (räumlicher Anwendungsbereich, Vertreter in der EU)
  - https://eur-lex.europa.eu/eli/reg/2016/679/oj (DSGVO Art. 6, 27, 33, 83)
  - https://www.fedlex.admin.ch/eli/cc/2022/491/de (DSG Art. 24 und 60 ff., geprüft 29.12.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Beratung Schweizer KMU zu revDSG und DSGVO: Marktortprinzip Art. 3 Abs. 2 DSGVO, EU-Vertreter Art. 27, Meldung 72 Stunden gegenüber so rasch als möglich, Bussen bis 20 Mio. Euro oder 4 Prozent gegenüber CHF 250’000 gegen Personen, Berufsgeheimnis, Gesundheitsdaten, Rollenklärung Dienstleister, Restrisiko; Schweiz"
---

:::tldr
Eine Schweizer Firma untersteht dem DSG – und **zusätzlich** der **[[DSGVO]]**, wenn sie Personen in der EU Waren oder Dienste **anbietet** oder deren Verhalten **beobachtet**. Berate mit Fragen, Fakten und klaren Grenzen: Die rechtliche Beurteilung gehört zu einer Fachperson, die Umsetzung zu dir.
:::

## Gilt auch die DSGVO?

```mermaid
flowchart TD
  A[Schweizer Firma ohne Niederlassung in der EU] --> B{Angebot richtet sich<br/>an Personen in der EU?}
  B -- ja --> D[DSGVO gilt zusätzlich]
  B -- nein --> C{Verhalten von Personen<br/>in der EU beobachtet?}
  C -- ja --> D
  C -- nein --> E[DSG genügt im Grundsatz]
```

Es zählt die **erkennbare Absicht**: Preise in Euro, Lieferung nach Deutschland oder gezielte Werbung in Österreich sprechen dafür. Dass eine Website bloss aus der EU **aufrufbar** ist, genügt nicht.

## Die praktischen Unterschiede

| Punkt | DSG (Schweiz) | DSGVO (EU) |
|---|---|---|
| Grundlage | Private: erlaubt, solange Grundsätze und Persönlichkeit gewahrt | jede Bearbeitung braucht eine Rechtsgrundlage |
| Meldung einer Verletzung | so rasch als möglich, bei voraussichtlich **hohem** Risiko | in der Regel innert **72 Stunden**, ausser ohne Risiko |
| Sanktion | Busse bis **CHF 250’000** gegen verantwortliche **Personen**, bei Vorsatz | bis **20 Mio. Euro** oder **4 %** des weltweiten Jahresumsatzes, gegen das Unternehmen |
| Vertretung | – | oft ein **Vertreter in der EU** nötig |

:::falle «Die Firma zahlt die Busse»
Die Schweizer Strafbestimmungen treffen in erster Linie die **handelnde Person**, etwa bei vorsätzlich falscher Auskunft, unerlaubter Bekanntgabe ins Ausland oder fehlenden Mindestanforderungen an die Sicherheit. Das gehört auf den Tisch der Geschäftsleitung.
:::

## Berufsgeheimnis und heikle Branchen

Praxen, Anwaltskanzleien und Beratungsstellen unterstehen neben dem Datenschutz oft einem **Berufsgeheimnis**, dessen Verletzung strafbar ist (Art. 321 StGB). Dann reicht ein üblicher Auftragsbearbeitungsvertrag nicht zwingend: Kläre vorab, ob ein Cloud-Dienst und ein Zugriff aus dem Ausland zulässig sind.

:::gem Deine eigene Rolle zuerst klären
Sobald du Zugang zur Produktionsdatenbank hast, **bearbeitest** du Daten – auch beim Fehlersuchen. Regle Auftragsbearbeitung, Vertraulichkeit, Zugriffsweg und Löschen am Vertragsende, bevor du den ersten Schlüssel erhältst.
:::

## Fallbeispiel

Ein Fitnessstudio in Basel will eine App: Mitgliedschaft, Kursbuchung, freiwillige Trainingsdaten. Ein Teil der Mitglieder wohnt in Deutschland.

| Frage | Befund |
|---|---|
| DSGVO? | wahrscheinlich ja, wenn das Angebot sich gezielt auch an Personen jenseits der Grenze richtet |
| Heikle Daten? | Trainings- und Körperwerte können Gesundheitsdaten sein |
| Massnahmen | Gesundheitsangaben freiwillig, getrennt, ausdrückliche Einwilligung; Folgenabschätzung prüfen |
| Meldeweg | im Vertrag: Dienstleister meldet dem Studio am selben Tag |
| Offen für die Fachperson | Rechtsgrundlage nach DSGVO, EU-Vertreter, Wortlaut der Erklärung |

:::bildlich Der Bauführer und der Statiker
Du bist der Bauführer: Du erkennst, wo eine tragende Wand betroffen ist, planst die Stützen und holst **rechtzeitig** den Statiker. Die Berechnung unterschreibt er, nicht du.
:::

## Das Restrisiko benennen

Sag, was bleibt: Zugriffe durch den Anbieter, Recht am Konzernsitz, menschliche Fehler, Daten in Backups. Ein Satz wie «Mit diesem Dienst ist alles DSG-konform» ist nie haltbar – Konformität hängt davon ab, **wie** der Kunde ihn nutzt.

:::berater
Liefere drei Listen: **umgesetzt** (technisch belegbar), **zu entscheiden** (durch die Geschäftsleitung), **zu prüfen** (durch eine Rechtsfachperson). Damit hilfst du mehr als mit jedem Gutachten-Ton – und haftest nicht für Aussagen, die du nicht verantworten kannst.
:::

:::spickzettel
- DSGVO zusätzlich bei **Angebot** an oder **Beobachtung** von Personen in der EU
- EU: Rechtsgrundlage, **72 h**, Umsatzbussen, Vertreter
- CH: so rasch als möglich, bis **CHF 250’000** gegen **Personen**
- Berufsgeheimnis separat prüfen
- Eigene Rolle als Auftragsbearbeiter regeln
- Umgesetzt · zu entscheiden · zu prüfen
:::

:::selbstcheck 3
:::
