---
title: Die Pflichten in deiner App – Erklärung, Verträge, Verzeichnis, Auskunft und Löschen
level: L2
summary: Was eine kleine App mit Konten praktisch braucht, wie du ein Auskunftsgesuch innert Frist beantwortest und warum Löschen und Aufbewahren sich nicht widersprechen.
competencies: [ki-dsg-02]
volatility: mittel
last_verified: 2026-12-29
sources:
  - https://www.fedlex.admin.ch/eli/cc/2022/491/de (DSG Art. 9, 12, 16, 19, 25, 28, geprüft 29.12.2026)
  - https://law.ch/lawinfo/datenschutzrecht/betroffenen-rechte/auskunftsrechte/auskunftsrechte-im-einzelnen/ (Frist nach Art. 18 DSV, geprüft 29.12.2026)
  - https://www.recordinglaw.com/de/switzerland/data-privacy/data-access-request/ (Kostenbeteiligung nach Art. 19 DSV, geprüft 29.12.2026)
  - https://law.ch/lawinfo/datenschutzrecht/instrumente/datenbearbeitungsverzeichnis/ (Ausnahme nach Art. 24 DSV, geprüft 29.12.2026)
  - https://www.kmu.admin.ch/kmu/de/home/praktisches-wissen/finanzielles/buchhaltung-und-revision/elektronische-aufbewahrung-der-geschaeftsbuecher.html (10 Jahre nach Art. 958f OR, geprüft 29.12.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Datenschutzpflichten einer kleinen App nach revDSG: Datenschutzerklärung Art. 19, Auftragsbearbeitungsvertrag Art. 9, Ausland Art. 16, Verzeichnis Art. 12 mit Ausnahme unter 250 Mitarbeitenden, Auskunft Art. 25 innert 30 Tagen kostenlos, Löschen gegen Aufbewahrung 10 Jahre OR 958f, Konto löschen in Supabase; Schweiz, Windows"
---

:::tldr
Fünf Dinge gehören zu fast jeder App mit Konten: eine **Datenschutzerklärung**, **Verträge** mit allen Dienstleistern, eine **Liste der Bearbeitungen**, ein Weg für **Auskunft** (innert 30 Tagen) und ein Weg zum **Löschen** – der die gesetzlichen Aufbewahrungspflichten respektiert.
:::

## 1 · Informieren

Die Datenschutzerklärung nennt mindestens: **wer** verantwortlich ist (mit Kontakt), **wozu** die Daten dienen, **wem** sie weitergegeben werden und bei Bekanntgabe ins Ausland **in welchen Staat**. Mehr zum Livegang in [Domain und Livegang](#/l/cloud-hosting/domain-und-livegang).

:::falle Die kopierte Erklärung
Eine abgeschriebene Vorlage nennt Dienste, die du nicht nutzt, und verschweigt jene, die du nutzt. Schreib sie anhand deiner **wirklichen** Datenflüsse: Hoster, Datenbank, Mailversand, Fehlersammlung, Statistik, KI-Dienst.
:::

## 2 · Verträge und Ausland

Für jeden, der Daten **in deinem Auftrag** bearbeitet, braucht es eine Grundlage, meist einen **Auftragsbearbeitungsvertrag** (englisch DPA). Unterauftragnehmer darf der Anbieter nur mit Genehmigung beiziehen. Liegt oder reicht der Zugriff ins Ausland, braucht es zusätzlich einen angemessenen Schutz oder Garantien, siehe [Die Datenfrage](#/l/ai-security/datenfrage-schweiz).

## 3 · Verzeichnis der Bearbeitungen

Eine Tabelle, die für jeden Zweck festhält, was geschieht:

| Angabe | Zweck «Terminbuchung» | Zweck «Rechnungen» |
|---|---|---|
| Personen | Kundschaft | Kundschaft |
| Daten | Name, E-Mail, Termin | Adresse, Betrag |
| Empfänger | Hoster, Mailversand | Treuhand |
| Ausland | gemäss Vertrag | – |
| Löschfrist | 2 Jahre | 10 Jahre |
| Schutz | Login, RLS | Zugriff nur Buchhaltung |

Unternehmen mit **weniger als 250 Mitarbeitenden** sind von der Pflicht befreit, ausser sie bearbeiten in grossem Umfang besonders schützenswerte Daten oder betreiben Profiling mit hohem Risiko.

:::gem Auch ohne Pflicht führen
Wer eine Auskunft beantworten, eine Verletzung melden oder die Erklärung aktuell halten muss, braucht diese Tabelle ohnehin. Sie passt als Datei ins Repo – **ohne** echte Personendaten.
:::

## 4 · Auskunft und Herausgabe

Jede Person darf fragen, ob und welche Daten du über sie bearbeitest. Die Antwort ist in der Regel **kostenlos** (nur bei unverhältnismässigem Aufwand darf ein Beitrag von höchstens CHF 300 verlangt werden, vorher angekündigt) und braucht **innert 30 Tagen** zu erfolgen. Geht das nicht, teilst du innert dieser Zeit mit, bis wann sie kommt. Unter Bedingungen kann die Person ihre Daten auch in einem gängigen elektronischen Format verlangen.

So sammelst du alles zu einer Person:

```sql
select 'profil' as quelle, to_jsonb(p) as daten from profile p where p.user_id = 'UUID'
union all
select 'termine', to_jsonb(t) from termine t where t.user_id = 'UUID';
```

Vergiss die Orte ausserhalb der Tabellen nicht: **Dateien**, Mails, Fehlersammlung, Newsletter-Dienst.

:::falle Auskunft an die falsche Person
«Ich bin Frau Keller, schickt mir alles» reicht nicht. Prüfe die Identität, am einfachsten: Das Gesuch kommt aus dem **angemeldeten Konto** oder wird über die hinterlegte Adresse bestätigt. Sonst wird die Auskunft selbst zur Datenschutzverletzung.
:::

## 5 · Löschen und Aufbewahren

Daten, die für den Zweck nicht mehr nötig sind, werden gelöscht oder anonymisiert. Gleichzeitig verlangt das Obligationenrecht, **Geschäftsbücher und Buchungsbelege zehn Jahre** aufzubewahren.

:::bildlich Aktenschrank mit zwei Schubladen
In der einen liegt, was du zum Arbeiten brauchst – die wird regelmässig geleert. In der anderen liegt, was du aufheben **musst** – abgeschlossen, kaum jemand hat den Schlüssel, und niemand holt daraus Adressen für Werbung.
:::

Praktisch heisst «Konto löschen»:

1. Profil, Termine, Dateien löschen.
2. Rechnungen behalten, aber vom Konto **trennen** und den Zugriff beschränken.
3. Anmeldekonto entfernen.
4. Dienstleister nachziehen (Newsletter, Fehlersammlung).
5. Wissen: In **Backups** bleiben die Daten, bis diese ablaufen. Nach einer Wiederherstellung musst du Löschungen erneut ausführen – führe dafür eine Liste der gelöschten IDs.

:::berater
Lass den Kunden **vor** dem Bau entscheiden, wie lange was bleibt. Nachträglich eine Löschregel in zwei Jahre alte Daten zu bringen, ist mühsam und streitanfällig.
:::

:::spickzettel
- Erklärung aus den **echten** Datenflüssen
- Auftragsbearbeitung vertraglich regeln, Ausland prüfen
- Verzeichnis: Zweck, Daten, Empfänger, Frist, Schutz
- Auskunft: **30 Tage**, in der Regel kostenlos, Identität prüfen
- Löschen **und** 10 Jahre Buchhaltung: trennen
- Backups mitdenken
:::

:::selbstcheck 3
:::
