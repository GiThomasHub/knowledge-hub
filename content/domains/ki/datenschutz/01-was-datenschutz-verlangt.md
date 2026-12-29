---
title: Datenschutz im Alltag – was Personendaten sind und welche Regeln gelten
level: L1
summary: Was das Datenschutzgesetz schützt, wer in einem Projekt verantwortlich ist, welche Daten besonders heikel sind und welche Grundsätze jede App einhalten muss.
competencies: [ki-dsg-01]
volatility: mittel
last_verified: 2026-12-29
sources:
  - https://www.fedlex.admin.ch/eli/cc/2022/491/de (DSG Art. 5, 6, 7, 8, 30, 31, geprüft 29.12.2026)
  - https://www.edoeb.admin.ch (Aufsichtsstelle EDÖB)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Schweizer Datenschutzgesetz (revDSG, seit 01.09.2023) für App-Entwickler: Personendaten, besonders schützenswerte Daten, Verantwortlicher und Auftragsbearbeiter, Grundsätze Rechtmässigkeit, Treu und Glauben, Verhältnismässigkeit, Zweckbindung, Richtigkeit, Löschen; Unterschied Datenschutz und Datensicherheit; Schweiz"
---

:::tldr
**[[Personendaten]]** sind alle Angaben, die sich auf eine bestimmte oder bestimmbare Person beziehen – auch eine E-Mail-Adresse, eine IP-Adresse oder eine Kundennummer. Wer entscheidet, **wozu** und **wie** sie bearbeitet werden, ist **verantwortlich**. Die Kurzregel: **nur was nötig ist, nur wofür angekündigt, und wieder weg, wenn erledigt.**
:::

Die Lektion bezieht sich auf das revidierte Datenschutzgesetz (**[[revDSG]]**), in Kraft seit dem 01.09.2023. Sie ist eine Orientierung, **keine Rechtsberatung**.

## Was geschützt ist

Geschützt sind **natürliche** Personen. Seit der Revision fallen Daten über Firmen nicht mehr darunter – die Ansprechperson bei der Firma aber sehr wohl.

| Art | Beispiele |
|---|---|
| **Personendaten** | Name, E-Mail, Telefon, Foto, IP-Adresse, Kundennummer, Standort, Kaufverlauf |
| **Besonders schützenswert** | Gesundheit, Intimsphäre, religiöse, weltanschauliche, politische oder gewerkschaftliche Ansichten, Rasse oder Ethnie, genetische und eindeutig identifizierende biometrische Daten, Strafverfahren und Sanktionen, Sozialhilfe |
| **Keine Personendaten** | wirklich **anonyme** Zahlen, etwa «40 % buchen abends» |

:::falle «Wir speichern ja keinen Namen»
Eine interne ID, die sich in einer anderen Tabelle auf eine Person zurückführen lässt, ist **pseudonym**, nicht anonym. Pseudonyme Daten bleiben Personendaten. Anonym ist erst, was niemand mit vernünftigem Aufwand mehr zuordnen kann.
:::

:::gem Freitextfelder sind die versteckte Gefahr
Ein Feld «Bemerkung» bei einer Terminbuchung füllt sich von selbst mit Diagnosen, Allergien und Familiengeschichten. Damit bearbeitest du besonders schützenswerte Daten, ohne es je geplant zu haben. Lass das Feld weg oder ersetze es durch eine Auswahl.
:::

## Wer welche Rolle hat

| Rolle | Wer ist das? | Beispiel |
|---|---|---|
| **Betroffene Person** | um deren Daten es geht | die Kundin, die bucht |
| **Verantwortliche** | entscheidet über Zweck und Mittel | die Physiotherapiepraxis |
| **Auftragsbearbeiterin** | bearbeitet im Auftrag | du als Dienstleister, Supabase als Hoster |

**Bearbeiten** ist fast alles: erheben, speichern, anschauen, verändern, weitergeben, archivieren, löschen.

:::bildlich Die Garderobe
Die Besucherin gibt ihren Mantel ab (betroffene Person). Das Theater entscheidet, dass es eine Garderobe gibt und was dort geschieht (verantwortlich). Die Firma, die sie betreibt, hängt Mäntel nach Anweisung auf (Auftragsbearbeiterin). Sie darf keinen Mantel ausleihen, nur weil er gerade bei ihr hängt.
:::

## Die Grundsätze

| Grundsatz | Heisst in deiner App |
|---|---|
| **Rechtmässig und nach Treu und Glauben** | nichts Heimliches |
| **Verhältnismässig** | nur Felder, die du für den Zweck brauchst |
| **Zweck erkennbar** | die Buchungsadresse nicht einfach für Werbung nutzen |
| **Richtig** | Personen können Fehler korrigieren lassen |
| **Löschen oder anonymisieren** | sobald die Daten nicht mehr nötig sind |

Dazu kommen **Datensicherheit** (angemessener Schutz) und **Datenschutz durch Technik und Voreinstellungen**: von Anfang an mitplanen, und die Voreinstellung ist die sparsamste.

:::merke Anders als in der EU
Private brauchen in der Schweiz **nicht für jede Bearbeitung eine Einwilligung**. Solange die Grundsätze eingehalten sind, ist die Bearbeitung im Normalfall erlaubt. Eine Rechtfertigung braucht es, wenn sie die Persönlichkeit verletzt – etwa gegen den ausdrücklichen Willen der Person oder bei Weitergabe besonders schützenswerter Daten an Dritte.
:::

## Datenschutz oder Datensicherheit?

| | Datenschutz | Datensicherheit |
|---|---|---|
| Frage | **Darf** ich diese Daten so nutzen? | Sind sie **vor Zugriff und Verlust** geschützt? |
| Beispiel | Werbung an Buchungsadressen | fehlende Zugriffsregel in der Datenbank |

Beides ist nötig. Eine perfekt verschlüsselte Sammlung, die es gar nicht geben dürfte, bleibt ein Problem.

:::berater
Die wirksamste Frage im ersten Gespräch: «Welches Feld könnten wir **weglassen**?» Jedes nicht erhobene Datum muss nicht geschützt, erklärt, herausgegeben oder gelöscht werden.
:::

:::spickzettel
- Personendaten = Bezug zu einer **bestimmten oder bestimmbaren** Person
- Pseudonym ≠ anonym
- Verantwortlich entscheidet, Auftragsbearbeiter führt aus
- Verhältnismässig, Zweck erkennbar, richtig, löschen
- Datenschutz = **dürfen** · Sicherheit = **schützen**
:::

:::selbstcheck 3
:::
