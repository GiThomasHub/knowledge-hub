---
title: Die Hosting-Landkarte – wo ein Projekt online laufen kann
level: L1
summary: Sechs Grundformen, ein Projekt online zu bringen – vom statischen Hosting bis zum klassischen Webhosting – mit Beispielen, Grenzen, der Einordnung von PaaS und Baukasten und der Frage, wie viel eine statische Seite wirklich kann.
competencies: [ki-cld-01]
volatility: mittel
last_verified: 2026-12-25
sources:
  - https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits (Limiten und Nutzungsbedingungen, geprüft 25.12.2026)
  - https://developers.cloudflare.com/workers/best-practices/workers-best-practices/ (Workers Static Assets für neue Projekte)
  - https://supabase.com/docs/guides/functions/auth (Edge Functions)
  - https://supabase.com/docs/guides/functions/schedule-functions
  - https://vercel.com/docs/plans/hobby (nur nicht-kommerziell und persönlich)
  - https://docs.netlify.com/manage/accounts-and-billing/billing/billing-for-credit-based-plans/credit-based-pricing-plans/
  - https://www.netlify.com/solutions/web-applications/ (Gratisplan auch kommerziell)
  - https://render.com/docs/free (Gratis-Instanzen)
  - https://docs.railway.com/pricing/plans
  - https://www.heroku.com/blog/an-update-on-heroku/ (Februar 2026)
  - https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html
  - https://www.cyon.ch/hosting/webhosting (Preis, geprüft 25.12.2026)
  - https://www.hostpoint.ch/webhosting/webhosting.html (Preise, geprüft 25.12.2026)
  - https://www.hostpoint.ch/website-erstellen/ (Baukasten)
  - https://www.infomaniak.com/de/hosting/tarife-und-merkmale (Preise und Sprachen, geprüft 25.12.2026)
  - https://cloud.google.com/run/docs/overview/what-is-cloud-run
  - https://docs.aws.amazon.com/lambda/latest/dg/welcome.html
  - https://supabase.com/docs/guides/getting-started/api-keys
  - Repo knowledge-hub, README.md und .github/workflows/deploy.yml (Praxisbeispiel)
prompts: [mehr, einfach, beispiele, pruef-mich, elevator-pitch]
prompt_context: "Hosting-Arten: statisches Hosting (GitHub Pages, Cloudflare Workers Static Assets, Netlify), klassisches Webhosting (cyon, Hostpoint, Infomaniak), Serverless-Funktionen (AWS Lambda, Cloudflare Workers, Cloud Run functions, Supabase Edge Functions, Vercel Functions), Container-Plattform (Google Cloud Run, AWS ECS Fargate, Fly.io, Render), PaaS als Oberbegriff (Render, Railway, Vercel, Heroku im Wartungsmodus), Website-Baukasten, eigener Server/VPS (Infomaniak, Hetzner, Exoscale, EC2, eigener PC), Backend-as-a-Service (Supabase, Firebase); Frontend, Backend, Datenbank; alles im Frontend ist öffentlich; GitHub Pages Limiten 1 GB, 100 GB/Monat, nicht für kommerzielle SaaS; Knowledge Hub als Beispiel GitHub Pages + Supabase; statisch heisst nur Dateien ausliefern, dynamisch wird die App über Browser-JavaScript, Backend-as-a-Service, Edge Functions und geplante Builds"
---

:::tldr
Ein Projekt kann auf sechs Arten online gehen. **Statisches Hosting** liefert fertige Dateien aus (HTML, CSS, JavaScript) – günstig oder gratis, aber ohne eigenen Server. **Serverless-Funktionen** führen kleine Code-Stücke nur bei Bedarf aus. Eine **Container-Plattform** betreibt dein Image und skaliert es automatisch. Ein **eigener Server** gibt volle Kontrolle und volle Verantwortung. **Backend-as-a-Service** wie Supabase oder Firebase liefert Datenbank, Login und Speicher fertig. **Klassisches Webhosting** ist der fertig eingerichtete Server, den du mit anderen teilst. Die wichtigste Regel für alle: **Was im Browser landet, ist öffentlich** – Geheimnisse gehören auf den Server.
:::

## Die drei Teile einer Web-App

| Teil | Aufgabe | Wo es läuft |
|---|---|---|
| **Frontend** | Oberfläche: HTML, CSS, JavaScript | im Browser der Nutzerin |
| **Backend** | Logik, Rechte prüfen, APIs anderer Dienste aufrufen, Secrets verwenden | auf einem Server oder in einer Funktion |
| **Datenbank** | Daten dauerhaft speichern | beim Anbieter oder auf eigenem Server (Thema [Datenbanken](#/t/datenbanken)) |

Nicht jedes Projekt braucht alle drei. Eine Dokumentation oder ein Portfolio ist reines Frontend. Ein Chatbot mit API-Schlüssel braucht zwingend ein Backend, weil der Schlüssel nicht in den Browser darf.

## Die sechs Hosting-Arten

| Art | Was läuft dort | Beispiele | Stark bei | Grenzen |
|---|---|---|---|---|
| **Statisches Hosting** | fertige Dateien | GitHub Pages, Cloudflare Workers/Pages, Netlify | Dokus, Landingpages, Lern-Apps, Dashboards ohne Server | keine Server-Logik, keine Secrets |
| **Klassisches Webhosting** ([[Shared Hosting]]) | PHP-Seiten, WordPress, Dateien | cyon, Hostpoint, Infomaniak | KMU- und Vereinsseiten mit E-Mail und Domain | andere Sprachen nur je nach Anbieter und Tarif |
| **[[Serverless]]-Funktionen** | einzelne Funktionen, gestartet pro Anfrage | AWS Lambda, Cloudflare Workers, Cloud Run functions, Supabase Edge Functions | Webhooks, kleine APIs, KI-Aufrufe mit geheimem Schlüssel | Laufzeitgrenzen, Kaltstart |
| **Container-Plattform** | dein Container-Image | Google Cloud Run, AWS ECS Fargate, Fly.io, Render | ganze Backends, Agenten, beliebige Sprachen | Image bauen und pflegen |
| **Eigener Server** (VPS oder PC) | alles, was du installierst | Infomaniak, Hetzner, Exoscale, AWS EC2, eigener Rechner | volle Kontrolle, Dauerläufer | Updates, Sicherheit, Backup selbst |
| **[[Backend-as-a-Service]]** | Datenbank, Login, Dateispeicher, Funktionen | Supabase, Firebase | Apps mit Login und Daten ohne eigenes Backend | Bindung an den Anbieter |

## PaaS und Baukasten: zwei Begriffe, die dir auch begegnen

**[[Platform as a Service]] (PaaS)** ist ein Oberbegriff, keine siebte Art: Du gibst Code (meist per Git) ab, der Anbieter baut, betreibt und liefert HTTPS. Stand 25.12.2026:

| Anbieter | Zu beachten |
|---|---|
| **Render** | Gratis-Webdienst schläft nach **15 Minuten** ohne Anfragen ein (Aufwachen rund 1 Minute); Gratis-Postgres läuft nach **30 Tagen** ab |
| **Railway** | 30 Tage Testguthaben, danach Gratisplan mit sehr kleinem Kontingent; Hobby ab USD 5 pro Monat |
| **Vercel** | Gratisplan «Hobby» **nur für persönliche, nicht-kommerzielle** Nutzung |
| **Heroku** | seit Februar 2026 im Wartungsbetrieb ([[PaaS]]-Pionier ohne grosse Neuentwicklung) – für neue Projekte nicht erste Wahl |

**Website-Baukasten** (z. B. Hostpoint Sites, cyon Sitebuilder, Wix, Squarespace): Du klickst die Seite zusammen, Hosting ist inbegriffen. Hostpoint Sites kostet ab CHF 9 pro Monat (Stand 25.12.2026). Gut ohne Programmierkenntnisse; der Umzug zu einem anderen Anbieter ist meist mühsam.

Beim Webhosting lagen die Einstiegspreise am 25.12.2026 bei rund **CHF 11** (Infomaniak, mit Node.js und Python), **CHF 14.90** (cyon) und **CHF 15.90** (Hostpoint) pro Monat.

:::bildlich Vom Plakat bis zum eigenen Haus
- **Statisches Hosting** ist ein **Plakat**: einmal gedruckt, für alle gleich, kostet fast nichts – aber es kann nicht antworten.
- **Webhosting** ist ein **Zimmer in der Wohngemeinschaft**: Küche und Strom sind da, umbauen darfst du nicht.
- **Serverless** ist ein **Taxi**: kommt nur, wenn du rufst, und du zahlst pro Fahrt.
- Die **Container-Plattform** ist eine **möblierte Mietwohnung**: du bringst deinen Koffer (das Image), Strom und Hauswart sind inklusive.
- Der **eigene Server** ist ein **eigenes Haus**: alles nach deinem Plan – auch das Dach flicken.
- **Backend-as-a-Service** ist ein **Hotel**: Empfang, Schlüssel und Tresor stehen bereit; du nutzt, was angeboten wird.
:::

## Praxisbeispiel: dieser Knowledge Hub

Diese App ist **statisch** gebaut: `scripts/build.py` erzeugt HTML und JavaScript, ein GitHub-Actions-Workflow veröffentlicht sie bei jedem Push auf `main` auf **GitHub Pages**. Für die Synchronisation des Lernstands spricht der Browser direkt mit **Supabase**. Das geht ohne eigenes Backend, weil der verwendete **öffentliche Schlüssel** (Publishable Key) wenig darf und jede Zeile in der Datenbank durch [[Row Level Security]] geschützt ist: Jede Person sieht nur ihren eigenen Fortschritt.

```mermaid
flowchart LR
  G["📦 GitHub Repo"] -- "Push auf main → Actions" --> P["🌐 GitHub Pages<br/>(statisch)"]
  P --> B["👤 Browser"]
  B -- "Publishable Key + Login" --> S[("Supabase<br/>Postgres mit RLS")]
```

:::falle Secrets im Frontend
Bei statischem Hosting gibt es keinen Server, der etwas verstecken könnte. **Alles**, was ins Frontend gebaut wird, kann jede Besucherin im Browser lesen – auch ein API-Schlüssel für ein Sprachmodell. Wer einen KI-Schlüssel ins JavaScript schreibt, finanziert Fremden ihre Anfragen ([[LLMjacking]]). Öffentlich sein dürfen nur Schlüssel, die dafür gebaut sind, etwa der Publishable Key von Supabase zusammen mit Row Level Security. Geheime Schlüssel gehören in eine Serverless-Funktion oder ein Backend.
:::

## Statisch heisst nicht «kann nichts»

«Statisch» beschreibt nur den **Server**: Er liefert Dateien aus und führt selbst keinen Code von dir aus. Die **App** kann trotzdem dynamisch sein, weil die Arbeit anderswo passiert:

| Was du brauchst | Wo es läuft | Beispiel mit statischer Seite |
|---|---|---|
| Rechnen, Filtern, Oberfläche | im Browser (JavaScript, WebAssembly) | Kalkulator, Lern-App |
| Gemeinsame Daten und Login | bei einem [[Backend-as-a-Service]] | Supabase-Datenbank mit [[Row Level Security]] |
| Code mit geheimem Schlüssel | in einer Serverless-Funktion | Supabase Edge Function ruft ein Sprachmodell auf |
| Regelmässige Aufgaben | in der Datenbank oder in CI | Supabase `pg_cron`; GitHub Actions baut die Seite neu |

GitHub Pages + Supabase ist also eine vollwertige Web-App mit Datenbank und Server-Logik – nur läuft beides **bei Supabase, nicht auf GitHub Pages**. Die Nutzungsbedingungen von Pages gelten weiterhin: Wer damit eine kommerzielle SaaS betreibt, verlegt nur das Backend, nicht das Problem. Wie die einzelnen Teile ausgeliefert werden, steht in der Lektion [Edge Functions deployen](#/l/cloud-hosting/edge-functions-deployen).

:::falle Login mit Passwort auf GitHub Pages
GitHub schreibt, Pages solle **nicht** für sensible Vorgänge wie das Senden von Passwörtern genutzt werden – auch wenn das Passwort an Supabase geht. Sicherer Weg: Anmeldung per **E-Mail-Link** oder **OAuth**, oder das Frontend bei einem Anbieter ohne diese Einschränkung hosten.
:::

## GitHub Pages: was es kann und was nicht

Stand 25.12.2026 laut GitHub-Dokumentation:

- veröffentlichte Seite höchstens **1 GB**, Bandbreite weiche Grenze **100 GB pro Monat**, Deployment bricht nach **10 Minuten** ab;
- **nicht gedacht** als kostenloses Hosting für Online-Geschäfte, E-Commerce oder kommerzielle Software-as-a-Service und **nicht** für sensible Vorgänge wie Passwörter oder Kreditkartendaten;
- öffentliche Repos mit GitHub Free, private Repos mit bezahlten Plänen.

:::gem Statisch plus Backend-as-a-Service trägt weit
Viele Prototypen und interne Tools brauchen keinen eigenen Server: Ein statisches Frontend plus Supabase oder Firebase für Login und Daten plus eine einzelne Serverless-Funktion für den KI-Aufruf mit geheimem Schlüssel. Das ist günstig, schnell online und lässt sich später gezielt ausbauen.
:::

:::berater Im Kundengespräch
Die erste Frage ist nicht «AWS oder Google?», sondern «Was muss die Anwendung **tun**?» Nur anzeigen → statisch. Daten und Login → Backend-as-a-Service. Geheime Schlüssel, eigene Logik, Agenten → Funktion oder Container. Dauerläufer mit besonderen Anforderungen → Server. Erst danach kommt die Anbieterwahl (Lektion [Hosting beraten](#/l/cloud-hosting/hosting-beraten)).
:::

:::spickzettel
- Web-App = **Frontend** (Browser) + **Backend** (Server/Funktion) + **Datenbank**
- Sechs Arten: **statisch · Webhosting · Serverless · Container-Plattform · eigener Server · Backend-as-a-Service**
- **PaaS** = Oberbegriff «Code abgeben, Anbieter betreibt»; Gratisbedingungen prüfen
- **Statisch** beschreibt den Server, nicht die App: Daten und Logik können bei Supabase oder in Funktionen liegen
- **Alles im Frontend ist öffentlich** – Secrets nur im Backend
- Öffentlicher Supabase-Schlüssel ist ok **nur mit Row Level Security**
- GitHub Pages: **1 GB**, **100 GB/Monat** weich, **10 Min.** Deploy, **nicht für kommerzielle SaaS**
- Prototyp-Muster: **statisch + BaaS + eine Funktion**
:::

:::selbstcheck 3
