---
title: Warum eine App langsam wird – und was Skalieren heisst
level: L1
summary: Wo auf dem Weg vom Klick zur Antwort Zeit verloren geht, was Latenz und Durchsatz unterscheidet und warum vor dem Aufrüsten das Messen kommt.
competencies: [ki-skl-01]
volatility: tief
last_verified: 2026-12-29
sources:
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching (Weg einer Anfrage und Zwischenspeicher, geprüft 29.12.2026)
  - https://sre.google/sre-book/monitoring-distributed-systems/ (Latenz, Verkehr, Sättigung)
  - https://supabase.com/pricing.md (Rechenstufen als Beispiel für vertikales Skalieren, geprüft 29.12.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Grundlagen Leistung einer Web-App: Weg einer Anfrage, Browser, Netz, Server, Datenbank, Latenz, Durchsatz, Perzentil p95, vertikale und horizontale Skalierung, Entwickler-Werkzeuge F12 unter Windows"
---

:::tldr
Eine App ist so schnell wie ihr **langsamster Abschnitt**. Miss zuerst, **wo** die Zeit bleibt. **Latenz** ist die Wartezeit einer Anfrage, **Durchsatz** die Menge pro Zeit. **Vertikal** skalieren heisst grössere Maschine, **horizontal** heisst mehr Maschinen.
:::

## Der Weg eines Klicks

```mermaid
flowchart LR
  B["💻 Browser<br/>laden, zeichnen"] --> N["🌐 Netz<br/>Distanz, Grösse"]
  N --> S["⚙️ Server<br/>rechnen, warten"]
  S --> D["🗄️ Datenbank<br/>suchen, lesen"]
  D --> S --> N --> B
```

| Abschnitt | Typische Ursache | Erste Abhilfe |
|---|---|---|
| Browser | riesige Bilder, viel JavaScript | Bilder verkleinern, weniger laden |
| Netz | viele kleine Anfragen, grosse Antworten | bündeln, komprimieren, näher ausliefern |
| Server | Warten auf langsame Dienste | parallel oder später erledigen |
| Datenbank | fehlender Index, zu viele Abfragen | [Index](#/l/datenbanken/index-transaktion-migration), Abfragen zusammenfassen |

:::bildlich Restaurantküche
**Latenz** ist, wie lange *dein* Teller braucht. **Durchsatz** ist, wie viele Teller pro Stunde die Küche schafft. Ein zweiter Koch erhöht den Durchsatz, aber dein Schmorbraten gart deswegen nicht schneller.
:::

## Messen vor Ändern

Unter Windows genügt für den Anfang der Browser: **F12 → Netzwerk**, Seite neu laden. Du siehst jede Anfrage, ihre Grösse und Dauer.

:::gem Der Durchschnitt lügt
Zehn Anfragen: neun dauern 0,1 Sekunden, eine 9 Sekunden. Der Durchschnitt sagt «knapp 1 Sekunde» – und beschreibt niemanden. Frage nach dem **95. Perzentil (p95)**: So lange oder kürzer dauern 95 von 100 Anfragen.
:::

:::falle Auf dem eigenen Rechner ist alles schnell
Lokal gibt es kein Netz, kaum Daten und nur eine Person. Teste mit **realistischen Datenmengen** und, in den Entwickler-Werkzeugen, mit gedrosselter Verbindung.
:::

## Skalieren: zwei Richtungen

| | Vertikal (grösser) | Horizontal (mehr) |
|---|---|---|
| Wie | mehr CPU und RAM | mehrere Instanzen nebeneinander |
| Aufwand | ein Klick | App muss dafür gebaut sein |
| Grenze | die grösste Maschine | Verteilung der Daten wird schwierig |
| Beispiel | Datenbank von 1 GB auf 4 GB RAM | zwei Server hinter einem Verteiler |

Horizontal geht gut, wenn eine Instanz **nichts für sich behält** (zustandslos): Sitzungen, Dateien und Zwischenstände liegen in Datenbank oder Speicher, nicht im Arbeitsspeicher eines Servers. Serverless-Plattformen machen das für Funktionen automatisch; die **Datenbank** dahinter wächst aber nicht von selbst mit.

:::berater
«Die App ist langsam» ist keine Diagnose. Frag nach: **Welche** Aktion, **bei wem**, **seit wann**, mit **wie vielen** Daten? Oft ist es eine einzige Seite – und dann ist die Lösung ein halber Tag statt ein grösseres Abo.
:::

:::spickzettel
- Browser → Netz → Server → Datenbank: **einzeln messen**
- Latenz = Wartezeit · Durchsatz = Menge pro Zeit
- **p95** statt Durchschnitt
- Vertikal = grösser · horizontal = mehr (braucht Zustandslosigkeit)
- Erst messen, dann ändern, dann nachmessen
:::

:::selbstcheck 3
:::
