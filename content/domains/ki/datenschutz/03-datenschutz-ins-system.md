---
title: Datenschutz ins System einbauen – Datensparsamkeit, Löschkonzept, Protokoll und Folgenabschätzung
level: L3
summary: Wie du Datenschutz im Datenmodell verankerst statt in Versprechen – mit Trennung, Fristen, automatischem Löschen, Zugriffsprotokoll und der Prüfung, wann eine Folgenabschätzung fällig ist.
competencies: [ki-dsg-03]
volatility: mittel
last_verified: 2026-12-29
sources:
  - https://www.fedlex.admin.ch/eli/cc/2022/491/de (DSG Art. 7, 22 und 23, geprüft 29.12.2026)
  - https://datenrecht.ch/wp-content/uploads/Anderungen-der-DSV-251201.pdf (Art. 4 DSV Protokollierung, Fassung 01.12.2025, geprüft 29.12.2026)
  - https://www.edoeb.admin.ch/dam/edoeb/de/Dokumente/datenschutz/leitfaden_tom.pdf.download.pdf/TOM_DE.pdf (EDÖB-Leitfaden technische und organisatorische Massnahmen)
  - https://www.edoeb.admin.ch/dam/edoeb/de/Dokumente/datenschutz/Empfehlung%20Protokollierung%20nach%20DSV%20-%20Private.pdf.download.pdf/Empfehlung%20Protokollierung%20nach%20DSV%20-%20Private.pdf (EDÖB-Empfehlungen zur Protokollierung)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Privacy by Design und Default in PostgreSQL und Supabase: Datensparsamkeit, Trennung heikler Daten, Pseudonymisierung und Anonymisierung, Löschkonzept mit Fristen und geplantem Löschjob, Protokollierung nach Art. 4 DSV mindestens ein Jahr, Datenschutz-Folgenabschätzung Art. 22 DSG, Testdaten; Schweiz, Windows"
---

:::tldr
Datenschutz, der nur in einem Dokument steht, hält nicht. Baue ihn ein: **weniger Felder**, heikle Daten **getrennt**, **Fristen als Code**, Zugriffe **nachvollziehbar** – und prüfe **vor** dem Bau, ob das Vorhaben eine Folgenabschätzung braucht.
:::

## Vier Hebel im Datenmodell

| Hebel | Beispiel |
|---|---|
| **Weglassen** | Geburtsjahr statt Geburtsdatum, keine AHV-Nummer «für alle Fälle» |
| **Trennen** | Gesundheitsangaben in eigener Tabelle mit eigener, strengerer Regel |
| **Ersetzen** | Auswertungen mit internen IDs statt Namen |
| **Vergröbern** | für Statistik nur Monat und PLZ-Region, ohne Einzelfälle |

```sql
create table kunde (
  id uuid primary key,
  name text not null,
  email text not null,
  geloescht_am timestamptz
);

create table kunde_gesundheit (   -- nur Fachpersonen
  kunde_id uuid primary key references kunde(id) on delete cascade,
  hinweis text
);
alter table kunde_gesundheit enable row level security;
```

Ohne Policy kommt über die API niemand an die zweite Tabelle. Welche Rollen lesen dürfen, legst du bewusst fest ([Zugriffsrechte bauen](#/l/login/zugriffsrechte-bauen)).

:::gem Voreinstellungen zählen als Entscheid
«Profil öffentlich», «Newsletter angehakt», «alle im Team sehen alles»: Solche Voreinstellungen ändert kaum jemand. Setze die **sparsamste** Variante als Standard – das verlangt das Gesetz, und es kostet nur eine Zeile.
:::

## Das Löschkonzept

Für jede Datenart: **Auslöser, Frist, Aktion, wer**.

| Daten | Frist läuft ab | Frist (Beispiel) | Aktion |
|---|---|---|---|
| Buchungsanfrage ohne Termin | Eingang | 3 Monate | löschen |
| Kundenkonto | letzte Nutzung | 2 Jahre | vorher per Mail warnen, dann löschen |
| Rechnung | Ende Geschäftsjahr | 10 Jahre | getrennt aufbewahren |
| Fehler- und Zugriffslogs | Eintrag | nach Zweck | automatisch verwerfen |

Die Beispielfristen sind Vorschläge; der Verantwortliche legt sie fest und begründet sie.

```sql
delete from buchungsanfrage
where termin_id is null
  and erstellt_am < now() - interval '3 months';
```

Lass das als **geplanten Job** laufen ([Trigger und Events](#/l/cloud-hosting/trigger-und-events)), protokolliere, wie viele Zeilen gelöscht wurden, und überwache, dass er läuft.

:::falle Gelöscht-Markierung mit Löschen verwechselt
Ein Feld `geloescht_am` blendet Daten aus, **entfernt sie aber nicht**. Das ist als Papierkorb mit kurzer Frist in Ordnung, wenn danach wirklich gelöscht oder anonymisiert wird.
:::

## Zugriffe protokollieren

Für die meisten kleinen Apps genügen gezielte Einträge bei heiklen Aktionen: Export, Löschung, Zugriff durch Admins.

Strenger wird es, wenn **besonders schützenswerte Daten in grossem Umfang** automatisiert bearbeitet werden (oder Profiling mit hohem Risiko) **und** vorbeugende Massnahmen den Schutz nicht gewährleisten. Dann verlangt die Verordnung ein Protokoll: wer, was, wann und gegebenenfalls an wen, **mindestens ein Jahr** aufbewahrt und **getrennt** vom System mit den Daten.

:::falle Die Plattform-Logs reichen dafür nicht
Logs, die nach einem oder sieben Tagen verschwinden, sind für die Fehlersuche gedacht ([Logs und Alarme](#/l/betrieb/logs-ueberwachung-alarme)). Eine Protokollpflicht erfüllst du damit nicht.
:::

## Folgenabschätzung: wann vorher prüfen?

Eine **[[Datenschutz-Folgenabschätzung]]** ist Pflicht, wenn eine geplante Bearbeitung ein **hohes Risiko** für die Persönlichkeit oder die Grundrechte mit sich bringen kann – etwa bei neuen Technologien, umfangreicher Bearbeitung besonders schützenswerter Daten oder systematischer Überwachung öffentlicher Bereiche.

```mermaid
flowchart TD
  A[Neues Vorhaben] --> B{Heikle Daten, neue Technik<br/>oder Überwachung in grossem Umfang?}
  B -- nein --> C[Entscheid kurz notieren]
  B -- ja --> D[Folgenabschätzung:<br/>Bearbeitung, Risiken, Massnahmen]
  D --> E{Hohes Restrisiko?}
  E -- nein --> F[umsetzen und dokumentieren]
  E -- ja --> G[EDÖB oder Datenschutzberater<br/>konsultieren]
```

:::bildlich Baubewilligung
Die Folgenabschätzung ist die Prüfung **vor** dem Aushub. Beim Gartenhäuschen reicht ein Blick, beim Mehrfamilienhaus braucht es Pläne. Nachträglich ist jede Änderung teuer.
:::

:::berater
Bring die Löschfristen als **Tabelle zum Ausfüllen** mit ins Konzeptgespräch. Eine leere Spalte «Frist» löst die Diskussion aus, die ein Absatz über Datenschutz nie auslöst.
:::

:::spickzettel
- Weglassen, trennen, ersetzen, vergröbern
- Voreinstellung = sparsamste Variante
- Löschkonzept: Auslöser, Frist, Aktion, wer → **als Job**
- Soft Delete ist kein Löschen
- Protokollpflicht: heikle Daten in grossem Umfang → **≥ 1 Jahr, getrennt**
- Hohes Risiko → **Folgenabschätzung vor** dem Bau
:::

:::selbstcheck 3
:::
