---
title: Caching und CDN – schneller ausliefern, ohne Falsches zu zeigen
level: L2
summary: Welche Zwischenspeicher zwischen Server und Mensch liegen, wie Cache-Control sie steuert, was ein CDN leistet und wie persönliche Daten nicht beim falschen Menschen landen.
competencies: [ki-skl-02]
volatility: mittel
last_verified: 2026-12-29
sources:
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching (private und gemeinsame Zwischenspeicher, Versionen in der Adresse, geprüft 29.12.2026)
  - https://developer.mozilla.org/docs/Web/HTTP/Reference/Headers/Cache-Control (Anweisungen, geprüft 29.12.2026)
  - https://developers.cloudflare.com/cache/concepts/default-cache-behavior/ (was Cloudflare standardmässig zwischenspeichert, geprüft 29.12.2026)
  - https://supabase.com/pricing.md (Smart CDN für Storage ab Pro, geprüft 29.12.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "HTTP-Caching und CDN: Browser-Cache und gemeinsame Caches, Cache-Control max-age s-maxage no-cache no-store private public immutable stale-while-revalidate, ETag, Dateinamen mit Hash, Cloudflare speichert HTML und JSON standardmässig nicht, Supabase Storage CDN, persönliche Antworten nie gemeinsam zwischenspeichern; Windows"
---

:::tldr
Ein **[[Cache]]** hält eine Antwort bereit, damit sie nicht neu erzeugt oder geholt werden muss. Ein **[[CDN]]** ist ein weltweit verteilter Cache nahe bei den Menschen. Die Regel: **Unveränderliches lange speichern, Persönliches nie gemeinsam.**
:::

## Wo überall zwischengespeichert wird

```mermaid
flowchart LR
  B["💻 Browser-Cache<br/>nur diese Person"] --> C["🌍 CDN<br/>für alle"]
  C --> S["⚙️ Server-Cache"]
  S --> D["🗄️ Datenbank"]
```

Der **private** Cache liegt im Browser einer Person. Ein **gemeinsamer** Cache (CDN, Proxy) liefert dieselbe Antwort an viele.

:::bildlich Vorratsschrank und Quartierladen
Dein Vorratsschrank ist der Browser-Cache: nur für dich. Der Laden um die Ecke ist das CDN: Er holt die Ware nicht bei jedem Einkauf in der Fabrik. Aber er stellt nie **deine** persönliche Post ins Regal.
:::

## Cache-Control: die Anweisung an alle Speicher

Der Server schickt mit der Antwort eine Kopfzeile:

| Anweisung | Bedeutet |
|---|---|
| `max-age=600` | 600 Sekunden frisch |
| `s-maxage=3600` | gilt nur für gemeinsame Caches, hat dort Vorrang |
| `no-cache` | speichern erlaubt, aber **vor jeder Nutzung nachfragen** |
| `no-store` | **gar nicht** speichern |
| `private` | nur im Browser, nicht in gemeinsamen Caches |
| `public` | auch gemeinsame Caches dürfen |
| `immutable` | ändert sich nie, nicht nachprüfen |
| `stale-while-revalidate=60` | alte Fassung kurz ausliefern und im Hintergrund erneuern |

:::falle `no-cache` heisst nicht «nicht speichern»
Die Antwort darf sehr wohl gespeichert werden; sie muss nur vor der Nutzung geprüft werden. Für heikle Inhalte braucht es `no-store`.
:::

## Zwei Muster, die fast alles abdecken

**Dateien mit Versionsstempel** im Namen (`app.4f9c2a.js`): Inhalt ändert sich nie unter diesem Namen.

```
Cache-Control: public, max-age=31536000, immutable
```

**Die HTML-Seite**, die auf diese Dateien zeigt, soll rasch neu sein:

```
Cache-Control: no-cache
```

So sehen alle sofort die neue Version, und die grossen Dateien kommen trotzdem aus dem Speicher.

:::gem Nicht ungültig machen, sondern umbenennen
Eine einmal ausgelieferte Datei aus allen Browsern zurückzuholen, ist nicht möglich. Ein **neuer Name** umgeht das Problem vollständig. Build-Werkzeuge erledigen das meist automatisch.
:::

## Persönliches schützen

Eine Antwort wie «Deine Bestellungen» darf **nie** in einen gemeinsamen Cache:

```
Cache-Control: private, no-store
```

:::falle «Alles cachen» im CDN
Cloudflare speichert **HTML und JSON standardmässig nicht** – es richtet sich nach der Dateiendung. Wer mit einer Regel «alles cachen» erzwingt, kann die Seite eines angemeldeten Menschen an den nächsten ausliefern. Regeln immer auf klar öffentliche Pfade begrenzen und mit **zwei Konten** testen.
:::

## Prüfen unter Windows

```powershell
curl.exe -I https://example.ch/app.js
```

Achte auf `Cache-Control`, `ETag` und bei CDNs auf Kopfzeilen wie `cf-cache-status` (`HIT` oder `MISS`). Im Browser zeigt **F12 → Netzwerk**, ob eine Datei aus dem Speicher kam.

:::praxis Bilder
Meist bringt am meisten: Bilder in passender Grösse und modernem Format, über ein CDN. Bei Supabase ist das erweiterte CDN für Storage in den Bezahlplänen enthalten, im Gratisplan nur das einfache.
:::

:::berater
Caching ist billig und wirksam – und die häufigste Ursache für «bei mir sieht es noch alt aus». Leg pro Art von Inhalt **schriftlich** fest, wie lange er alt sein darf: Logo eine Woche, Öffnungszeiten fünf Minuten, Kontostand nie.
:::

:::spickzettel
- Privat (Browser) ↔ gemeinsam (CDN)
- Versionierte Dateien: `max-age=31536000, immutable`
- HTML: `no-cache` · Persönliches: `private, no-store`
- `no-cache` = nachfragen · `no-store` = nicht speichern
- CDN-Regeln eng fassen, mit zwei Konten testen
:::

:::selbstcheck 3
:::
