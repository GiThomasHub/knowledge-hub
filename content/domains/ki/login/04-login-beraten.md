---
title: Login beraten – Anbieter, SSO, Kosten, Umzug und Datenschutz
level: L4
summary: Welcher Login-Dienst zu welcher Kundschaft passt, was Firmenanmeldung kostet, wie man Konten wieder wegbekommt und welche Fragen das revidierte Datenschutzgesetz stellt.
competencies: [ki-auth-04]
volatility: hoch
last_verified: 2026-12-29
sources:
  - https://supabase.com/pricing.md (Pläne, aktive Nutzer, SSO, geprüft 29.12.2026)
  - https://auth0.com/pricing (Gratisplan und Bezahlpläne, geprüft 29.12.2026)
  - https://clerk.com/pricing (Gratisplan, Pro, SSO-Verbindungen, geprüft 29.12.2026)
  - https://clerk.com/articles/clerk-security-how-we-protect-your-users (Datenhaltung in den USA)
  - https://learn.microsoft.com/en-us/entra/external-id/customers/faq-customers (External ID, Gratisgrenze)
  - https://learn.microsoft.com/en-us/entra/fundamentals/licensing (Entra ID Free)
  - https://learn.microsoft.com/en-us/security/zero-trust/develop/identity-supported-account-types (ein oder mehrere Mandanten)
  - https://learn.microsoft.com/en-us/entra/architecture/authenticate-applications-and-users (SSO mit OIDC oder SAML)
  - https://www.keycloak.org/docs/latest/server_admin/index.html (Keycloak, Funktionen)
  - https://supabase.com/docs/guides/platform/migrating-to-supabase/auth0 (Import von Passwort-Hashes)
  - https://supabase.com/docs/guides/auth.md (fremde Login-Dienste mit Supabase)
  - https://auth0.com/docs/troubleshoot/customer-support/manage-subscriptions/export-data (Export der Hashes, geprüft 29.12.2026)
  - https://clerk.com/changelog/2024-10-23-export-users (Export mit Hashes)
  - https://neon.com/docs/auth/migrate/from-supabase (Passwörter nicht übertragbar)
  - https://www.fedlex.admin.ch/eli/cc/2022/491/de (Datenschutzgesetz, Art. 6, 8, 9, 16, 19, 24, 25)
  - https://www.edoeb.admin.ch/de/20240815-swiss-us-dpf (Datenschutz-Rahmen Schweiz–USA)
  - https://www.edoeb.admin.ch/de/strafbestimmungen (Bussen)
  - https://www.fxstreet.com/news/swiss-franc-trades-flat-against-us-dollar-ahead-of-us-pce-inflation-data-202612230320 (Wechselkurs 23.12.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Login-Dienst für Schweizer Kunden auswählen: Supabase Auth, Auth0, Clerk, Keycloak, Microsoft Entra ID und Entra External ID; monatlich aktive Nutzer, SSO mit SAML oder OIDC, Kosten in CHF, Export und Import von Passwort-Hashes, revDSG (Auftragsbearbeitung, Bekanntgabe ins Ausland, USA-Rahmen), Windows und Microsoft 365"
---

:::tldr
Zuerst klären, **wer** sich anmeldet: eigene Mitarbeitende, Privatpersonen oder Mitarbeitende **von Firmenkunden**. Daraus folgt der Dienst. Bezahlt wird meist nach [[Monatlich aktive Nutzer|monatlich aktiven Nutzern]] – bei Firmenanmeldung zusätzlich pro Verbindung oder pro SSO-Nutzer. Und vor dem Start prüfen, ob und wie du die Konten wieder **wegbekommst**.
:::

## Drei Kundschaften, drei Antworten

| Wer meldet sich an | Naheliegend | Warum |
|---|---|---|
| Mitarbeitende einer Firma mit Microsoft 365 | **Microsoft Entra ID** | Konten, MFA und Austritte sind dort schon geregelt |
| Privatpersonen, Vereinsmitglieder | **Login deines Backends** (z. B. Supabase Auth) | eine Plattform, günstig, offene Registrierung |
| Mitarbeitende mehrerer **Firmenkunden** | Dienst mit **SSO pro Kunde** | jeder Kunde will sein eigenes Firmenkonto nutzen |

```mermaid
flowchart TD
  A{Wer meldet sich an?} -->|eigene Mitarbeitende mit M365| E[Entra ID]
  A -->|Privatpersonen| B[Login des Backends]
  A -->|Firmenkunden| C{Verlangen sie SSO?}
  C -->|nein| B
  C -->|ja| D{Eigener Betrieb gewollt und leistbar?}
  D -->|ja| K[Keycloak]
  D -->|nein| S[Dienst mit SSO: Supabase Pro, Auth0, Clerk, Entra]
```

:::bildlich Schliessanlage
Entra ID ist die Schliessanlage, die die Firma **schon hat**: Du hängst deine Tür daran. Ein Login-Dienst ist der **Schlüsseldienst**, der für dich ausgibt und sperrt. Keycloak ist die **eigene Werkstatt**: volle Kontrolle, aber du stehst selbst an der Werkbank, auch am Sonntag.
:::

## Die Anbieter

Stand 29.12.2026, laut den Anbietern. MAU = monatlich aktive Nutzer.

| Dienst | Kostenlos bis | Bezahlt ab | Firmenanmeldung (SSO) | Zu beachten |
|---|---|---|---|---|
| **Supabase Auth** | 50’000 MAU (Gratisplan) | Pro ab USD 25/Monat, 100’000 MAU | SAML ab Pro: 50 SSO-Nutzer inklusive, dann USD 0.015 | Region Zürich wählbar |
| **Auth0** | 25’000 MAU, 1 Firmenverbindung | ab USD 35/Monat (500 MAU); B2B Essentials ab USD 150 | ab Gratisplan eine Verbindung | Sprünge zwischen den Plänen beachten |
| **Clerk** | 50’000 aktive Nutzer pro App | Pro USD 25 monatlich (20 bei Jahreszahlung) | 1 Verbindung in Pro, jede weitere USD 75/Monat | MFA erst ab Pro; Daten in den USA |
| **Entra External ID** | 50’000 MAU (Kernfunktionen) | nach Verbrauch; Zusatzfunktionen extra | Microsoft-Umfeld | für **Kundschaft**, nicht für Mitarbeitende |
| **Keycloak** | Software kostenlos | Server und Betrieb | OIDC, OAuth 2.0, SAML, Anbindung fremder Konten | Updates, Backup, Ausfall sind deine Sache |

Für die eigenen Mitarbeitenden gehört **Entra ID Free** zu Microsoft-Cloud-Abos; weitergehende Funktionen brauchen höhere Lizenzen.

Du musst dich nicht für «alles aus einer Hand» entscheiden: Supabase kann auch Tokens von Clerk, Auth0, Firebase Auth, Amazon Cognito oder WorkOS annehmen. Das lohnt sich, wenn der Kunde einen dieser Dienste schon nutzt – sonst sind es zwei Systeme statt eines.

## SSO für Firmenkunden

[[SSO]] läuft über **SAML** oder **OpenID Connect**. Bei Microsoft legst du eine **App-Registrierung** an und entscheidest, wer sich anmelden darf:

- **Ein Mandant** (single tenant): nur Konten **einer** Organisation – typisch für eine interne App.
- **Mehrere Mandanten** (multitenant): Konten aus beliebigen Organisationen – typisch für ein Produkt. Dann **muss deine App prüfen**, welche Firma gerade kommt, und ihr nur die eigenen Daten zeigen ([Mandantenfähigkeit](#/l/login/zugriffsrechte-bauen)).

:::falle «Anmeldung mit Microsoft» ist noch keine Zugangsbeschränkung
Eine mandantenübergreifend registrierte App lässt **jedes** Firmenkonto herein. Wer nur die eigenen Kunden will, prüft den Mandanten und führt eine Liste.
:::

## Rechenbeispiele in CHF

Rechenannahme **CHF 0.87 je USD** (Kurs Ende Dezember 2026), ohne Steuern, Stand 29.12.2026.

| Fall | Supabase | Clerk |
|---|---|---|
| Vereins-App, 3’000 aktive Nutzer | Gratisplan: CHF 0 – aber ohne Backups und mit Pausieren | Gratisplan: CHF 0 |
| Dasselbe als Kundenprojekt mit Backups | Pro: USD 25 ≈ **CHF 22** | Login allein; Datenbank kommt dazu |
| 3 Firmenkunden mit SSO, 300 SSO-Nutzer | 25 + 250 × 0.015 = USD 28.75 ≈ **CHF 25** | 25 + 2 × 75 = USD 175 ≈ **CHF 152** |

Die letzte Zeile zeigt: **Das Preismodell entscheidet.** Pro Verbindung abzurechnen trifft dich bei vielen kleinen Firmenkunden, pro Nutzer bei wenigen grossen.

:::gem Die Kurve rechnen, nicht den Startpreis
Frage nach den Zahlen in zwei Jahren: aktive Nutzer, Firmenkunden mit SSO, benötigte Zusatzfunktionen (MFA, Protokolle, längere Aufbewahrung). Rechne diese drei Punkte für zwei Anbieter auf einer halben Seite durch. Gratisgrenzen sehen ähnlich aus, die Kosten **darüber** nicht.
:::

## Ausstieg: Bekommst du die Konten wieder heraus?

Passwörter liegen als [[Hash]] vor. Nur wenn du die Hashes mitnehmen kannst **und** das Ziel das Verfahren versteht, merkt niemand etwas vom Umzug.

| Frage | Befund (Stand 29.12.2026) |
|---|---|
| Nimmt Supabase fremde Hashes an? | ja, bcrypt und Argon2 |
| Gibt Auth0 die Hashes heraus? | nur auf Anfrage beim Support, **nicht im Gratisplan** |
| Gibt Clerk sie heraus? | ja, als CSV-Export selbst auslösbar |
| Supabase → Login von Neon | Passwörter lassen sich **nicht** übertragen |

Ohne Hashes müssen alle ihr Passwort neu setzen – und manche kommen nie zurück. Plane beim Umzug ausserdem:

1. **Nutzer-IDs behalten**, sonst zeigen alle Datensätze ins Leere.
2. Anmeldung über Google oder Microsoft mit neuen Zugangsdaten und Rücksprung-Adressen.
3. Passkeys hängen an der **Domain**: Bei einem Domainwechsel müssen sie neu angelegt werden.
4. Probeumzug mit Testkonten, dann Stichtag.

## Datenschutz nach revDSG

Login-Daten sind Personendaten. Diese Punkte gehören ins Projekt (Gesetz in Kraft seit 01.09.2023):

- **Auftragsbearbeitung (Art. 9):** Der Anbieter bearbeitet Daten für deinen Kunden – Vertrag (DPA) abschliessen und Unterauftragnehmer ansehen.
- **Ausland (Art. 16):** Bekanntgabe nur in Länder mit angemessenem Schutz oder mit Garantien. Die USA gelten seit dem 15.09.2024 nur für Firmen als angemessen, die nach dem **Swiss-U.S. Data Privacy Framework** zertifiziert sind.
- **Information (Art. 19)** in der Datenschutzerklärung, **Auskunft (Art. 25)** und **Löschung** nicht mehr nötiger Daten (Art. 6).
- **Sicherheit (Art. 8)** und **Meldung** von Verletzungen mit hohem Risiko an den EDÖB (Art. 24).

Vorsätzliche Verstösse gegen bestimmte Pflichten können mit Bussen bis CHF 250’000 bestraft werden, die sich gegen die verantwortliche **Person** richten. Das ist eine Orientierung, keine Rechtsberatung.

:::falle «Serverstandort Zürich, also alles erledigt»
Die Region sagt, wo die Daten liegen. Ob Anbieter oder Unterauftragnehmer vom Ausland zugreifen können, steht im Vertrag – und der gehört geprüft.
:::

:::praxis Angebot an eine Schweizer KMU
Schreibe fünf Zeilen hinein: **wer** sich anmeldet und wie, **Kosten** heute und bei dreifacher Nutzerzahl, **Datenort** und Vertrag, **wer** Konten sperrt, **wie** die Konten beim Anbieterwechsel mitgehen.
:::

:::berater
Empfiehl nicht den Dienst mit den meisten Funktionen, sondern den, den **nach dir** jemand betreuen kann. Bei einer KMU mit Microsoft 365 ist das für interne Werkzeuge fast immer Entra ID: keine zweite Benutzerverwaltung, und der Austritt sperrt auch deine App.
:::

:::spickzettel
- Erst **wer**, dann womit: intern → Entra ID · Privat → Backend-Login · Firmenkunden → SSO
- Abrechnung nach **MAU**, bei SSO pro Verbindung **oder** pro Nutzer
- **Keycloak** ist gratis lizenziert, nicht gratis betrieben
- Ausstieg prüfen: **Hashes** exportierbar? IDs behalten?
- revDSG: Vertrag, Ausland, Information, Auskunft, Meldung
:::

:::selbstcheck 3
:::
