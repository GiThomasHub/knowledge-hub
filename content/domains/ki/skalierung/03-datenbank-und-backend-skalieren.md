---
title: Datenbank und Backend skalieren – in der richtigen Reihenfolge
level: L3
summary: Von Index und Seitenladen über Connection Pooling und grössere Rechenstufe bis zu Lesekopien, Warteschlangen und Sharding – was jede Stufe löst, was sie kostet und wann sie zu früh kommt.
competencies: [ki-skl-03]
volatility: hoch
last_verified: 2026-12-29
sources:
  - https://supabase.com/docs/guides/database/connecting-to-postgres (Session- und Transaction-Modus, Prepared Statements, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/database/replication/read-replicas/getting-started (Voraussetzungen und Verzögerung, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/database/replication/read-replicas (nur GET über die REST-API)
  - https://supabase.com/pricing.md (Rechenstufen und Verbindungen, geprüft 29.12.2026)
  - https://www.postgresql.org/docs/current/using-explain.html (EXPLAIN ANALYZE)
  - https://www.postgresql.org/docs/current/ddl-partitioning.html (Partitionierung)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "PostgreSQL und Supabase skalieren: EXPLAIN ANALYZE, Index, N+1, Seitenweise laden, Connection Pooler Session 5432 und Transaction 6543 ohne Prepared Statements, Rechenstufen Micro Small Medium, Read Replicas ab Pro mit Small und asynchroner Verzögerung, Warteschlangen, Partitionierung gegen Sharding; Kosten in CHF"
---

:::tldr
Reihenfolge: **Abfragen reparieren → Verbindungen bündeln → grössere Maschine → Lesen verteilen → Arbeit verschieben → Daten aufteilen.** Jede Stufe ist teurer und komplizierter als die vorherige. Die meisten Apps brauchen nur die ersten drei.
:::

## Stufe 1: die Abfragen

```sql
explain analyze
select * from bestellung where kunde_id = '…' order by erstellt_am desc limit 20;
```

Ein `Seq Scan` über eine grosse Tabelle zeigt, dass alle Zeilen gelesen werden. Mit passendem Index:

```sql
create index on bestellung (kunde_id, erstellt_am desc);
```

`explain analyze` führt die Abfrage **wirklich aus** – bei `update` oder `delete` also nur in Test oder in einer Transaktion mit `rollback`.

Ebenfalls häufig:

- **[[N+1-Problem]]:** eine Abfrage für die Liste, dann je Zeile eine weitere. Besser ein Join oder eine verschachtelte Abfrage.
- **Alles laden:** immer `limit` und seitenweise.
- **Zu viele Spalten:** nur holen, was angezeigt wird.

## Stufe 2: Verbindungen bündeln

Jede Verbindung zur Datenbank kostet Speicher, und ihre Zahl ist begrenzt. Serverless-Funktionen öffnen viele kurze Verbindungen. Ein **[[Connection Pooling|Pooler]]** teilt wenige echte Verbindungen auf viele Anfragen auf.

| Weg bei Supabase | Port | Für |
|---|---|---|
| Direkt | 5432 | Server, die dauernd laufen (IPv6) |
| Pooler **Session** | 5432 | wie direkt, über IPv4 |
| Pooler **Transaction** | 6543 | Serverless und Edge Functions |

:::falle Prepared Statements im Transaction-Modus
Der geteilte Pooler unterstützt sie dort nicht. Fehler wie «prepared statement already exists» verschwinden, wenn du sie in deiner Datenbankbibliothek abschaltest.
:::

Wer nur über `supabase-js` zugreift, nutzt die REST-API und muss sich um Verbindungen nicht kümmern. Die Grundlagen stehen bei [Zugriff auf Datenbanken](#/l/datenbanken/zugriff-web-und-code).

## Stufe 3: grössere Rechenstufe

| Stufe | USD/Monat | RAM | Verbindungen direkt / Pooler |
|---|---|---|---|
| Micro | 10 | 1 GB | 60 / 200 |
| Small | 15 | 2 GB | 90 / 400 |
| Medium | 60 | 4 GB | 120 / 600 |

Stand 29.12.2026, je Projekt; im Pro-Plan ist ein Guthaben von USD 10 enthalten. Ein Klick, keine Code-Änderung – oft der günstigste Schritt, **nachdem** die Abfragen stimmen.

## Stufe 4: Lesekopien

Eine **[[Read Replica]]** ist eine laufend nachgeführte Kopie, die nur liest.

- Ab dem Pro-Plan und mindestens Rechenstufe «Small»; jede Kopie kostet zusätzlich.
- Über die REST-API nimmt sie nur `GET` an.
- Die Nachführung ist **asynchron**: Die Kopie hinkt etwas hinterher.

:::gem Direkt nach dem Schreiben vom Original lesen
«Ich habe gespeichert und es ist weg»: Die Seite hat von der Kopie gelesen, bevor die Änderung dort ankam. Lies eigene, eben geschriebene Daten vom Hauptserver; Berichte und Suchen dürfen auf die Kopie.
:::

## Stufe 5: Arbeit verschieben

Muss die Person auf das PDF, die E-Mail oder die Auswertung warten? Meist nicht. Lege einen **Auftrag in eine Warteschlange**, antworte sofort und lass einen Arbeiter abarbeiten ([Trigger und Events](#/l/cloud-hosting/trigger-und-events)). Lastspitzen werden so zu einer längeren Schlange statt zu Fehlern.

## Stufe 6: Daten aufteilen

| | Partitionierung | Sharding |
|---|---|---|
| Was | eine grosse Tabelle in Teile, **eine** Datenbank | Daten auf **mehrere** Datenbanken |
| Hilft bei | alten Daten schnell entfernen, gezieltem Lesen | Schreiblast über das, was eine Maschine schafft |
| Preis | überschaubar | Joins und Transaktionen über Grenzen werden schwer |

:::bildlich Bibliothek
Ein **Index** ist der Katalog. Eine **grössere Maschine** ist ein grösserer Lesesaal. **Kopien** sind weitere Exemplare zum Lesen. **Partitionierung** sind Regale nach Jahrgang. **Sharding** sind mehrere Gebäude – und wer Bücher aus zwei Häusern braucht, muss laufen.
:::

:::berater
Fragt ein Kunde nach Sharding, frag nach Zahlen: Zeilen, Schreibvorgänge pro Sekunde, p95 heute. In den allermeisten KMU-Projekten liegt die Lösung in Stufe 1. Sharding verkaufen, das niemand braucht, ist teuer und bindet für Jahre.
:::

:::spickzettel
- Reihenfolge: Abfragen → Pooler → grösser → Kopien → Warteschlange → aufteilen
- `explain analyze` **führt aus**
- Serverless → Pooler **6543**, ohne Prepared Statements
- Kopie hinkt nach: Eigenes vom Original lesen
- Partitionierung ≠ Sharding
:::

:::selbstcheck 3
:::
