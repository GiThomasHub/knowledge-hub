---
title: Index, Transaktion, Migration und Backup
level: L2
summary: Die vier Werkzeuge, die eine Datenbank schnell, korrekt, nachvollziehbar und wiederherstellbar machen – und die typischen Fehler, wenn eines davon fehlt.
competencies: [ki-db-03]
volatility: tief
last_verified: 2026-12-01
sources:
  - https://www.postgresql.org/docs/current/indexes-intro.html
  - https://www.postgresql.org/docs/current/using-explain.html
  - https://www.postgresql.org/docs/current/tutorial-transactions.html
  - https://www.postgresql.org/docs/current/app-psql.html (Variable AUTOCOMMIT)
  - https://www.postgresql.org/docs/current/ddl-constraints.html
  - https://www.postgresql.org/docs/current/backup.html
  - https://supabase.com/docs/guides/deployment/database-migrations
  - https://supabase.com/docs/guides/local-development/cli/migrating-to-v3 (db push braucht --remote, geprüft 28.12.2026)
  - Repo knowledge-hub, supabase/migrations/20261126000000_progress.sql (Praxisbeispiel)
  - https://supabase.com/docs/guides/platform/backups (Backups je Plan, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/local-development/cli/migrating-to-v3 (--remote seit CLI Version 3, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/platform/migrating-within-supabase/backup-restore (Sichern und Zurückspielen, geprüft 29.12.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler]
prompt_context: "Index (B-Tree, Register im Buch, schneller lesen, langsamer schreiben, EXPLAIN), Transaktion mit BEGIN/COMMIT/ROLLBACK und ACID (Atomicity, Consistency, Isolation, Durability), Constraints (not null, unique, check, foreign key), Migrationen als versionierte SQL-Dateien im Repo (Supabase CLI, Alembic, Prisma, Flyway), nie von Hand in Produktion ändern; Backup, Point-in-Time-Recovery, pg_dump, 3-2-1-Regel, Wiederherstellung regelmässig testen"
---

:::tldr
Vier Werkzeuge machen aus einer Datenbank ein verlässliches System. Ein **[[Datenbank-Index|Index]]** macht Suchen schnell. Eine **[[Transaktion]]** sorgt dafür, dass zusammengehörende Änderungen ganz oder gar nicht passieren. **[[Migration|Migrationen]]** halten jede Änderung am Tabellenaufbau als versionierte Datei im Repo fest. Und ein **Backup** ist erst dann eines, wenn die **Wiederherstellung getestet** ist.
:::

## Index: schneller finden

Ohne Index muss die Datenbank für `where email = 'anna@example.ch'` jede Zeile lesen. Mit Index springt sie direkt zur richtigen Stelle.

:::bildlich Das Register im Buch
Ein Index ist das **Stichwortverzeichnis** hinten im Buch: Statt 500 Seiten zu blättern, schaust du nach und springst auf Seite 217. Der Preis: Bei jeder neuen Seite muss auch das Register nachgeführt werden. Darum macht jeder Index das **Schreiben** etwas langsamer.
:::

```sql
create index on rechnung (kunde_id);
create unique index on kunde (lower(email));   -- eindeutig, unabhängig von Gross-/Kleinschreibung
```

- Primärschlüssel und `unique`-Spalten haben automatisch einen Index.
- Fremdschlüssel bekommen in PostgreSQL **nicht** automatisch einen – Spalten, über die du oft verknüpfst oder filterst, brauchen einen eigenen.
- Mit `explain analyze select …` zeigt PostgreSQL, ob ein Index benutzt wird («Index Scan») oder die ganze Tabelle gelesen wird («Seq Scan»).

## Transaktion: ganz oder gar nicht

```sql
begin;
  update konto set saldo = saldo - 500 where id = 1;
  update konto set saldo = saldo + 500 where id = 2;
commit;     -- oder: rollback; bei einem Fehler
```

Stürzt etwas zwischen den beiden Updates ab, wird **nichts** übernommen. Die Eigenschaften dahinter heissen **ACID**:

| Buchstabe | Bedeutung | Im Beispiel |
|---|---|---|
| **A**tomicity | alles oder nichts | nie nur eine Buchung |
| **C**onsistency | Regeln gelten vorher und nachher | Saldo darf nicht negativ werden, wenn ein `check` das verbietet |
| **I**solation | parallele Transaktionen stören sich nicht | zwei gleichzeitige Überweisungen rechnen richtig |
| **D**urability | bestätigt heisst gespeichert | nach `commit` übersteht die Buchung auch einen Stromausfall |

:::falle Ohne BEGIN ist jeder Befehl sofort gültig
Ohne ausdrückliches `begin` führt PostgreSQL jeden Befehl als eigene Transaktion aus und schreibt ihn sofort fest (**Autocommit**, in `psql` standardmässig an). Ein einzelnes `update` ohne `where` ist also nicht mehr zurückzunehmen. Wer vor einer Datenkorrektur `begin;` schreibt, kann das Ergebnis prüfen und mit `rollback;` verwerfen.
:::
## Constraints: Regeln in der Datenbank

`not null`, `unique`, `check (betrag_chf >= 0)` und Fremdschlüssel prüfen **jede** Änderung, egal ob sie aus der App, aus einem Skript oder von einem KI-Agenten kommt. Regeln nur im App-Code sind umgehbar; Regeln in der Datenbank nicht.

:::gem Die Datenbank als letzte Verteidigungslinie
Wenn ein Agent oder ein schlecht geprüftes Skript in die Datenbank schreibt, ist ein `check`-Constraint oft die einzige Stelle, die Unsinn zuverlässig stoppt. Je mehr Programme schreiben, desto wertvoller sind harte Regeln im Schema.
:::

## Migrationen: Schemaänderungen als Code

Eine **Migration** ist eine versionierte SQL-Datei, die das Schema von Zustand A nach B bringt – zum Beispiel `20261126000000_progress.sql` im Ordner `supabase/migrations/` dieses Repos. Migrationen liegen in Git, werden im Pull Request reviewt und in **derselben Reihenfolge** auf Entwicklung, Test und Produktion angewendet.

| Werkzeug | Umfeld |
|---|---|
| Supabase CLI (`supabase migration new`, `supabase db push --remote`) | Supabase-Projekte; seit CLI v3 (02.11.2026) geht `db push` ohne `--remote` an die lokale Datenbank |
| Alembic | Python mit SQLAlchemy |
| Prisma Migrate, Drizzle Kit | TypeScript |
| Flyway, Liquibase | Java und sprachunabhängig |

:::falle «Schnell im Dashboard geändert»
Eine Spalte, die jemand von Hand in der Produktionsdatenbank angelegt hat, fehlt in der Testumgebung, im Repo und beim nächsten Neuaufbau. Ab dem Moment weiss niemand mehr, wie die Datenbank wirklich aussieht. Regel: **Produktion wird nur per Migration geändert** – auch von KI-Agenten.
:::

## Backup und Wiederherstellung

- **Logisches Backup:** `pg_dump` schreibt Schema und Daten als Datei – einfach, gut für kleinere Datenbanken.
- **Point-in-Time-Recovery (PITR):** Der Anbieter speichert laufend das Änderungsprotokoll; du kannst auf eine bestimmte Minute zurückspringen – etwa auf die Zeit vor einem fehlerhaften `delete`.
- **3-2-1-Regel:** drei Kopien, zwei verschiedene Speicher, eine davon ausser Haus.
- Was im Preis enthalten ist, hängt vom Anbieter und Plan ab – vor dem Go-live nachsehen.

### Beispiel Supabase (Windows)

**Stand 29.12.2026:** Im Gratisplan gibt es **keine** automatischen Backups; Pro bewahrt tägliche Backups 7 Tage auf. Supabase empfiehlt Gratisprojekten, regelmässig selbst zu exportieren. In PowerShell, im Projektordner nach `supabase link`, mit laufendem Docker Desktop:

```powershell
npx supabase db dump -f rollen.sql --role-only --remote
npx supabase db dump -f schema.sql --remote
npx supabase db dump -f daten.sql --data-only --use-copy --remote
```

Ohne `--remote` sichert die CLI seit Version 3 die **lokale** Test-Datenbank. `daten.sql` enthält Personendaten: nicht ins Git-Repo, verschlüsselt ablegen. Dateien im Storage sind nicht Teil dieses Datenbank-Exports.

Die Probe läuft gegen eine **lokale** Datenbank, nie gegen das echte Projekt. Dafür brauchst du `psql` (kommt mit PostgreSQL für Windows, z. B. unter `C:\Program Files\PostgreSQL\17\bin`) und einen leeren zweiten Ordner:

```powershell
npx supabase init
npx supabase db start
psql --single-transaction --variable ON_ERROR_STOP=1 `
  --file ..\sicherung\rollen.sql --file ..\sicherung\schema.sql `
  --command "SET session_replication_role = replica" `
  --file ..\sicherung\daten.sql `
  --dbname "postgresql://postgres:postgres@127.0.0.1:54322/postgres"
```

:::falle Das ungetestete Backup
Viele merken erst im Ernstfall, dass das Backup unvollständig ist, zu alt oder sich nicht einspielen lässt. Ein Backup gilt erst, wenn die **Wiederherstellung geprobt** wurde: regelmässig in eine leere Testdatenbank zurückspielen und prüfen, ob die App damit läuft. Zwei Kennzahlen gehören dazu: Wie viel Datenverlust ist tragbar (**RPO**), und wie lange darf die Wiederherstellung dauern (**RTO**)?
:::

:::berater Im Kundengespräch
Die Frage «Haben Sie ein Backup?» beantwortet fast jeder mit Ja. Die bessere Frage: «Wann haben Sie zum letzten Mal **wiederhergestellt**, und wie lange hat es gedauert?» Die Antwort zeigt sofort, ob es ein Notfallplan ist oder ein Gefühl.
:::

:::spickzettel
- **Index** = Register: schneller lesen, etwas langsamer schreiben; Fremdschlüssel selbst indexieren; prüfen mit `explain analyze`
- **Transaktion** `begin … commit/rollback`; **ACID** = ganz oder gar nicht, Regeln, Isolation, dauerhaft
- **Constraints** gelten für alle Schreiber – auch Agenten
- **Migration** = versionierte SQL-Datei im Repo; Produktion **nur per Migration** ändern
- Backup: `pg_dump`, **PITR**, **3-2-1**; zählt erst mit **getesteter Wiederherstellung** (RPO, RTO)
:::

:::selbstcheck 3
