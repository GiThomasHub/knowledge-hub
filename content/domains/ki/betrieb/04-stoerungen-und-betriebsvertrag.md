---
title: Störungen meistern und den Betrieb offerieren
level: L4
summary: Ein Ablauf für den Ernstfall, ehrliche Wiederherstellungsziele, Meldepflichten in der Schweiz, das Nachbereiten ohne Schuldige und eine Betriebsofferte mit Kosten in CHF.
competencies: [ki-ops-04]
volatility: hoch
last_verified: 2026-12-29
sources:
  - https://sre.google/resources/practices-and-processes/incident-management-guide/ (Störungen nachbereiten ohne Schuldzuweisung)
  - https://sre.google/workbook/implementing-slos/ (Zielwert und Fehlerbudget)
  - https://supabase.com/docs/guides/platform/backups (tägliche Backups, Wiederherstellung mit Unterbruch, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/platform/manage-your-usage/point-in-time-recovery (Preis PITR, geprüft 29.12.2026)
  - https://supabase.com/features/database-backups (Wiederherstellungspunkt bei PITR)
  - https://supabase.com/llms-full.txt (Kosten je Projekt)
  - https://www.fedlex.admin.ch/eli/cc/2022/491/de (Art. 24 Meldung von Verletzungen)
  - https://databreach.edoeb.admin.ch/report (Meldeportal des EDÖB)
  - https://www.bacs.admin.ch/de/informationen-zur-meldepflicht (Meldepflicht kritische Infrastrukturen)
  - https://www.fxstreet.com/news/swiss-franc-trades-flat-against-us-dollar-ahead-of-us-pce-inflation-data-202612230320 (Wechselkurs 23.12.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Störungsmanagement und Betriebsofferte für Schweizer KMU: Ablauf bei Ausfall, RPO und RTO, Supabase Backups und PITR, Verfügbarkeit in Stunden pro Monat, revDSG Art. 24 an EDÖB, Meldepflicht BACS für kritische Infrastrukturen, blameless Postmortem, Runbook, Betriebsleistungen und Kosten in CHF"
---

:::tldr
Im Ernstfall zählt ein **vorher** geschriebener Ablauf: erkennen, eindämmen, informieren, beheben, nachbereiten. Versprich nur Zeiten, die du **geprobt** hast. Und verkaufe Betrieb als eigene Leistung mit klaren Grenzen – sonst leistest du ihn gratis und ohne Schutz.
:::

## Der Ablauf

```mermaid
flowchart TD
  A["1 · Erkennen und notieren"] --> B["2 · Einstufen:<br/>wer ist betroffen, sind Daten im Spiel?"]
  B --> C["3 · Eindämmen:<br/>zurückrollen, sperren, abschalten"]
  C --> D["4 · Informieren:<br/>Kunde, Betroffene, Stellen"]
  D --> E["5 · Beheben und prüfen"]
  E --> F["6 · Nachbereiten"]
```

- **Eine Person führt**, auch wenn ihr nur zu zweit seid. Sie entscheidet und hält die Zeitleiste fest.
- **Erst eindämmen, dann verstehen:** Ein Deploy als Auslöser wird zurückgenommen, bevor die Ursache geklärt ist.
- **Ausnahme Angriff:** Beweise sichern, bevor etwas geändert wird, und dem Ablauf in [Standards und Vorfall](#/l/secure-coding/standards-und-vorfall) folgen.

:::bildlich Brandalarm
Niemand erfindet den Fluchtweg, während es brennt. Der Plan hängt an der Wand, der Sammelplatz ist bekannt, eine Person zählt die Köpfe. Die Untersuchung, warum der Toaster brannte, kommt **danach**.
:::

## Das Runbook: eine Seite, die nachts hilft

| Abschnitt | Inhalt |
|---|---|
| Kontakte | wer entscheidet, Vertretung, Ansprechperson beim Kunden |
| Zugänge | wo die Zugänge liegen (Passwortmanager), **nicht** die Passwörter selbst |
| Teile der App | Oberfläche, Datenbank, Funktionen, Domain, Mailversand |
| Häufige Fälle | «Login geht nicht», «Seite leer», «Projekt pausiert» mit ersten Schritten |
| Notbremsen | Deploy zurücknehmen, Anmeldung sperren, Schlüssel tauschen |
| Kommunikation | Textvorlage für die erste Meldung |

:::gem Das Runbook gehört nicht nur ins ausgefallene System
Liegt die Anleitung nur in der App oder im Konto, das gerade gesperrt ist, nützt sie nichts. Eine zweite Kopie ausserhalb – auch ausgedruckt – kostet nichts.
:::

## Wiederherstellungsziele ehrlich nennen

- **RPO** (Recovery Point Objective): Wie viele Daten dürfen höchstens verloren gehen, gemessen in Zeit?
- **RTO** (Recovery Time Objective): Wie lange darf es dauern, bis es wieder läuft?

| Sicherung bei Supabase | Möglicher Datenverlust | Zusatzkosten |
|---|---|---|
| Gratisplan, kein eigener Export | alles | 0 |
| Pro, tägliche Backups (7 Tage) | bis zu rund einem Tag | im Plan |
| Pro mit Point-in-Time-Recovery (7 Tage) | rund zwei Minuten im schlechtesten Fall | etwa USD 100 pro Projekt und Monat, dazu mindestens Rechenstufe «Small» |

Während der Wiederherstellung ist das Projekt **nicht erreichbar**, je grösser die Datenbank, desto länger. Die RTO kennst du erst, wenn du einmal wiederhergestellt und die Zeit gestoppt hast.

## Verfügbarkeit in Stunden übersetzen

| Zugesagt | Erlaubter Ausfall pro Monat (730 Stunden) |
|---|---|
| 99 % | rund 7.3 Stunden |
| 99,5 % | rund 3.7 Stunden |
| 99,9 % | rund 44 Minuten |

Der Rest bis 100 % heisst **Fehlerbudget**: So viel darf schiefgehen. Ist es aufgebraucht, wird stabilisiert statt neu gebaut.

:::falle Mehr versprechen als die Lieferanten
Deine App hängt an Datenbank, Hosting, Mailversand und Domain. Fällt eines aus, fällt sie mit. Sage keine Verfügbarkeit zu, die dir deine Anbieter selbst nicht vertraglich zusichern, und keine Reaktion rund um die Uhr, wenn du allein bist und schläfst.
:::

## Meldepflichten in der Schweiz

| Lage | Wer meldet wem | Frist |
|---|---|---|
| Datensicherheit verletzt, voraussichtlich **hohes Risiko** für Betroffene | Verantwortliche an den **EDÖB** (Portal DataBreach), Art. 24 DSG | so rasch als möglich |
| Du bearbeitest Daten **für** den Kunden | du an den **Kunden** | so rasch als möglich |
| Schutz der Betroffenen verlangt es, oder der EDÖB | Verantwortliche an die **Betroffenen** | – |
| Cyberangriff auf eine **kritische Infrastruktur** | Betreiberin ans **BACS** (seit 01.04.2025) | 24 Stunden nach Entdeckung |

Als Dienstleister bist du meist **Auftragsbearbeiter**: Du meldest dem Kunden, er entscheidet über die Meldung. Lege darum im Vertrag fest, wen du wie schnell erreichst. Das ist eine Orientierung, keine Rechtsberatung.

## Nachbereiten ohne Schuldige

Nach jeder grösseren Störung: **Was geschah, warum war das möglich, was ändern wir?** Gesucht werden Lücken in System und Ablauf, nicht die Person, die geklickt hat. Wer Strafe fürchtet, verschweigt. Jede Massnahme bekommt eine verantwortliche Person und ein Datum.

## Die Betriebsofferte

Rechenannahmen: **CHF 0.87 je USD** (Ende Dezember 2026), Stundenansatz **CHF 150** als Beispiel, ohne Steuern.

| Posten (kleine Kunden-App, pro Monat) | Betrag |
|---|---|
| Supabase Pro mit Produktion und Test (USD 35) | rund CHF 30 |
| Überwachung im Gratisplan | CHF 0 |
| 2 Stunden Pflege: Updates, Kontrolle, Probe der Wiederherstellung | CHF 300 |
| **Summe** | **rund CHF 330** |
| Option Point-in-Time-Recovery (USD 100, plus USD 5 für «Small» statt «Micro») | rund CHF 90 zusätzlich |

In die Offerte gehören ausserdem: **was** enthalten ist, **was nicht** (neue Funktionen, Datenmigrationen), Reaktionszeiten mit Geschäftszeiten, wem die Konten gehören, wie man kündigt und was dann übergeben wird.

:::berater
Die Kosten sind fast nur **Zeit**, nicht Infrastruktur. Stelle dem Kunden die Gegenfrage: «Was kostet euch ein Tag ohne die App?» Liegt die Antwort weit unter CHF 330 im Monat, genügt ein kleineres Paket – und das sagst du auch.
:::

:::spickzettel
- Erkennen → einstufen → **eindämmen** → informieren → beheben → nachbereiten
- Runbook: eine Seite, auch ausserhalb des Systems
- **RPO** = Datenverlust, **RTO** = Ausfallzeit, beides **proben**
- 99,9 % = rund 44 Minuten pro Monat
- DSG Art. 24: so rasch als möglich; kritische Infrastruktur: BACS 24 h
- Offerte: enthalten, nicht enthalten, Zeiten, Konten, Ausstieg
:::

:::selbstcheck 3
:::
