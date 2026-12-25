---
title: Lokal online – Tunnel mit ngrok und Cloudflare und der eigene PC als Server
level: L2
summary: Wie du einen Dienst auf deinem Rechner mit einem Tunnel (ngrok, Cloudflare Quick Tunnel, benannter Cloudflare Tunnel) aus dem Internet erreichbar machst – für Webhooks, Demos und Tests – und welche Grenzen und Risiken das hat, auch wenn der eigene PC dauerhaft Server sein soll.
competencies: [ki-cld-02]
volatility: hoch
last_verified: 2026-12-01
sources:
  - https://ngrok.com/docs/pricing-limits/free-plan-limits (Gratisplan, geprüft 01.12.2026)
  - https://ngrok.com/blog-post/free-static-domains-ngrok-users (Dev-Domain, Limiten Gratisplan)
  - https://ngrok.com/docs/guides/other-guides/limits (Zwischenseite gegen Phishing)
  - https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/ (Quick Tunnels, geprüft 01.12.2026)
  - https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/do-more-with-tunnels/trycloudflare/
  - https://developers.cloudflare.com/tunnel/concepts/
  - https://ngrok.com/downloads/windows (Installation, geprüft 25.12.2026)
  - https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/downloads/ (Installation, geprüft 25.12.2026)
  - Lektion lokale-llms/ollama-betreiben
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler]
prompt_context: "Tunnel: localhost ist hinter Router/NAT nicht erreichbar; Tunnel baut ausgehende Verbindung zum Anbieter auf, der eine öffentliche URL weiterleitet; ngrok Gratisplan (eine feste Dev-Domain, Zwischenseite bei Browser-HTML, 1 GB/Monat, 20 000 Anfragen/Monat, bis 3 Endpunkte); Cloudflare Quick Tunnel (cloudflared tunnel --url, ohne Konto, zufällige trycloudflare.com-Adresse, 200 gleichzeitige Anfragen, kein SSE, keine Verfügbarkeitsgarantie) vs. benannter Tunnel mit eigener Domain und Zugriffsschutz; Einsatz für Webhook-Tests, Kundendemos, Zugriff unterwegs; Risiken: Rechner öffentlich, Debug-Modus, keine Anmeldung, lokales LLM ohne Schutz; eigener PC als Server: Vor- und Nachteile"
---

:::tldr
Dein Rechner ist aus dem Internet normalerweise **nicht erreichbar** – der Router lässt keine Anfragen von aussen hinein. Ein **Tunnel** löst das: Ein kleines Programm auf deinem Rechner baut eine **ausgehende** Verbindung zu einem Anbieter auf, und der leitet Anfragen an eine öffentliche Adresse durch diese Verbindung zu dir weiter. **ngrok** und **Cloudflare Tunnel** sind die bekanntesten. Ideal für **Webhook-Tests und Demos** – aber in dem Moment ist ein Programm auf deinem Rechner **öffentlich**. Für Dauerbetrieb gehören Anmeldung, eigene Domain und am besten ein richtiges Hosting dazu.
:::

## Warum localhost nicht reicht

`http://localhost:8000` ist nur auf deinem Rechner gültig. Ein Zahlungsanbieter, GitHub oder ein Kunde am anderen Ende der Welt kann diese Adresse nicht aufrufen. Früher öffnete man dafür einen Port im Router (Port-Forwarding) – das legt den Rechner direkt ins Internet, braucht eine feste IP-Adresse und ist für die meisten Fälle zu riskant.

```mermaid
sequenceDiagram
  participant W as Webhook-Absender (z. B. GitHub)
  participant T as Tunnel-Anbieter
  participant C as Tunnel-Programm auf deinem PC
  participant A as Deine App (localhost:8000)
  C->>T: baut ausgehende Verbindung auf
  W->>T: POST https://dein-name.ngrok-free.app/webhook
  T->>C: leitet Anfrage durch den Tunnel
  C->>A: localhost:8000/webhook
  A-->>W: Antwort auf demselben Weg zurück
```

:::bildlich Die Hotline mit Weiterleitung
Dein Rechner hat keine öffentliche Telefonnummer. Der Tunnel-Anbieter gibt dir eine **Hotline-Nummer** und schaltet jeden Anruf über eine Leitung weiter, die **du** von innen aufgebaut hast. Solange das Programm läuft, klingelt es bei dir. Beendest du es, ist die Nummer tot.
:::

## Installation unter Windows

In PowerShell mit dem Paketmanager `winget`:

```powershell
winget install ngrok -s msstore
winget install --id Cloudflare.cloudflared
```

Danach das Terminal neu öffnen. ngrok braucht zusätzlich ein Konto und einmalig `ngrok config add-authtoken <TOKEN>`.

## ngrok

```bash
ngrok http 8000
```

Stand 01.12.2026 laut ngrok-Dokumentation umfasst der **Gratisplan** unter anderem:

- eine **feste Dev-Domain** (z. B. `dein-name.ngrok-free.app`), die bei einem Neustart gleich bleibt,
- eine **Zwischenseite** vor allem Browser-Verkehr mit HTML, als Schutz gegen Phishing,
- Kontingente von **1 GB** ausgehendem Datenverkehr und **20 000 HTTP-Anfragen pro Monat** sowie bis zu **3** gleichzeitig aktive Endpunkte.

Praktisch ist die **Weboberfläche des Agenten**, in der du jede eingehende Anfrage siehst und erneut abspielen kannst – ideal zum Debuggen von Webhooks.

## Cloudflare Tunnel

**Quick Tunnel** – ohne Konto, für Tests:

```bash
cloudflared tunnel --url http://localhost:8000
```

Cloudflare vergibt eine **zufällige** Adresse unter `trycloudflare.com`, die bei jedem Start wechselt. Laut Dokumentation sind Quick Tunnels **nur für Tests** gedacht: höchstens **200 gleichzeitige Anfragen**, **keine Server-Sent Events** und **keine Verfügbarkeitsgarantie**.

**Benannter Tunnel** – für länger: mit Cloudflare-Konto und **eigener Domain** (z. B. `demo.meinefirma.ch`), bleibt über Neustarts gleich und lässt sich mit einer **Anmeldung** davor schützen. Das Programm `cloudflared` läuft dann als Dienst.

## Wann welcher Weg?

| Situation | Empfehlung |
|---|---|
| Webhook eines Dienstes lokal testen | ngrok (Anfrage-Inspektor) oder Quick Tunnel |
| Kurze Demo für einen Kunden | Quick Tunnel oder ngrok; bei ngrok Gratis erscheint die Zwischenseite |
| Eigener Dienst dauerhaft unter eigener Domain | benannter Cloudflare Tunnel mit Zugriffsschutz – oder richtiges Hosting |
| Produktivbetrieb für viele Nutzer | kein Tunnel zum Laptop, sondern Cloud (Lektion [Image und Deployment](#/l/cloud-hosting/image-und-deployment)) |

:::falle Der Laptop ist jetzt öffentlich
Ein Tunnel macht **genau das Programm** auf diesem Port weltweit erreichbar – ohne Anmeldung, solange du keine einbaust. Typische Unfälle: ein Entwicklungsserver im **Debug-Modus**, der Fehlermeldungen mit Pfaden und Variablen zeigt; ein **lokales Sprachmodell** (z. B. Ollama) ohne Schutz, das Fremde gratis nutzen; ein **Agent mit Werkzeugen**, den jede Person mit der URL steuern kann. Regeln: nur das Nötige freigeben, Anmeldung oder geheimen Pfad bzw. Signaturprüfung einbauen, Tunnel nach der Demo **beenden**.
:::

## Der eigene PC als Server

| Vorteile | Nachteile |
|---|---|
| keine monatlichen Hostingkosten | Strom, Lärm, Hardware nutzt sich ab |
| volle Kontrolle, eigene GPU (z. B. für lokale Modelle) | Verfügbarkeit hängt an deinem Rechner, Internet und Stromnetz |
| Daten bleiben physisch bei dir | Updates, Backups, Überwachung und Sicherheit sind deine Aufgabe |
| gut zum Lernen | Upload-Bandbreite privater Anschlüsse ist begrenzt |

:::gem Der Tunnel als Lernschritt
Ein Tunnel ist der schnellste Weg, Webhooks, OAuth-Rückleitungen oder eine Chat-Integration lokal zu testen. Sobald es funktioniert, ist der nächste Schritt meist eine kleine **Serverless-Funktion** oder ein **Container** in der Cloud – nicht ein Tunnel, der für immer läuft.
:::

:::berater Im Kundengespräch
«Wir lassen das einfach auf dem Rechner im Büro laufen und machen es per Tunnel erreichbar» – für eine Demo in Ordnung, als Dauerlösung selten. Die Rückfrage: Was passiert, wenn der Rechner neu startet, das Update kommt oder der Mitarbeiter in den Ferien ist? Wer schützt den Zugang? Meist kostet eine kleine Cloud-Lösung wenige Franken im Monat und erspart genau diese Fragen.
:::

:::spickzettel
- localhost ist **nicht** von aussen erreichbar; Port-Forwarding ist riskant
- Tunnel = **ausgehende** Verbindung + öffentliche Adresse beim Anbieter
- **ngrok** Gratis (Stand 01.12.2026): feste Dev-Domain, Zwischenseite, 1 GB und 20 000 Anfragen/Monat, Anfrage-Inspektor
- **Cloudflare Quick Tunnel**: ohne Konto, zufällige `trycloudflare.com`-Adresse, 200 gleichzeitige Anfragen, kein SSE, nur Tests
- **Benannter Cloudflare Tunnel**: eigene Domain, Dienst, Anmeldung davor
- Tunnel = Programm **öffentlich** → Anmeldung, kein Debug-Modus, danach **beenden**
- Eigener PC als Server: gratis und flexibel, aber Verfügbarkeit, Sicherheit, Backup selbst
:::

:::selbstcheck 3
