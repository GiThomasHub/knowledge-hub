---
title: Zugriff auf Datenbanken – per Weboberfläche, Client-Tool und Code
level: L2
summary: Die drei Wege, mit einer Datenbank zu arbeiten – Webkonsole des Anbieters, Desktop- oder Terminal-Client und Code mit Treiber, ORM oder automatischer API – und wie du Verbindungsdaten, Pooling und Abfragen sicher handhabst.
competencies: [ki-db-04]
volatility: mittel
last_verified: 2026-12-01
sources:
  - https://supabase.com/docs/guides/database/overview (Table Editor, SQL Editor)
  - https://supabase.com/docs/guides/database/connecting-to-postgres (Verbindungsarten, Pooler)
  - https://supabase.com/docs/guides/api (automatische REST-API)
  - https://www.mongodb.com/docs/atlas/tutorial/deploy-free-tier-cluster/ (Atlas-Oberfläche)
  - https://www.psycopg.org/psycopg3/docs/basic/params.html (Parameter statt String-Verkettung)
  - https://www.postgresql.org/docs/current/libpq-connect.html (Verbindungsstring, sslmode)
  - Lektion secure-coding/eingaben-und-injection
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler]
prompt_context: "Zugriff auf Datenbanken: Webkonsolen (Supabase Table und SQL Editor, MongoDB Atlas, Firebase Console, Neon Console), Clients (psql, DBeaver, pgAdmin, TablePlus, DataGrip, sqlite3, duckdb), Code (Treiber psycopg, node-postgres; ORM SQLAlchemy, Prisma, Drizzle; automatische REST-API von Supabase via PostgREST und supabase-js); Verbindungsstring als Secret in .env, sslmode=require, Connection Pooling (PgBouncer, Supavisor) für Serverless, parametrisierte Abfragen gegen SQL-Injection, N+1-Problem bei ORMs, Datenbank nie offen ins Internet mit Standardpasswort"
---

:::tldr
Du arbeitest auf drei Wegen mit einer Datenbank: **im Browser** über die Konsole des Anbieters (schnell schauen, kleine Änderungen), mit einem **Client-Tool** wie DBeaver oder `psql` (Abfragen, Analysen, Export) und **im Code** über einen Treiber, ein ORM oder eine automatisch erzeugte API (für die App). Drei Regeln gelten überall: Der **Verbindungsstring ist ein Secret**, Abfragen werden **parametrisiert**, und Serverless-Code braucht **Connection Pooling**.
:::

## Weg 1: Weboberfläche

| Anbieter | Oberfläche | Gut für |
|---|---|---|
| Supabase | Table Editor (wie eine Tabellenkalkulation), SQL Editor | Daten ansehen, Migrationen ausprobieren, Policies prüfen |
| MongoDB Atlas | Data Explorer | Dokumente ansehen und bearbeiten |
| Firebase | Firestore-Ansicht in der Firebase Console | Dokumente und Security Rules |
| Neon, AWS, Google Cloud | SQL-Konsole im Dashboard | schnelle Abfragen |

:::falle Die Konsole als Produktionswerkzeug
Die Weboberfläche lädt dazu ein, «schnell» eine Spalte oder einen Datensatz in Produktion zu ändern. Für Schemaänderungen gilt: nur per Migration (Lektion [Index, Transaktion, Migration](#/l/datenbanken/index-transaktion-migration)). Für Datenkorrekturen: zuerst mit `select` prüfen, in einer Transaktion ändern und festhalten, wer was warum geändert hat.
:::

## Weg 2: Client-Tools

- **`psql`** (PostgreSQL), **`sqlite3`**, **`duckdb`**: im Terminal, ideal für Skripte und für Coding-Agenten.
- **DBeaver** (kostenlos, viele Datenbanken), **pgAdmin**, **TablePlus**, **DataGrip**: grafisch, mit Schema-Ansicht und Export.

:::gem Datenbanken ohne Server
**SQLite** und **DuckDB** sind eine einzige Datei – kein Server, kein Passwort, kein Netzwerk. SQLite eignet sich für lokale Apps und Prototypen. DuckDB fragt sogar CSV- und Parquet-Dateien direkt mit SQL ab: `select kanton, sum(umsatz) from 'verkaeufe.csv' group by kanton;` – oft der schnellste Weg von einer Excel-Exportdatei zur Auswertung.
:::

## Weg 3: Code

| Ebene | Was | Beispiele |
|---|---|---|
| **Treiber** | schickt SQL direkt an die Datenbank | `psycopg` (Python), `pg` / node-postgres (JavaScript) |
| **ORM** | bildet Tabellen als Klassen ab, erzeugt SQL | SQLAlchemy (Python), Prisma, Drizzle (TypeScript) |
| **Automatische API** | die Plattform erzeugt aus den Tabellen eine REST-API | Supabase (über PostgREST, Client `supabase-js`) |

### Der Verbindungsstring

```
postgresql://app_user:GEHEIM@db.example.ch:5432/shop?sslmode=require
             └ Benutzer ┘└Passwort┘ └── Host ──┘└Port┘└ DB ┘ └ TLS erzwingen ┘
```

Er enthält das Passwort und gehört deshalb in eine **`.env`-Datei** (in `.gitignore`) oder einen Secret Manager – nie in den Code, nie in den Browser, nie in einen Prompt (Lektion [Config und Secrets](#/l/dev-environment/config-und-secrets)).

### Parametrisiert abfragen

```python
import os, psycopg

with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    rows = conn.execute(
        "select id, name from kunde where ort = %s",   # Platzhalter
        (ort,),                                         # Wert separat
    ).fetchall()
```

Der Wert wird **getrennt** vom SQL übergeben. So kann eine Eingabe wie `Bern' or 1=1 --` keinen SQL-Befehl einschleusen ([[SQL-Injection]], Lektion [Eingaben und Injection](#/l/secure-coding/eingaben-und-injection)).

### Connection Pooling

Jede Verbindung zu PostgreSQL kostet Speicher, und die Zahl gleichzeitiger Verbindungen ist begrenzt. Serverless-Funktionen starten bei Last Hunderte Instanzen – jede mit eigener Verbindung. Ein **[[Connection Pooling|Pooler]]** (z. B. PgBouncer, bei Supabase Supavisor) sitzt dazwischen und teilt wenige echte Verbindungen auf viele Anfragen auf. Für Serverless und Edge Functions den Pooler-Verbindungsstring des Anbieters verwenden.

:::falle Das N+1-Problem
Ein ORM macht Code elegant, versteckt aber das SQL. Klassiker: 100 Rechnungen laden, dann in einer Schleife für **jede** den Kunden nachladen – 101 Abfragen statt einer mit `join`. Lösung: im ORM gezielt mitladen (Eager Loading) und bei langsamen Seiten das erzeugte SQL anschauen.
:::

:::falle Datenbank offen im Internet
Eine Datenbank mit Standardpasswort und offenem Port wird von automatischen Scannern innert Stunden gefunden. Mindestens: starkes Passwort, TLS (`sslmode=require`), Zugriff nur von bekannten Adressen oder über das Backend, eigener Benutzer pro Anwendung mit minimalen Rechten.
:::

:::berater Im Kundengespräch
Fachabteilungen wollen «nur kurz in die Datenbank schauen». Gute Antwort: ein **eigener Lesebenutzer** und eine Weboberfläche oder ein Client mit genau den nötigen Tabellen bzw. Views – statt des Admin-Zugangs der Entwickler. Das ist schnell eingerichtet und verhindert, dass ein Fehlklick die Produktion verändert.
:::

:::spickzettel
- **Web** (Supabase Table/SQL Editor, Atlas, Firebase Console) · **Client** (psql, DBeaver, pgAdmin) · **Code** (Treiber, ORM, automatische API)
- **SQLite/DuckDB** = Datei, kein Server; DuckDB liest CSV/Parquet direkt
- **Verbindungsstring = Secret** → `.env`/Secret Manager; `sslmode=require`
- Abfragen **parametrisieren** (`%s`, `$1`) – nie Strings zusammensetzen
- Serverless → **Pooler**-Verbindung (PgBouncer, Supavisor)
- ORM: **N+1** vermeiden
- Eigener Benutzer pro Anwendung, **Lesebenutzer** für Auswertungen
:::

:::selbstcheck 3
