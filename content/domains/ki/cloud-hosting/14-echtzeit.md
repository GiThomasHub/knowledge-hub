---
title: Echtzeit – Nachfragen, Server-Sent Events, WebSockets und Supabase Realtime
level: L3
summary: Wann eine App wirklich sofort aktualisieren muss, welche Technik passt, wie private Kanäle bei Supabase funktionieren, wo die Grenzen und Kosten liegen und was bei Verbindungsabbrüchen passiert.
competencies: [ki-cld-14]
volatility: hoch
last_verified: 2026-12-29
sources:
  - https://web.dev/eventsource-basics/ (Server-Sent Events gegenüber WebSockets)
  - https://supabase.com/docs/guides/realtime/subscribing-to-database-changes (Broadcast empfohlen, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/realtime/broadcast (Broadcast und private Kanäle)
  - https://supabase.com/pricing.md (Verbindungen und Nachrichten, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/platform/manage-your-usage/realtime-messages (Zählweise, geprüft 29.12.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Echtzeit im Web: Polling, Server-Sent Events, WebSockets; Supabase Realtime Broadcast, Presence, Postgres Changes, private Kanäle mit RLS auf realtime.messages, Trigger mit realtime.broadcast_changes, Grenzen 200 Verbindungen und 2 Millionen Nachrichten im Gratisplan, Wiederverbinden"
---

:::tldr
Frag zuerst, **wie alt** eine Anzeige sein darf. Reichen Sekunden bis Minuten, genügt **Nachfragen**. Soll der Server von sich aus senden, passen **Server-Sent Events**; reden beide Seiten laufend, **WebSockets**. Bei Supabase ist **Broadcast** in privaten Kanälen der empfohlene Weg.
:::

## Drei Techniken

| | Nachfragen (Polling) | Server-Sent Events | [[WebSocket]] |
|---|---|---|---|
| Richtung | Browser fragt | Server → Browser | beide |
| Verbindung | jedes Mal neu | bleibt offen | bleibt offen |
| Stärke | einfach, überall | automatisches Wiederverbinden | geringe Verzögerung |
| Für | Status alle 30 s | Fortschritt, laufende Texte | Chat, gemeinsames Bearbeiten |

:::bildlich Briefkasten, Radio, Telefon
**Polling** ist der Gang zum Briefkasten: nachschauen, auch wenn nichts da ist. **SSE** ist das Radio: Der Sender redet, du hörst. **WebSocket** ist das Telefon: Beide reden, die Leitung bleibt offen.
:::

:::gem Die langweilige Lösung zuerst
Ein Dashboard, das sich alle 60 Sekunden neu lädt, braucht keine dauerhafte Verbindung, keine Kanalrechte und keine Behandlung von Abbrüchen. Echtzeit kostet Komplexität – bezahle sie nur, wenn jemand den Unterschied merkt.
:::

## Supabase Realtime

| Funktion | Wofür |
|---|---|
| **Broadcast** | Nachrichten an alle in einem Kanal, auch aus der Datenbank |
| **Presence** | wer ist gerade da |
| **Postgres Changes** | Änderungen einer Tabelle abonnieren; einfach, aber mit Grenzen beim Wachsen |

Supabase empfiehlt für die meisten Fälle **Broadcast**. Ein Trigger in der Datenbank schickt Änderungen mit `realtime.broadcast_changes()` in einen **privaten** Kanal; Regeln (RLS) auf `realtime.messages` bestimmen, wer mithören darf.

```javascript
await supabase.realtime.setAuth()

const kanal = supabase
  .channel(`raum:${raumId}`, { config: { private: true } })
  .on('broadcast', { event: 'INSERT' }, (nachricht) => anzeigen(nachricht))
  .subscribe()

// beim Verlassen der Seite
supabase.removeChannel(kanal)
```

:::falle Öffentlicher Kanal mit privatem Inhalt
Ohne `private: true` kann jeder, der den Kanalnamen kennt oder errät, mit dem öffentlichen Schlüssel mithören. Kanalnamen sind **keine** Geheimnisse.
:::

## Grenzen und Kosten (Stand 29.12.2026)

| | Free | Pro |
|---|---|---|
| Gleichzeitige Verbindungen | 200 | 500, dann USD 10 je 1’000 |
| Nachrichten pro Monat | 2 Mio. | 5 Mio., dann USD 2.50 je Mio. |
| Grösste Nachricht | 256 KB | 3 MB |

:::gem Nachrichten werden je Empfänger gezählt
Ein Broadcast zählt **einmal fürs Senden und einmal je empfangendem Gerät**: vier Zuhörende ergeben fünf Nachrichten. Rechnung: 100 Personen im selben Raum und 1’000 Meldungen am Tag sind 101’000 Nachrichten täglich, rund 3 Mio. im Monat – über dem Gratisplan.
:::

## Wenn die Verbindung abbricht

Handys wechseln das Netz, Laptops schlafen ein. Nachrichten aus der Lücke können fehlen.

```mermaid
flowchart LR
  A[verbunden] -->|Abbruch| B[getrennt]
  B -->|neu verbunden| C[Stand neu laden]
  C --> A
```

Darum gilt: Die **Datenbank** ist die Wahrheit, Echtzeit nur der Hinweis. Nach jedem Wiederverbinden lädt die App den aktuellen Stand, und doppelt eintreffende Nachrichten erkennt sie an ihrer ID.

:::falle Kanäle nie geschlossen
Jeder Seitenwechsel abonniert neu, nichts wird abgemeldet: Verbindungen und Nachrichten vervielfachen sich. Beim Verlassen immer `removeChannel`.
:::

:::berater
«Live» steht in vielen Pflichtenheften. Frag nach: «Was passiert, wenn die Anzeige 30 Sekunden alt ist?» Antwortet der Kunde «nichts», hast du ihm Komplexität und Kosten erspart.
:::

:::spickzettel
- Wie alt darf es sein? → Polling, SSE oder WebSocket
- Supabase: **Broadcast**, Kanal **privat**
- Free: 200 Verbindungen, 2 Mio. Nachrichten
- Nach Wiederverbinden **neu laden**
- Kanäle abmelden
:::

:::selbstcheck 3
:::
