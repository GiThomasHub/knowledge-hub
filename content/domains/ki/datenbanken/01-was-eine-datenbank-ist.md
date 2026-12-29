---
title: Was eine Datenbank ist – und welche Arten es gibt
level: L1
summary: Warum Daten in eine Datenbank statt in eine Excel- oder JSON-Datei gehören, was ein Datenbanksystem leistet und wie sich relationale, Dokument-, Key-Value-, Graph-, analytische und Vektor-Datenbanken unterscheiden.
competencies: [ki-db-01]
volatility: tief
last_verified: 2026-12-01
sources:
  - https://www.postgresql.org/docs/current/tutorial-concepts.html
  - https://db-engines.com/en/ranking (Popularitätsrangliste, monatlich)
  - https://db-engines.com/en/article/NoSQL
  - https://redis.io/blog/what-is-valkey/
  - https://cassandra.apache.org/doc/latest/cassandra/architecture/overview.html (Wide-Column, Partition Key, geprüft 29.12.2026)
  - Lektion ai-memory/rag-optimieren (Vektordatenbanken)
prompts: [mehr, einfach, beispiele, pruef-mich, elevator-pitch]
prompt_context: "Datenbank-Grundlagen: warum Datenbank statt Datei (gleichzeitige Zugriffe, Konsistenz, Abfragen, Rechte, Backup), DBMS, Schema; Arten: relational (PostgreSQL, MySQL, SQLite, SQL Server, Oracle), Dokument (MongoDB, Firestore), Key-Value (Redis, Valkey, DynamoDB), Wide-Column (Cassandra, ScyllaDB), Graph (Neo4j), analytisch/spaltenorientiert (DuckDB, BigQuery, Snowflake, ClickHouse), Zeitreihen, Suche, Vektor (pgvector, Qdrant); SQL vs. NoSQL; OLTP vs. OLAP; DB-Engines misst Popularität, nicht Nutzung"
---

:::tldr
Eine **Datenbank** speichert Daten dauerhaft und so, dass **viele gleichzeitig** lesen und schreiben können, ohne sich gegenseitig zu stören, dass **Regeln** eingehalten werden (keine Rechnung ohne Kunde) und dass man **schnell** gezielt suchen kann. Es gibt nicht «die» Datenbank, sondern Familien: **relational** (Tabellen mit SQL), **Dokument**, **Key-Value**, **Wide-Column**, **Graph**, **analytisch**, **Vektor**. Für die meisten Anwendungen ist eine relationale Datenbank – heute meist **PostgreSQL** – der sichere Start.
:::

## Warum nicht einfach eine Datei?

Eine Excel-Tabelle, eine CSV- oder eine JSON-Datei reicht, solange **eine Person** damit arbeitet. Sobald eine App oder ein Agent im Spiel ist, zeigen sich die Grenzen:

| Problem mit einer Datei | Was eine Datenbank leistet |
|---|---|
| Zwei Nutzer speichern gleichzeitig – einer überschreibt den anderen | **Gleichzeitiger Zugriff** ohne Datenverlust |
| Ein Absturz mitten im Speichern hinterlässt eine halbe Datei | **Transaktionen**: ganz oder gar nicht |
| Niemand verhindert eine Rechnung für einen gelöschten Kunden | **Regeln** (Constraints) prüfen jede Änderung |
| Für eine Suche muss die ganze Datei gelesen werden | **Index**: gezielt in Millisekunden finden |
| Jeder, der die Datei hat, sieht alles | **Rechte** pro Nutzer, Tabelle oder sogar Zeile |
| Sicherung von Hand | **Backup** und Wiederherstellung auf einen Zeitpunkt |

Das Programm, das all das leistet, heisst **Datenbank-Managementsystem** (DBMS). Umgangssprachlich sagt man einfach «Datenbank».

:::bildlich Archiv statt Schuhschachtel
Eine Datei ist eine **Schuhschachtel mit Belegen**: für dich allein praktisch. Eine Datenbank ist ein **Archiv mit Archivarin**: Sie nimmt Belege nur vollständig an, prüft, ob alles zusammenpasst, führt ein Register zum schnellen Finden und gibt jeder Person nur die Ordner, die sie sehen darf.
:::

## Die Familien im Überblick

| Art | Wie Daten aussehen | Typische Systeme | Stark bei |
|---|---|---|---|
| **Relational** | Tabellen mit Zeilen und Spalten, verknüpft über Schlüssel, Abfrage mit [[SQL]] | PostgreSQL, MySQL/MariaDB, SQLite, Microsoft SQL Server, Oracle | Geschäftsdaten mit klaren Beziehungen: Kunden, Rechnungen, Bestellungen |
| **Dokument** | JSON-ähnliche Dokumente, flexibel aufgebaut | MongoDB, Google Firestore | Daten mit wechselnder Struktur, mobile Apps |
| **Key-Value** | Schlüssel → Wert, extrem schnell, oft im Arbeitsspeicher | Redis, Valkey, Amazon DynamoDB | Cache, Sitzungen, Zähler, Warteschlangen |
| **Wide-Column** | Zeilen, nach einem Partitionsschlüssel auf viele Server verteilt, mit flexibel erweiterbaren Spalten | Apache Cassandra, ScyllaDB | sehr hohe Schreiblast über viele Server; Abfragen werden vom Schlüssel her geplant |
| **Graph** | Knoten und Kanten | Neo4j | Beziehungsnetze, Betrugserkennung, Wissensgraphen |
| **Analytisch** (spaltenorientiert) | Spalten statt Zeilen gespeichert, für grosse Auswertungen | DuckDB, ClickHouse, BigQuery, Snowflake | Berichte, Summen über Millionen Zeilen |
| **Zeitreihen** | Messwert + Zeitstempel | TimescaleDB, InfluxDB | Sensoren, Monitoring |
| **Suche** | invertierter Index über Text | Elasticsearch, OpenSearch | Volltextsuche |
| **Vektor** | [[Embedding|Embeddings]] als Zahlenvektoren | pgvector, Qdrant, Weaviate | semantische Suche, RAG (Lektion [RAG optimieren](#/l/ai-memory/rag-optimieren)) |

Viele Systeme können mehr als eine Art: PostgreSQL speichert mit `JSONB` auch Dokumente, mit der Erweiterung **pgvector** auch Vektoren und durchsucht Text mit einem eingebauten Volltextindex.

## SQL und NoSQL

**SQL** (Structured Query Language) ist die Abfragesprache relationaler Datenbanken – seit Jahrzehnten standardisiert und fast überall gleich. **[[NoSQL]]** ist ein Sammelbegriff für alle anderen Arten und bedeutet heute meist «not only SQL», nicht «kein SQL». Die Grenze verschwimmt: Dokument-Datenbanken bieten SQL-ähnliche Abfragen, relationale Datenbanken speichern JSON.

:::falle «NoSQL ist moderner und schneller»
NoSQL ist nicht die Nachfolge von SQL, sondern ein anderes Werkzeug. Ein Dokument ohne festes Schema ist bequem beim Start – aber die Regeln, die die Datenbank nicht prüft, muss dann **dein Code** prüfen. Für typische Geschäftsdaten mit vielen Beziehungen ist eine relationale Datenbank meist einfacher, sicherer und genauso schnell.
:::

## Zwei Arten von Arbeit: OLTP und OLAP

- **OLTP** (Online Transaction Processing): viele kleine Lese- und Schreibvorgänge – «Bestellung speichern», «Profil laden». Das ist das Tagesgeschäft einer App. Klassisch: PostgreSQL, MySQL.
- **OLAP** (Online Analytical Processing): wenige, aber riesige Auswertungen – «Umsatz pro Kanton und Monat der letzten fünf Jahre». Klassisch: analytische Datenbanken wie DuckDB, BigQuery, Snowflake.

Wer beides auf derselben Datenbank macht, merkt es irgendwann: Eine grosse Auswertung bremst die App.

:::gem Popularität ist nicht Eignung
Die bekannte Rangliste **DB-Engines** misst Suchanfragen, Stellenanzeigen und Diskussionen, nicht installierte Systeme oder Qualität. Oracle, MySQL, Microsoft SQL Server und PostgreSQL stehen seit Jahren oben. Für ein neues Projekt zählt nicht der Rang, sondern ob die Datenbank zur Datenform, zur Last und zum Team passt (Lektion [Welche Datenbank?](#/l/datenbanken/welche-datenbank)).
:::

## Wo die Datenbank im Projekt sitzt

```mermaid
flowchart LR
  U["👤 Browser / App"] --> B["⚙️ Backend<br/>(Server, Function)"]
  B --> D[("🗄️ Datenbank")]
  A["🤖 Agent"] -- "Tool / MCP" --> B
```

Der Browser spricht in der Regel **nicht direkt** mit der Datenbank, sondern über ein Backend, das prüft, wer was darf. Ausnahmen wie Supabase oder Firebase lassen den Browser direkt zugreifen – dann übernimmt die Datenbank selbst die Rechteprüfung, etwa mit [[Row Level Security]] (Lektion [Supabase und Firebase](#/l/cloud-hosting/supabase-und-firebase)).

:::berater Im Kundengespräch
«Ihre Excel-Liste funktioniert, solange eine Person sie pflegt. Sobald mehrere Leute oder ein Programm gleichzeitig damit arbeiten, brauchen Sie eine Datenbank – sonst verlieren Sie Daten oder sehen veraltete Stände.» Häufiger Einwand: «Das ist doch ein Riesenprojekt.» – Nein. Eine verwaltete PostgreSQL-Datenbank ist in Minuten eingerichtet; der Aufwand liegt im sauberen Datenmodell, nicht in der Technik.
:::

:::spickzettel
- Datenbank = dauerhaft, **gleichzeitig**, **regelkonform**, **schnell suchbar**, **mit Rechten**, **mit Backup**
- Familien: **relational · Dokument · Key-Value · Wide-Column · Graph · analytisch · Zeitreihen · Suche · Vektor**
- **SQL** = Sprache relationaler Datenbanken; **NoSQL** = «not only SQL», kein Fortschritt per se
- **OLTP** (viele kleine Vorgänge) ≠ **OLAP** (grosse Auswertungen)
- PostgreSQL kann auch JSON (`JSONB`) und Vektoren (**pgvector**)
- DB-Engines misst **Popularität**, nicht Eignung
- Browser → **Backend** → Datenbank; direkter Zugriff nur mit Rechten in der Datenbank selbst
:::

:::selbstcheck 3
