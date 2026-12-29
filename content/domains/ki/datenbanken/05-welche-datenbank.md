---
title: Welche Datenbank? PostgreSQL, SQLite, MongoDB, Redis und Co. im Vergleich
level: L3
summary: Wie du anhand von Datenform, Konsistenzbedarf, Last und Betrieb die passende Datenbank wählst – warum PostgreSQL der vernünftige Standard ist und wann SQLite, DuckDB, MySQL, MongoDB, Redis/Valkey, Firestore oder ein Data Warehouse besser passen.
competencies: [ki-db-05]
volatility: mittel
last_verified: 2026-12-01
sources:
  - https://www.postgresql.org/about/news/postgresql-19-released-3449/ (PostgreSQL 19, 19.11.2026)
  - https://www.postgresql.org/support/versioning/ (Supportdauer, PostgreSQL 14 Ende 12.11.2026)
  - https://www.mongodb.com/pricing (Atlas Free Cluster 512 MB, Stand 01.12.2026)
  - https://redis.io/blog/agplv3/ (Redis 8 mit AGPLv3-Option)
  - "https://redis.io/blog/what-is-valkey/ (Valkey mit BSD-Lizenz unter der Linux Foundation)"
  - https://www.databricks.com/blog/databricks-neon (Neon gehört zu Databricks)
  - https://neon.com/docs/introduction/scale-to-zero
  - https://neon.com/docs/changelog/2026-09-18 (Neon-Backend allgemein verfügbar, geprüft 29.12.2026)
  - https://cloud.google.com/firestore/pricing (Firestore-Gratiskontingent)
prompts: [mehr, beispiele, pruef-mich, kundengespraech]
prompt_context: "Datenbankwahl: Kriterien Datenform, Beziehungen, Konsistenz, Lese-/Schreiblast, Auswertungen, Betrieb, Team-Know-how, Lizenz; Standard PostgreSQL (SQL, JSONB, Erweiterungen pgvector und PostGIS, überall verwaltet verfügbar, PostgreSQL 19 seit 19.11.2026); SQLite (Datei, lokal, eingebettet), DuckDB (Analysen auf Dateien), MySQL/MariaDB (Webhosting, WordPress), MongoDB (Dokumente, Atlas Free 512 MB), Redis/Valkey (In-Memory-Cache, Sessions, Warteschlangen; Redis 8 mit AGPLv3-Option, Valkey BSD unter Linux Foundation), Firestore (mobile Apps mit Firebase), Neon (serverless Postgres, Branching, Scale-to-Zero, gehört zu Databricks, Stand 2026 auch mit Auth, Functions und Objektspeicher als Backend), Data Warehouse (BigQuery, Snowflake) für Auswertungen"
---

:::tldr
**Im Zweifel PostgreSQL.** Es deckt relationale Daten, JSON-Dokumente, Volltext, Geodaten und – mit pgvector – Vektoren ab, ist quelloffen und bei jedem grossen Anbieter verwaltet erhältlich. Andere Datenbanken wählst du, wenn ein **klarer Grund** vorliegt: **SQLite** für lokale oder eingebettete Apps, **DuckDB** für Auswertungen auf Dateien, **Redis/Valkey** als schneller Zwischenspeicher, **MongoDB** oder **Firestore** für stark wechselnde Dokumente und mobile Apps, ein **Data Warehouse** für grosse Analysen. Oft ist die Antwort eine **Kombination**: PostgreSQL als Hauptspeicher plus Redis als Cache.
:::

## Die Entscheidung in fünf Fragen

```mermaid
flowchart TD
  A{"Nur ein Nutzer / lokal / eingebettet?"} -- ja --> S["SQLite"]
  A -- nein --> B{"Vor allem grosse Auswertungen<br/>über viele Daten?"}
  B -- ja --> W["DuckDB (Dateien)<br/>Data Warehouse (BigQuery, Snowflake)"]
  B -- nein --> C{"Nur schneller Zwischenspeicher,<br/>Sessions, Zähler?"}
  C -- ja --> R["Redis / Valkey<br/>(zusätzlich zur Hauptdatenbank)"]
  C -- nein --> D{"Mobile App mit Echtzeit-Sync<br/>im Firebase-Umfeld?"}
  D -- ja --> F["Firestore"]
  D -- nein --> P["PostgreSQL<br/>(verwaltet: Supabase, Neon,<br/>Cloud SQL, RDS …)"]
```

## Die Kandidaten im Vergleich

| Datenbank | Modell | Stärken | Grenzen | Typisch für |
|---|---|---|---|---|
| **PostgreSQL** | relational + JSONB + Erweiterungen | sehr ausgereift, strikte Regeln, riesiges Ökosystem (pgvector, PostGIS), offene Lizenz | braucht Pflege bei sehr hoher Schreiblast; horizontale Skalierung aufwendiger | Standard für Apps, SaaS, interne Tools, RAG |
| **SQLite** | relational, eine Datei | kein Server, null Betrieb, sehr schnell lokal | wenig gleichzeitige Schreiber, kein Netzwerkzugriff | Desktop- und Mobile-Apps, Prototypen, Tests |
| **DuckDB** | analytisch, eine Datei | Auswertungen direkt auf CSV/Parquet, sehr schnell | nicht für viele kleine Transaktionen einer App | Datenanalyse, Berichte, Notebooks |
| **MySQL / MariaDB** | relational | weit verbreitet, viel Hosting-Know-how | weniger Erweiterungen als PostgreSQL | Webhosting, WordPress, bestehende Systeme |
| **MongoDB** | Dokument | flexible Struktur, horizontale Skalierung | Beziehungen und Regeln liegen eher im Code | Inhalte, Kataloge, Daten mit wechselndem Aufbau |
| **Redis / Valkey** | Key-Value im Arbeitsspeicher | extrem schnell, Ablaufzeiten, Warteschlangen | Arbeitsspeicher ist teuer; kein Ersatz für die Hauptdatenbank | Cache, Sessions, Rate Limits, Jobs |
| **Firestore** | Dokument (verwaltet) | Echtzeit-Sync, Offline, direkt aus der App mit Security Rules | proprietär, Abfragen eingeschränkt, Kosten pro Lese-/Schreibvorgang | mobile Apps im Firebase-Umfeld |
| **Data Warehouse** (BigQuery, Snowflake) | analytisch (verwaltet) | Auswertungen über Milliarden Zeilen | nicht für App-Transaktionen; Kosten pro Abfrage beachten | BI, Reporting, Data Science |

**Stand 01.12.2026:** **PostgreSQL 19** ist seit dem 19.11.2026 verfügbar; PostgreSQL 14 erhält seit dem 12.11.2026 keine Korrekturen mehr. Bei neuen Projekten eine aktuelle, unterstützte Hauptversion wählen.

## Drei Entwicklungen, die man kennen sollte

- **Serverless Postgres:** Anbieter wie **Neon** trennen Rechenleistung und Speicher. Die Datenbank fährt bei Inaktivität auf null herunter ([[Scale-to-Zero]]) und lässt sich wie Git **verzweigen** (Branching) – praktisch für Tests und KI-Agenten. Neon gehört seit 2025 zu **Databricks**. **Stand 29.12.2026:** Neon ist nicht mehr nur eine Datenbank. Auth, Functions, Objektspeicher und eine Data API sind laut Changelog vom 18.09.2026 allgemein verfügbar, Neon steht damit auch als [[Backend-as-a-Service]] zur Wahl.
- **Lizenzen bewegen sich:** Redis wechselte 2024 auf Lizenzen, die nicht als Open Source gelten; daraus entstand der Fork **Valkey** unter der Linux Foundation (BSD-Lizenz). Seit **Redis 8** (2025) gibt es zusätzlich die Open-Source-Lizenz **AGPLv3**. Für Firmen heisst das: Lizenz prüfen, bevor man eine Datenbank in ein eigenes Produkt einbaut.
- **Gratisstufen für den Start:** MongoDB Atlas bietet einen dauerhaft kostenlosen Cluster mit 512 MB, Supabase zwei kostenlose PostgreSQL-Projekte, Firestore ein tägliches Gratiskontingent. Für Prototypen reicht das; für Produktion zählen Backup, Support und Region.

:::falle «MongoDB, weil wir das Schema noch nicht kennen»
Ein unklares Schema ist ein Grund, es zu **klären**, nicht, es wegzulassen. Ohne Schema in der Datenbank wandert es in den Code – verstreut, ungeprüft und bei jedem Programm etwas anders. PostgreSQL mit einer `JSONB`-Spalte für die wirklich flexiblen Teile verbindet beides: feste Regeln, wo sie wichtig sind, Flexibilität, wo sie nötig ist.
:::

:::gem Redis neben, nicht statt der Datenbank
Redis bzw. Valkey speichert im Arbeitsspeicher. Das macht es schnell – und bei einem Neustart ohne Persistenz flüchtig. Bewährtes Muster: Die **Wahrheit** liegt in PostgreSQL, Redis hält **Kopien** für schnelle Antworten (Cache mit Ablaufzeit), Sitzungen oder Warteschlangen. Fällt Redis aus, wird die App langsamer, verliert aber keine Daten.
:::

:::berater Im Kundengespräch
Viele Teams wählen die Datenbank nach dem letzten Blogartikel. Gute Gegenfrage: «Welche Fragen wollen Sie Ihren Daten in einem Jahr stellen?» Wer Umsätze pro Kunde und Monat auswerten will, braucht saubere Beziehungen – also eher relational. Ebenso wichtig: Was kann das Team betreiben? Eine Datenbank, die niemand im Haus versteht, ist ein Risiko, auch wenn sie technisch passt.
:::

:::spickzettel
- **Im Zweifel PostgreSQL** (relational + JSONB + pgvector + PostGIS, offen, überall verwaltet)
- **SQLite** = lokal/eingebettet · **DuckDB** = Analysen auf Dateien
- **MySQL/MariaDB** = verbreitet im Webhosting
- **MongoDB/Firestore** = Dokumente, flexible Struktur, Regeln eher im Code
- **Redis/Valkey** = Cache **neben** der Hauptdatenbank
- **Data Warehouse** = grosse Auswertungen, nicht für App-Transaktionen
- Stand 01.12.2026: **PostgreSQL 19** (19.11.2026); PG 14 ohne Support seit 12.11.2026
- **Neon** = serverless Postgres, Branching, Scale-to-Zero (Databricks); seit 2026 auch Auth, Functions und Speicher
- Lizenz prüfen: **Redis 8 AGPLv3-Option**, **Valkey BSD**
:::

:::selbstcheck 3
