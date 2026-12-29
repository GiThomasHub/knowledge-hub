---
title: Backend-Anbieter vergleichen und wann sich Bezahlen lohnt
level: L3
summary: Supabase, Firebase, Appwrite, Convex, Neon, Turso, Cloudflare und Selbstbetrieb im Vergleich – Gratisgrenzen, Kosten bei mehreren Projekten, Auslöser fürs Bezahlen und der Ausstieg.
competencies: [ki-cld-10]
volatility: hoch
last_verified: 2026-12-29
sources:
  - https://supabase.com/pricing.md (Supabase Pläne, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/platform/billing-faq (Gratisgrenze über alle Organisationen)
  - https://supabase.com/llms-full.txt (Kosten je zusätzliches Projekt)
  - https://appwrite.io/pricing.md (Appwrite Pläne, geprüft 29.12.2026)
  - https://appwrite.io/blog/post/appwrite-vs-nhost (Lizenz und Selbstbetrieb)
  - https://nhost.io/pricing (Nhost Pläne, geprüft 29.12.2026)
  - https://docs.nhost.io/platform/cloud/billing (Kosten zusätzlicher Projekte)
  - https://neon.com/pricing (Neon Pläne, geprüft 29.12.2026)
  - https://firebase.google.com/docs/projects/billing/firebase-pricing-plans (Spark und Blaze)
  - https://firebase.google.com/docs/functions/faq-and-troubleshooting (Functions brauchen Blaze)
  - https://www.convex.dev/pricing (Convex Pläne, geprüft 29.12.2026)
  - https://docs.convex.dev/production/state/limits (Convex Grenzen)
  - https://docs.convex.dev/auth (Anmeldung bei Convex)
  - https://turso.tech/pricing (Turso Pläne, geprüft 29.12.2026)
  - https://developers.cloudflare.com/d1/platform/limits/ (D1 Grenzen)
  - https://developers.cloudflare.com/workers/platform/limits/ (Workers Grenzen)
  - https://pocketbase.io/docs/ (PocketBase, Reifegrad)
  - https://www.infomaniak.com/en/hosting/vps-lite (VPS in der Schweiz)
  - https://www.fxstreet.com/news/swiss-franc-trades-flat-against-us-dollar-ahead-of-us-pce-inflation-data-202612230320 (Wechselkurs 23.12.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Backend-as-a-Service und Datenbank-Dienste vergleichen für kleine Projekte aus der Schweiz: Supabase, Firebase, Appwrite, Nhost, Convex, Neon, Turso, Cloudflare D1 und Workers, PocketBase und Selbstbetrieb auf einem VPS; Gratisgrenzen, Kosten bei 3 bis 6 Projekten in CHF, wann sich Bezahlen lohnt, Ausstieg; Windows"
---

:::tldr
Vergleiche Anbieter nicht nach Funktionslisten, sondern nach fünf Fragen: Welche **Datenbankart**? Ist **Login** dabei? Wo läuft **Server-Code**? Was kostet es bei **deiner** Projektzahl? Und wie kommst du **wieder weg**? Bezahlen lohnt sich nicht erst, wenn das Gratiskontingent voll ist, sondern sobald Ausfall oder Datenverlust jemandem wehtun.
:::

## Vier Familien

| Familie | Beispiele | Du bekommst | Du gibst ab oder baust selbst |
|---|---|---|---|
| **Komplettpaket auf PostgreSQL** | Supabase, Nhost, Neon | relationale Datenbank, Login, Funktionen | etwas Kontrolle über den Server |
| **Komplettpaket mit eigener Schnittstelle** | Firebase, Appwrite, Convex | sehr schneller Start, Echtzeit | Umzug heisst Code anpassen |
| **Vor allem Datenbank** | Turso, Cloudflare D1 (mit Workers) | günstig bei vielen kleinen Projekten | Login und Regeln teils selbst |
| **Selbst betreiben** | PocketBase, Supabase oder Appwrite auf eigenem Server | volle Kontrolle, Standort | Updates, Backup, Sicherheit, Bereitschaft |

Was [[Backend-as-a-Service]] überhaupt ist, erklärt [Supabase und Firebase](#/l/cloud-hosting/supabase-und-firebase).

:::bildlich Wohnen
Ein Komplettpaket ist die **möblierte Wohnung**: einziehen und loslegen, aber die Küche bleibt beim Vermieter. Nur eine Datenbank zu mieten ist die **leere Wohnung**: günstiger, du richtest selbst ein. Selbst betreiben ist das **eigene Haus**: alles deins, auch das undichte Dach.
:::

## Gratisgrenzen und erster Preis

Stand 29.12.2026, laut den Anbietern. Preise in USD pro Monat.

| Anbieter | Datenbank | Login dabei | Gratis | Bezahlt ab |
|---|---|---|---|---|
| **Supabase** | PostgreSQL | ja | 2 aktive Projekte, je 500 MB; Pause nach 1 Woche, keine Backups | 25 |
| **Nhost** | PostgreSQL (mit Hasura GraphQL) | ja | 1 aktives Projekt, 1 GB; Pause nach 1 Woche | 25 |
| **Neon** | PostgreSQL | ja | 100 Projekte, je 1 GB (total 20 GB); schläft nach 5 Minuten | nach Verbrauch, ohne Mindestbetrag |
| **Firebase** | Firestore (Dokumente) | ja | Spark; **Functions und Storage brauchen Blaze** | nach Verbrauch |
| **Appwrite** | eigene Tabellen-Schnittstelle | ja | 2 Projekte; Pause nach 1 Woche | 25 |
| **Convex** | eigene, mit Echtzeit | Convex Auth oder fremder Dienst | 0,5 GB, 1 Mio. Funktionsaufrufe | 25 **pro Entwickler** |
| **Turso** | SQLite-kompatibel | nein | 100 Datenbanken, 5 GB total | 5.99 |
| **Cloudflare D1 + Workers** | SQLite | nein | 10 Datenbanken, 5 GB total; 100’000 Anfragen pro Tag | nach Plan |

Turso gehört laut eigener Preisseite inzwischen zu Supabase. Bei Anbietern, die sich zusammenschliessen oder neue Produkte starten, prüfst du die Angaben vor jeder Offerte neu.

:::falle «Gratis» heisst nicht «für Kunden geeignet»
Pause nach einer Woche, keine automatischen Backups, keine Zusage zur Verfügbarkeit: Für Lernprojekte völlig in Ordnung, für die Kunden-App nicht.
:::

## Was kosten 3 oder 6 Projekte?

Vereinfachte Rechnung für kleine Projekte, ohne Mehrverbrauch. Rechenannahme **CHF 0.87 je USD** (Ende Dezember 2026), ohne Steuern. Die Lektion [Hosting beraten](#/l/cloud-hosting/hosting-beraten) rechnet mit dem früheren Kurs 0.84.

| Variante | 3 Projekte | 6 Projekte |
|---|---|---|
| Supabase Pro (25 + 10 je weiteres) | USD 45 ≈ **CHF 39** | USD 75 ≈ **CHF 65** |
| Appwrite Pro (25 + 15 je weiteres) | USD 55 ≈ **CHF 48** | USD 100 ≈ **CHF 87** |
| Nhost Pro (25 + ca. 15 je weiteres) | ca. USD 55 ≈ **CHF 48** | ca. USD 100 ≈ **CHF 87** |
| Neon, Turso oder D1 im Gratisplan | CHF 0 innerhalb der Grenzen | CHF 0 innerhalb der Grenzen |

Die letzte Zeile ist **kein gleichwertiger Ersatz**: Bei Turso und D1 fehlt das Login, bei allen dreien gelten enge Grenzen für Speicher, Rechenzeit oder Verlauf.

:::gem Nicht jedes Vorhaben braucht ein eigenes Projekt
Mehrere **eigene** Kleinst-Apps kannst du in einem Projekt führen, sauber getrennt nach Schema. Der Preis dafür: Benutzerkonten, Schlüssel, Grenzen, Ausfall und Wiederherstellung sind gemeinsam. Für Hobby vertretbar – für **Kundendaten** nimm ein Projekt pro Kunde, sonst wird aus einem Fehler ein Vorfall bei allen.
:::

## Wann sich Bezahlen lohnt

Schon **ein** Ja genügt:

1. Echte Personendaten oder Geschäftsdaten liegen darin → automatische Backups.
2. Die App muss erreichbar sein, wenn niemand sie vorher «aufweckt» → kein Pausieren.
3. Ein Kunde bezahlt dafür → Support und planbare Grenzen.
4. Verlangt sind Funktionen wie [[SSO]] oder längere Protokolle.
5. Die Zeit für Umwege kostet mehr als das Abo.

```mermaid
flowchart TD
  A{Kundendaten oder zahlender Kunde?} -->|ja| P[Bezahlplan, Kosten weiterverrechnen]
  A -->|nein| B{Darf die App schlafen?}
  B -->|ja| G[Gratisplan, eigener Dump]
  B -->|nein| C{Server-Betrieb gewollt?}
  C -->|ja| S[eigener VPS]
  C -->|nein| P
```

Rechne ehrlich: Bei CHF 39 im Monat lohnt sich eine Bastellösung, die **zwei Stunden Pflege pro Monat** braucht, für niemanden mit Stundenansatz.

## Selbst betreiben

Ein kleiner virtueller Server in der Schweiz kostet wenig (Infomaniak VPS Lite ab CHF 2.70 pro Monat, Stand 29.12.2026). Das ist aber der Preis für die **Hardware**, nicht für den Betrieb.

- **Supabase selbst betrieben** entspricht **einem** Projekt und braucht mindestens 4 GB RAM und 2 Kerne – der kleinste Tarif reicht dafür nicht.
- **PocketBase** ist ein einzelnes Programm mit SQLite, Login und Datei-Speicher. Laut Projekt vor Version 1.0 **nicht für kritische Anwendungen** empfohlen.
- **Appwrite** ist quelloffen (BSD-3-Lizenz) und lässt sich selbst betreiben.

Wann sich ein eigener Server rechnet, zeigt [VPS und eigener Server](#/l/cloud-hosting/vps-und-server).

## Ausstieg zuerst denken

| Was du nutzt | Umzug |
|---|---|
| reines PostgreSQL (Tabellen, SQL) | gut: Dump ziehen, anderswo einspielen |
| Policies, Auth-Funktionen, Edge Functions | mittel: anpassen und neu testen |
| Firestore, Convex, anbietereigene Schnittstellen | aufwendig: Datenzugriff neu schreiben |
| Benutzerkonten | eigene Prüfung, siehe [Login beraten](#/l/login/login-beraten) |

:::gem Der Ausstiegstest in einer Stunde
Ziehe einen Dump und spiele ihn lokal ein, wie in [Index, Transaktion, Migration](#/l/datenbanken/index-transaktion-migration) beschrieben. Notiere alles, was dabei fehlt. Diese Liste ist dein **echter** Lock-in – meist kürzer oder länger als gedacht.
:::

:::berater
Zeig dem Kunden drei Zeilen statt zehn Anbieter: **Empfehlung**, **günstigere Alternative mit ihrem Haken**, **Ausstiegsweg**. Und halte fest, **auf wessen Namen** das Konto läuft: Es sollte dem Kunden gehören, nicht dir.
:::

:::spickzettel
- Fünf Fragen: Datenbankart, Login, Server-Code, Kosten bei **deiner** Projektzahl, Ausstieg
- Supabase Pro: 25 USD, jedes weitere Projekt rund 10 USD
- Gratispläne: Pause, enge Grenzen, teils ohne Backup
- Bezahlen, sobald **echte Daten, Kunden oder Verfügbarkeit** im Spiel sind
- Selbstbetrieb: Server billig, **Zeit** teuer
- Konto auf den Namen des Kunden
:::

:::selbstcheck 3
:::
