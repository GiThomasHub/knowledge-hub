---
title: APIs und REST – wie Programme miteinander reden
level: L2
summary: Aufbau einer HTTP-Anfrage, Methoden und Statuscodes, Ressourcen in REST, Anmeldung, seitenweises Laden und die automatische API von Supabase – mit Beispielen in PowerShell.
competencies: [ki-cld-11]
volatility: mittel
last_verified: 2026-12-29
sources:
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods (Methoden, sicher und idempotent, geprüft 29.12.2026)
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status (Statuscodes)
  - https://supabase.com/docs/guides/api (automatische REST-API)
  - https://supabase.co/docs/library/get (höchstens 1000 Zeilen als Voreinstellung, range, geprüft 29.12.2026)
  - https://supabase.com/changelog/45329-breaking-change-tables-not-exposed-to-data-and-graphql-api-automatically (neue Tabellen brauchen GRANT, geprüft 29.12.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "HTTP und REST für Einsteiger: URL, Methode, Header, Body, GET POST PUT PATCH DELETE, sicher und idempotent, Statuscodes 200 201 204 400 401 403 404 409 429 500, JSON, Bearer-Token, Pagination, Supabase Data API PostgREST mit apikey, max 1000 Zeilen; PowerShell Invoke-RestMethod; Windows"
---

:::tldr
Eine **[[API]]** ist die vereinbarte Art, wie ein Programm ein anderes etwas fragt. Bei **[[REST]]** hat jede Sache eine **Adresse**, die **Methode** sagt, was geschehen soll, und der **Statuscode** sagt, wie es ausging.
:::

## Anfrage und Antwort

```
GET /rest/v1/termine?status=eq.offen HTTP/1.1
Host: abc.supabase.co
apikey: sb_publishable_…
Authorization: Bearer <Token der angemeldeten Person>
```

```
HTTP/1.1 200 OK
Content-Type: application/json

[{"id": 1, "datum": "2027-01-12", "status": "offen"}]
```

Vier Teile: **Adresse**, **Methode**, **Kopfzeilen** (wer fragt, in welchem Format) und bei Bedarf ein **Inhalt** (meist JSON).

## Die Methoden

| Methode | Wirkung | Sicher (ändert nichts) | Idempotent |
|---|---|---|---|
| `GET` | lesen | ja | ja |
| `POST` | neu anlegen oder Aktion auslösen | nein | **nein** |
| `PUT` | ganz ersetzen | nein | ja |
| `PATCH` | teilweise ändern | nein | nicht garantiert |
| `DELETE` | löschen | nein | ja |

**[[Idempotenz|Idempotent]]** heisst: zweimal ausgeführt wirkt wie einmal.

:::falle Doppelklick bestellt zweimal
Ein wiederholtes `POST` legt einen zweiten Eintrag an. Sperre die Taste während des Sendens **und** verhindere Doppelte auf dem Server, etwa mit einem eindeutigen Schlüssel pro Vorgang.
:::

## Statuscodes

| Code | Bedeutung | Was tun |
|---|---|---|
| `200` / `201` / `204` | gut / angelegt / gut ohne Inhalt | – |
| `400` | Anfrage falsch gebaut | Parameter prüfen |
| `401` | nicht angemeldet | Token fehlt oder abgelaufen |
| `403` | angemeldet, aber nicht erlaubt | Rechte prüfen |
| `404` | gibt es nicht | Adresse prüfen |
| `409` | Konflikt | z. B. Eintrag existiert schon |
| `429` | zu viele Anfragen | warten, dann erneut |
| `5xx` | Fehler beim Server | Logs ansehen, begrenzt wiederholen |

:::bildlich Schalter auf der Post
`401`: «Bitte Ausweis.» `403`: «Ihr Ausweis ist echt, aber dieses Paket gehört nicht Ihnen.» `404`: «So ein Paket haben wir nicht.» `429`: «Stellen Sie sich bitte hinten an.»
:::

:::gem Nur wiederholen, was wiederholbar ist
Nach einem Zeitüberschreiten weisst du nicht, ob die Anfrage ankam. `GET`, `PUT` und `DELETE` darfst du wiederholen, `POST` nur mit Schutz vor Doppelten. Warte zwischen den Versuchen **immer länger**, nicht sofort.
:::

## REST: Dinge haben Adressen

```
GET    /termine          alle (seitenweise)
GET    /termine/17       einer
POST   /termine          neuer
PATCH  /termine/17       ändern
DELETE /termine/17       löschen
```

Namen sind **Dinge** (Mehrzahl), nicht Befehle. `/getAlleTermine` ist kein REST-Stil.

## Seitenweise laden

Gute APIs liefern nie beliebig viele Einträge. Supabase gibt in der Voreinstellung **höchstens 1000 Zeilen** zurück – ohne Fehlermeldung, wenn es mehr wären.

```javascript
const { data } = await supabase
  .from('termine').select('*')
  .order('id').range(0, 49)
```

Immer mit `order`, sonst ist nicht festgelegt, was auf welche Seite kommt.

## Ausprobieren unter Windows

```powershell
$h = @{ apikey = $env:SUPABASE_PUBLISHABLE_KEY }
Invoke-RestMethod -Uri "https://abc.supabase.co/rest/v1/termine?limit=5" -Headers $h
```

Bei Supabase entsteht die REST-API **automatisch** aus den Tabellen. Neue Tabellen sind darüber erst erreichbar, wenn du sie ausdrücklich berechtigst (`grant`) – auch in bestehenden Projekten seit dem 30.10.2026. Danach entscheidet **[[Row Level Security]]**, welche Zeilen jemand sieht.

:::falle Der geheime Schlüssel im Browser
Der **Publishable Key** darf öffentlich sein, der **Secret Key** nie: Er umgeht alle Zeilenregeln.
:::

:::berater
Wenn zwei Systeme beim Kunden verbunden werden sollen, frag zuerst: Gibt es eine **dokumentierte** API, welche **Limits** hat sie, und wer meldet Änderungen? Ohne diese drei Antworten ist jede Aufwandschätzung geraten.
:::

:::spickzettel
- Adresse + Methode + Kopfzeilen + Inhalt
- GET lesen · POST neu · PATCH ändern · DELETE weg
- 401 wer bist du · 403 darfst nicht · 429 zu viel
- POST nicht blind wiederholen
- Immer seitenweise; Supabase: 1000 als Voreinstellung
:::

:::selbstcheck 3
:::
