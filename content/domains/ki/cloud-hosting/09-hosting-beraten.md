---
title: Hosting beraten – Architektur nach Kosten, Datenstandort, Betrieb und Ausstieg
level: L4
summary: Wie du für einen Kunden die Hosting-Architektur empfiehlst – mit sechs Entscheidungsfragen, einem Vergleich der gängigen Optionen samt Vor- und Nachteilen, einer Kostenschätzung in CHF und einem bewussten Umgang mit Datenstandort und Anbieterbindung.
competencies: [ki-cld-07]
volatility: hoch
last_verified: 2026-12-01
sources:
  - https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
  - https://developers.cloudflare.com/workers/best-practices/workers-best-practices/
  - https://vercel.com/docs/plans/hobby
  - https://www.heroku.com/blog/an-update-on-heroku/
  - https://www.cyon.ch/hosting/webhosting (Preis, geprüft 25.12.2026)
  - https://www.hostpoint.ch/webhosting/webhosting.html (Preis, geprüft 25.12.2026)
  - https://www.hetzner.com/cloud/cost-optimized/ (Preis und Verfügbarkeit, geprüft 25.12.2026)
  - https://supabase.com/pricing (Pro-Plan, Stand 01.12.2026)
  - https://supabase.com/pricing.md (Compute je weiteres Projekt, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/platform/regions
  - https://cloud.google.com/run/pricing
  - https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/
  - https://ngrok.com/docs/pricing-limits/free-plan-limits
  - Lektion modelle-kosten/wie-kosten-entstehen (Wechselkurs Mitte November 2026)
  - Lektion ai-security/datenfrage-schweiz
  - Lektion automation/betriebsform
prompts: [mehr, beispiele, kundengespraech, elevator-pitch, pruef-mich]
prompt_context: "Hosting-Beratung: sechs Fragen (Was tut die App, Nutzer und Last, Daten und Standort, Betrieb und Verantwortung, Kostenmodell fix vs. variabel, Ausstieg/Lock-in); Optionen mit Vor- und Nachteilen: GitHub Pages, klassisches Webhosting und Baukasten, Cloudflare Workers/Pages, Vercel/Netlify, PaaS wie Render/Railway, Supabase/Firebase, Cloud Run/Lambda, Schweizer VPS, eigener PC mit Tunnel; Datenstandort: Regionen Zürich bei AWS, Google, Supabase, aber US-Anbieter; Lock-in: Container und PostgreSQL portabel, proprietäre Dienste nicht; Kostenschätzung in CHF mit Annahmen; Gratisstufen und Nutzungsbedingungen prüfen; drei Praxisfälle"
---

:::tldr
Eine Hosting-Empfehlung beginnt nicht beim Anbieter, sondern bei **sechs Fragen**: Was tut die App? Wer nutzt sie, wie stark? Welche Daten, wo müssen sie liegen? Wer betreibt sie? Fixe oder variable Kosten? Wie kommt man wieder heraus? Daraus ergibt sich fast immer eine von wenigen **Standardarchitekturen**. Für Schweizer Kunden zählen zusätzlich die **Region** (Zürich ist bei AWS, Google Cloud und Supabase verfügbar) und die Frage, ob ein **US-Anbieter** mit Schweizer Region die Anforderungen erfüllt. Die beste Architektur ist die **einfachste, die alle Anforderungen erfüllt** – und deren Ausstieg bewusst entschieden ist.
:::

## Die sechs Entscheidungsfragen

| Frage | Spricht für … |
|---|---|
| **Was tut die App?** | nur anzeigen → statisch · Login und Daten → Backend-as-a-Service · eigene Logik, KI-Schlüssel, Agenten → Funktion oder Container |
| **Wer und wie viele?** | Demo für einige Personen → Tunnel oder Gratisstufe · Team → kleiner bezahlter Plan · viele Kunden → skalierende Plattform mit Monitoring |
| **Welche Daten, wo?** | öffentliche Inhalte → egal · Personendaten → Region CH/EU, Vertrag · Berufsgeheimnis → Einzelprüfung, ggf. Schweizer Anbieter oder lokal |
| **Wer betreibt?** | niemand mit Ops-Know-how → verwaltete Dienste · Plattformteam vorhanden → eigene Cloud oder Server möglich |
| **Kostenmodell?** | schwankende Last → nutzungsbasiert mit Scale-to-Zero · konstant hohe Last → fester Server oft günstiger |
| **Ausstieg?** | Portabilität wichtig → Container + PostgreSQL · Geschwindigkeit wichtiger → proprietäre Dienste bewusst in Kauf nehmen |

## Die Optionen mit Vor- und Nachteilen

| Option | Gut für | Vorteile | Nachteile |
|---|---|---|---|
| **GitHub Pages** | Dokus, Lern-Apps, Portfolios | gratis, Deployment per Git, HTTPS | nur statisch, 1 GB, nicht für kommerzielle SaaS oder sensible Vorgänge |
| **Webhosting / Baukasten** (z. B. cyon, Hostpoint, Infomaniak) | KMU- und Vereinsseiten, WordPress | Domain, E-Mail und Support aus einer Hand, Schweizer Anbieter verfügbar | feste Monatskosten (ab rund CHF 9 bis 16, Stand 25.12.2026), Sprachen und Freiheiten je Tarif begrenzt |
| **Cloudflare Workers / Pages** | statische Seiten plus kleine Funktionen weltweit | schnell, grosszügige Gratisstufen, eigene Domain einfach | eigenes Laufzeitmodell der Workers, Bindung an Cloudflare-Dienste; für neue Projekte empfiehlt Cloudflare Workers statt Pages |
| **Vercel / Netlify** | Web-Frontends (z. B. Next.js) mit Funktionen | sehr bequemes Deployment, Vorschau pro Pull Request | Kosten steigen mit Nutzung; Vercel Hobby nur nicht-kommerziell |
| **PaaS** (Render, Railway) | Web-Apps mit Backend ohne eigenes Betriebswissen | Git-Push genügt, HTTPS inklusive | Gratisstufen schlafen oder laufen ab; Heroku seit Februar 2026 nur noch im Wartungsbetrieb |
| **Supabase / Firebase** | Apps mit Login und Daten ohne eigenes Backend | schnell produktiv, Auth und Datenbank fertig | Sicherheit hängt an RLS/Rules; Firebase proprietär; Gratisprojekte pausieren (Supabase) |
| **Cloud Run / Lambda** | Backends, APIs, Webhooks, Agenten | skaliert auf null, Region Zürich, nur Nutzung zahlen | Cloud-Know-how, IAM, Kaltstarts, Kostenbremsen nötig |
| **Schweizer VPS** (z. B. Infomaniak, Exoscale) | Dauerläufer, volle Kontrolle, Schweizer Rechtsraum | fixe Kosten, Daten in der Schweiz beim Schweizer Anbieter | Updates, Sicherheit, Backup selbst; skaliert nicht automatisch |
| **VPS in der EU** (z. B. Hetzner) | günstige Dauerläufer ohne Vorgabe «Schweiz» | viel Leistung pro Franken | Standort nicht Schweiz; kleinster Cost-Optimized-Tarif ab EUR 5.99 ohne MwSt. und am 25.12.2026 als nicht verfügbar angezeigt |
| **Eigener PC + Tunnel** | Demos, Webhook-Tests, Lernen | gratis, lokale GPU nutzbar | Verfügbarkeit, Sicherheit und Bandbreite; Tunnel-Gratisstufen begrenzt |

:::bildlich Fahrzeug nach Einsatz
Niemand kauft für den Wocheneinkauf einen Lastwagen und für den Umzug ein Velo. Statisch ist das **Velo**, Backend-as-a-Service der **Carsharing-Wagen**, Cloud Run das **Taxi auf Abruf**, ein VPS der **eigene Lieferwagen**, ein volles Hyperscaler-Setup die **Flotte mit Disponent**. Gute Beratung wählt das Fahrzeug nach dem Einsatz – und plant ein, dass man später umsteigen kann.
:::

## Datenstandort und Anbieter

- **Region Zürich** gibt es bei AWS (`eu-central-2`), Google Cloud (`europe-west6`) und Supabase. Damit liegen die Daten physisch in der Schweiz.
- Bei **US-Anbietern** bleiben Vertrag, Auftragsbearbeitung, Unterauftragnehmer und mögliche Behördenzugriffe ein eigenes Thema – die Region allein beantwortet sie nicht (Lektion [Datenfrage Schweiz](#/l/ai-security/datenfrage-schweiz)).
- **Schweizer Anbieter** bieten den Schweizer Rechtsraum, aber meist weniger verwaltete Dienste. Oft ist eine Mischung sinnvoll: sensible Daten beim Schweizer Anbieter oder in der Region Zürich, öffentliche Inhalte über ein globales Netzwerk.

## Kostenschätzung in CHF

Beispiel: interne KI-App für 30 Mitarbeitende (Login, Datenbank, KI-Aufrufe über eine Funktion). Annahmen Stand 01.12.2026, Wechselkurs rund 0.84 CHF pro USD (Lektion [Wie Kosten entstehen](#/l/modelle-kosten/wie-kosten-entstehen)):

| Posten | Annahme | CHF pro Monat |
|---|---|---|
| Frontend | statisch, z. B. Cloudflare Workers Static Assets; Zugriff nur über das Login der App | 0 |
| Supabase Pro | USD 25 Basisplan, Region Zürich | ca. 21 |
| Cloud Run für die KI-Funktion | innerhalb des Gratiskontingents | 0 |
| KI-API | nach Lektion [Kostenschätzung in CHF](#/l/modelle-kosten/kostenschaetzung-chf) | separat schätzen |
| **Infrastruktur total** | | **ca. 21** |

**Mehrere Projekte** (Stand 29.12.2026): Die USD 25 decken mit dem Compute-Guthaben **ein** Projekt der kleinsten Stufe «Micro». Jedes weitere Projekt in derselben Pro-Organisation kostet seine Rechenleistung dazu, bei Micro USD 10 pro Monat: zwei Projekte also USD 35, drei USD 45, ohne Mehrverbrauch und Steuern. Bei Kunden mit Test- und Produktionsumgebung gehört das in die Schätzung.

Die Infrastruktur ist selten der grosse Posten. Teurer sind **KI-Aufrufe**, **Betriebszeit** (wer pflegt, wer reagiert) und **Fehler** ohne Kostenbremse.

:::falle Gratisstufe als Geschäftsgrundlage
Gratisstufen haben Bedingungen: GitHub Pages ist nicht für kommerzielle SaaS gedacht, Supabase-Gratisprojekte pausieren nach einer Woche ohne Aktivität, Vercel Hobby verbietet kommerzielle Nutzung, ngrok zeigt im Gratisplan eine Zwischenseite, Cloudflare Quick Tunnels haben keine Verfügbarkeitsgarantie. Für einen Prototyp ideal – für ein Kundenprodukt gehört ein bezahlter Plan mit klaren Bedingungen in die Offerte.
:::

:::gem Portabel bauen, wo es nichts kostet
Zwei Entscheidungen halten den Ausstieg offen, ohne Mehraufwand: Backend als **Container** (läuft auf Cloud Run, AWS, einem VPS oder lokal) und Daten in **PostgreSQL** (zieht mit `pg_dump` um). Proprietäre Dienste dürfen dazukommen – aber als bewusste, dokumentierte Entscheidung.
:::

## Praxisfälle

| Fall | Empfehlung | Begründung |
|---|---|---|
| Schreinerei will Firmenauftritt mit Kontaktformular und E-Mail-Adressen | **Schweizer Webhosting oder Baukasten** | Domain, E-Mail und Support aus einer Hand, kein eigener Betrieb |
| Verein will Lernplattform für Mitglieder | **GitHub Pages + Supabase** (wie dieser Knowledge Hub) | gratis bis klein, Login per E-Mail-Link, RLS schützt Fortschritt |
| Treuhandbüro: KI-Assistent für Mandantendokumente | **Cloud Run oder Schweizer Anbieter in der Schweiz**, Datenbank Region Zürich, Berufsgeheimnis einzeln prüfen | Compliance dominiert, Protokollierung im eigenen Projekt |
| Startup: Webhook-Integration mit Zahlungsanbieter testen | **Tunnel** für die Entwicklung, danach **Cloud Run** mit Signaturprüfung und Warteschlange | schneller Test, sauberer Betrieb |

:::berater Im Kundengespräch
Typischer Einwand: «Wir wollen das Beste vom Besten – also AWS mit Kubernetes.» Gegenfrage: «Wer im Team betreibt Kubernetes nachts um drei?» Eine Architektur ist nur so gut wie der Betrieb, den man sich leisten kann. Ebenso wichtig der umgekehrte Fall: Ein Kunde, der sensible Personendaten auf einer Gratisstufe ohne Vertrag speichern will, braucht ein klares Nein mit Alternative.
:::

:::spickzettel
- Sechs Fragen: **Funktion · Nutzer/Last · Daten/Standort · Betrieb · Kostenmodell · Ausstieg**
- **Einfachste Architektur**, die alle Anforderungen erfüllt
- Region Zürich: **AWS, Google Cloud, Supabase**; US-Anbieter → Vertrag und Zugriff separat prüfen
- Infrastruktur oft **günstig**; teuer sind **KI-Aufrufe, Betrieb, Fehler ohne Bremse**
- KMU-Auftritt ohne Entwickler → **Webhosting oder Baukasten**
- **Gratisstufen** haben Bedingungen → nicht als Geschäftsgrundlage
- Portabel: **Container + PostgreSQL**; proprietär nur bewusst
:::

:::selbstcheck 2
