---
title: REST, GraphQL oder RPC – die passende Schnittstelle wählen und absichern
level: L3
summary: Was GraphQL anders macht, wann ein Funktionsaufruf besser passt, welche Fallen bei Caching, Fehlern und Missbrauch warten und wie es bei Supabase steht.
competencies: [ki-cld-12]
volatility: hoch
last_verified: 2026-12-29
sources:
  - https://graphql.github.io/graphql-over-http/draft (GraphQL über HTTP, Statuscodes)
  - https://graphql.org/learn/security/ (Kosten und Grenzen von Abfragen)
  - https://cheatsheetseries.owasp.org/cheatsheets/GraphQL_Cheat_Sheet.html (Tiefe, Kosten, Rechte)
  - https://www.graphql-js.org/docs/n1-dataloader/ (N+1 und DataLoader)
  - https://owasp.org/projects/api-security-project (Objektrechte, Ressourcenverbrauch)
  - https://supabase.com/changelog/42180-breaking-change-pg-graphql-no-longer-enabled-automatically-within-approx-3-weeks (pg_graphql nicht mehr automatisch, geprüft 29.12.2026)
  - https://supabase.com/changelog/46320-breaking-change-in-pg-graphql-1-6-0-graphql-introspection-disabled-by-default (Introspection aus, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/database/functions (Datenbankfunktionen und rpc)
  - https://www.postgresql.org/docs/current/explicit-locking.html (Zeilensperren mit FOR UPDATE)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Vergleich REST, GraphQL, RPC: Over- und Underfetching, ein Endpunkt, Fehler mit Status 200, HTTP-Caching, N+1, Tiefen- und Kostenlimit, Introspection, Autorisierung je Feld, Supabase rpc und pg_graphql (bei neuen Projekten aus), OpenAPI, Versionierung"
---

:::tldr
**REST** hat viele Adressen mit fester Antwort. **[[GraphQL]]** hat eine Adresse, und der Aufrufer bestellt genau die Felder, die er will. **[[RPC]]** ruft eine benannte Funktion auf. Für die meisten kleinen Apps: **REST für Daten, RPC für Vorgänge**, GraphQL erst bei echtem Bedarf.
:::

## Dasselbe dreimal

Gefragt ist: Kursname und die Namen der Angemeldeten.

**REST** (zwei Aufrufe oder eine eingebettete Abfrage):

```
GET /kurse/7
GET /kurse/7/anmeldungen
```

**GraphQL** (ein Aufruf, Form selbst bestimmt):

```graphql
query {
  kurs(id: 7) {
    name
    anmeldungen { person { vorname } }
  }
}
```

**RPC** (eine Funktion für genau diesen Zweck):

```javascript
const { data } = await supabase.rpc('kurs_teilnehmende', { kurs_id: 7 })
```

:::bildlich Menü, Buffet, Bestellung an den Koch
**REST** ist die Menükarte: feste Gerichte. **GraphQL** ist das Buffet: Du stellst den Teller selbst zusammen – jemand muss aufpassen, dass niemand alles abräumt. **RPC** ist «einmal das Übliche»: ein Auftrag mit Namen.
:::

## Vergleich

| | REST | GraphQL | RPC |
|---|---|---|---|
| Stärke | einfach, überall verstanden | flexible Abfragen für viele Oberflächen | Vorgänge mit Regeln |
| Zu viel oder zu wenig geladen | kommt vor | selten | massgeschneidert |
| HTTP-Caching | einfach | aufwendiger, meist `POST` | je nach Methode |
| Fehler erkennen | Statuscode | oft `200` mit Feld `errors` | Statuscode oder Fehlerobjekt |
| Absichern | pro Adresse | pro **Feld** und Abfragekosten | pro Funktion |

:::falle «Status 200, also alles gut»
Bei GraphQL kann eine Antwort `200` tragen und im Feld `errors` das Scheitern melden. Eine Überwachung, die nur Statuscodes zählt, sieht davon nichts.
:::

## Wann RPC

Alles, was **mehrere Schritte zusammen** erledigen muss – Platz prüfen, anmelden, Zähler erhöhen – gehört in **eine** Funktion mit Transaktion. Drei REST-Aufrufe aus dem Browser können nach dem zweiten abbrechen oder sich mit anderen Personen überholen.

Eine Transaktion allein verhindert noch keine Überbuchung: Die Funktion sperrt zuerst die Kurszeile (`select … for update`), damit zwei gleichzeitige Anmeldungen nacheinander prüfen.

:::gem Funktion als Schranke
Statt Schreibrechte auf Tabellen zu geben, erlaubst du nur den Aufruf der Funktion, die alle Regeln prüft. Aber Vorsicht: Eine Funktion mit `security definer` läuft mit den Rechten ihrer Besitzerin und umgeht Zeilenregeln – dann muss sie **selbst** prüfen, wer aufruft.
:::

## GraphQL absichern

1. **Tiefe und Kosten begrenzen**, sonst legt eine verschachtelte Abfrage den Dienst lahm.
2. **Seitengrössen** erzwingen.
3. **Rechte je Objekt und Feld** prüfen, nicht nur am Eingang.
4. **Introspection** (Schema abfragen) in Produktion nur, wenn gewollt.
5. **N+1** vermeiden, etwa mit gebündeltem Laden (DataLoader).

Fehlende Prüfung, ob jemand **genau dieses Objekt** sehen darf, führt die OWASP-Liste der API-Risiken an – bei jeder Schnittstellenart.

## Stand bei Supabase (29.12.2026)

- Die REST-API entsteht automatisch; `rpc()` ruft Datenbankfunktionen auf.
- GraphQL liefert die Erweiterung `pg_graphql`. Sie ist in neuen Projekten **nicht mehr automatisch eingeschaltet**, und ab Version 1.6.0 ist die Introspection standardmässig aus.
- Zeilenregeln gelten auch über GraphQL.

:::falle Alte Anleitungen
Tutorials, die `/graphql/v1` einfach aufrufen, scheitern in neuen Projekten, bis die Erweiterung aktiviert ist. Aktiviere sie nur, wenn du GraphQL wirklich nutzt – jede offene Tür will bewacht sein.
:::

## Vertrag und Änderungen

Beschreibe eine REST-API maschinenlesbar (**OpenAPI**). Neue Felder ergänzen ist verträglich, Felder umbenennen oder entfernen nicht – dafür braucht es eine neue Version oder das Muster [ausbauen, umziehen, abbauen](#/l/betrieb/umgebungen-und-deploys).

:::berater
Die Frage ist nicht «Was ist modern?», sondern «**Wer ruft auf?**». Eine eigene Oberfläche: REST plus RPC. Viele unterschiedliche Oberflächen mit wechselndem Datenbedarf: GraphQL prüfen. Fremde Firmen: REST mit OpenAPI, weil sie es am leichtesten anbinden.
:::

:::spickzettel
- REST = Adressen · GraphQL = eine Adresse, freie Felder · RPC = benannte Funktion
- Mehrere Schritte → **eine** Funktion mit Transaktion
- GraphQL: Tiefe, Kosten, Feldrechte, N+1
- `200` kann Fehler enthalten
- Supabase: GraphQL in neuen Projekten **aus**
:::

:::selbstcheck 3
:::
