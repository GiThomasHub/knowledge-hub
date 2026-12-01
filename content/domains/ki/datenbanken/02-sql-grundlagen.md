---
title: Tabellen, Schlüssel und SQL – die Grundlagen
level: L2
summary: Wie relationale Daten in Tabellen mit Primär- und Fremdschlüsseln modelliert werden und wie du mit SELECT, WHERE, JOIN, GROUP BY, INSERT, UPDATE und DELETE sicher abfragst und änderst.
competencies: [ki-db-02]
volatility: tief
last_verified: 2026-12-01
sources:
  - https://www.postgresql.org/docs/current/tutorial-sql.html
  - https://www.postgresql.org/docs/current/ddl-constraints.html
  - https://www.postgresql.org/docs/current/datatype-numeric.html (numeric für exakte Beträge)
  - https://www.postgresql.org/docs/current/functions-comparison.html (IS NULL)
  - https://supabase.com/docs/guides/database/overview (SQL Editor im Browser)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler]
prompt_context: "SQL-Grundlagen mit PostgreSQL: Tabelle, Zeile, Spalte, Datentypen (numeric statt float für CHF-Beträge, timestamptz), Primärschlüssel, Fremdschlüssel, 1:n und n:m mit Zwischentabelle, Normalisierung; CREATE TABLE, INSERT, SELECT mit WHERE, ORDER BY, LIMIT, JOIN, GROUP BY mit SUM und COUNT, UPDATE und DELETE nur mit WHERE, NULL und IS NULL; ausprobieren mit SQLite, DuckDB oder Supabase SQL Editor"
---

:::tldr
In einer relationalen Datenbank stehen Daten in **Tabellen**. Jede Zeile hat einen eindeutigen **Primärschlüssel**; Beziehungen entstehen über **Fremdschlüssel**, die auf den Primärschlüssel einer anderen Tabelle zeigen. Mit **SQL** fragst du ab (`SELECT … FROM … WHERE`), verknüpfst Tabellen (`JOIN`), fasst zusammen (`GROUP BY`) und änderst Daten (`INSERT`, `UPDATE`, `DELETE`). Zwei Regeln verhindern die meisten Unfälle: **Beträge als `numeric`**, nie als Gleitkommazahl, und **`UPDATE`/`DELETE` nie ohne `WHERE`**.
:::

## Das Datenmodell: Tabellen und Schlüssel

Beispiel für eine kleine Rechnungs-App eines Schweizer KMU:

```mermaid
erDiagram
  KUNDE ||--o{ RECHNUNG : "erhält"
  RECHNUNG ||--|{ POSITION : "enthält"
  KUNDE {
    bigint id PK
    text name
    text ort
  }
  RECHNUNG {
    bigint id PK
    bigint kunde_id FK
    date datum
    text status
  }
  POSITION {
    bigint id PK
    bigint rechnung_id FK
    text text
    numeric betrag_chf
  }
```

- Ein **[[Primärschlüssel]]** (`id`) identifiziert jede Zeile eindeutig.
- Ein **[[Fremdschlüssel]]** (`kunde_id`) zeigt auf den Primärschlüssel einer anderen Tabelle. Die Datenbank verhindert dann eine Rechnung für einen Kunden, den es nicht gibt.
- **1:n** (ein Kunde, viele Rechnungen) entsteht mit einem Fremdschlüssel auf der «vielen» Seite.
- **n:m** (z. B. Artikel und Kategorien) braucht eine **Zwischentabelle** mit zwei Fremdschlüsseln.

:::bildlich Ordner mit Querverweisen
Jede Tabelle ist ein Ordner mit gleich aufgebauten Formularen. Statt die Kundenadresse auf jede Rechnung abzuschreiben, steht auf der Rechnung nur die **Kundennummer** – ein Querverweis auf das Kundenformular. Ändert der Kunde seine Adresse, ändert man sie an **einer** Stelle. Das ist der Kern der **Normalisierung**: jede Tatsache genau einmal speichern.
:::

## Tabellen anlegen

```sql
create table kunde (
  id    bigint generated always as identity primary key,
  name  text not null,
  ort   text
);

create table rechnung (
  id        bigint generated always as identity primary key,
  kunde_id  bigint not null references kunde (id),
  datum     date   not null default current_date,
  status    text   not null default 'offen'
);

create table position (
  id           bigint generated always as identity primary key,
  rechnung_id  bigint not null references rechnung (id) on delete cascade,
  text         text not null,
  betrag_chf   numeric(12,2) not null check (betrag_chf >= 0)
);
```

:::gem Geld nie als Gleitkommazahl
`float` und `double` speichern Zahlen binär und runden dabei – 0.1 + 0.2 ergibt nicht exakt 0.3. Für Franken und Rappen gehört `numeric(12,2)` in die Tabelle: exakt, mit zwei Nachkommastellen. Für Zeitpunkte ist in PostgreSQL `timestamptz` (mit Zeitzone) die sichere Wahl.
:::

## Abfragen mit SELECT

```sql
-- Alle offenen Rechnungen, neueste zuerst, höchstens 20
select id, datum, status
from rechnung
where status = 'offen'
order by datum desc
limit 20;
```

### Tabellen verbinden: JOIN

```sql
-- Rechnungen mit Kundennamen
select r.id, r.datum, k.name, k.ort
from rechnung r
join kunde k on k.id = r.kunde_id
where k.ort = 'Bern';
```

Ein `join` (genauer `inner join`) liefert nur Zeilen, die auf beiden Seiten passen. Ein `left join` liefert **alle** Zeilen der linken Tabelle, auch wenn rechts nichts passt – etwa alle Kunden, auch solche ohne Rechnung.

### Zusammenfassen: GROUP BY

```sql
-- Umsatz pro Kunde
select k.name, count(distinct r.id) as rechnungen, sum(p.betrag_chf) as total_chf
from kunde k
join rechnung r on r.kunde_id = k.id
join position p on p.rechnung_id = r.id
group by k.name
order by total_chf desc;
```

Jede Spalte im `select` muss entweder in `group by` stehen oder in einer Aggregatfunktion (`sum`, `count`, `avg`, `min`, `max`).

## Daten ändern

```sql
insert into kunde (name, ort) values ('Muster AG', 'Luzern');

update rechnung set status = 'bezahlt' where id = 42;

delete from position where rechnung_id = 42 and betrag_chf = 0;
```

:::falle UPDATE oder DELETE ohne WHERE
`update rechnung set status = 'bezahlt';` setzt **alle** Rechnungen auf bezahlt – ohne Rückfrage. Vorgehen, das sich bewährt: zuerst dieselbe Bedingung mit `select` prüfen («Wie viele Zeilen trifft es?»), dann ändern – und Änderungen in einer **Transaktion** ausführen, die man notfalls zurücknehmen kann (Lektion [Index, Transaktion, Migration](#/l/datenbanken/index-transaktion-migration)).
:::

## NULL – der fehlende Wert

`NULL` heisst «unbekannt», nicht «leer» und nicht «null». Deshalb ist `ort = NULL` nie wahr. Richtig ist `where ort is null`. Auch Summen und Vergleiche verhalten sich anders, sobald `NULL` im Spiel ist – darum Spalten, die immer einen Wert brauchen, mit `not null` anlegen.

## Wo du SQL ausprobierst

- **SQLite** oder **DuckDB**: eine Datei, kein Server, sofort startklar.
- **Supabase SQL Editor** oder die Konsole eines anderen Anbieters: echtes PostgreSQL im Browser.
- **psql** im Terminal gegen eine lokale oder entfernte PostgreSQL-Datenbank.

:::berater Im Kundengespräch
SQL ist eine der langlebigsten Fähigkeiten in der IT – auch im KI-Zeitalter. Ein Sprachmodell kann SQL schreiben, aber wer die Abfrage nicht lesen kann, merkt nicht, wenn ein `JOIN` Zeilen doppelt zählt oder ein `WHERE` fehlt. «Wir lassen die KI das SQL schreiben» ist gut – «und niemand prüft es» ist es nicht (Lektion [Datenbanken für KI](#/l/datenbanken/datenbanken-fuer-ki)).
:::

:::spickzettel
- **Primärschlüssel** = eindeutige ID der Zeile; **Fremdschlüssel** = Verweis auf andere Tabelle
- 1:n → Fremdschlüssel auf der «vielen» Seite; n:m → **Zwischentabelle**
- Normalisierung: **jede Tatsache einmal**
- `select … from … where … order by … limit`
- `join` = nur Treffer auf beiden Seiten; `left join` = alle links
- `group by` + `sum/count/avg`
- **Geld = `numeric(12,2)`**, Zeit = `timestamptz`
- **`update`/`delete` nie ohne `where`** – vorher mit `select` prüfen
- `NULL` prüfen mit **`is null`**
:::

:::selbstcheck 3
