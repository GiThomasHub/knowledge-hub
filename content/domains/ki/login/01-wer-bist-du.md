---
title: Wer bist du, was darfst du? Anmelden verstehen
level: L1
summary: Authentifizierung und Autorisierung sowie Passwort, E-Mail-Link, Anmeldung über Google oder Microsoft, Passkey und Mehr-Faktor-Anmeldung – was sie leisten und wo sie schwach sind.
competencies: [ki-auth-01]
volatility: mittel
last_verified: 2026-12-29
sources:
  - https://supabase.com/docs/guides/auth (Authentifizierung, Autorisierung, Anmeldearten, geprüft 29.12.2026)
  - https://pages.nist.gov/800-63-4/sp800-63b/authenticators/ (Passwortregeln, geprüft 29.12.2026)
  - https://pages.nist.gov/800-63-4-Implementation-Resources/faqs/index.html (keine Zeichenregeln, kein Zwangswechsel)
  - https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-63B-4.pdf (abgetippte Codes sind nicht phishing-resistent)
  - https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html (Passwörter speichern)
  - https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html (bei jeder Anfrage prüfen)
  - https://openid.net/specs/openid-connect-core-1_0.html (OpenID Connect auf OAuth 2.0)
  - https://fidoalliance.org/passkeys/ (Passkeys)
  - https://fidoalliance.org/how-fido-works/ (öffentlicher und privater Schlüssel)
  - https://supabase.com/docs/guides/auth/passkeys (Passkeys bei Supabase experimentell, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/auth/auth-mfa (zweiter Faktor, aal1 und aal2)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Anmelden verstehen: Authentifizierung (wer bist du) und Autorisierung (was darfst du); Passwort (mindestens 15 Zeichen als einziger Faktor, keine Zeichenregeln, gehasht speichern), E-Mail-Link und Einmalcode, Anmeldung über Google oder Microsoft mit OAuth 2.0 und OpenID Connect, SSO, Passkeys (phishing-resistent, an die Domain gebunden), Mehr-Faktor mit TOTP oder SMS; Schweiz, Windows"
---

:::tldr
Jede Anmeldung beantwortet zwei verschiedene Fragen: **Wer bist du?** ([[Authentifizierung]]) und **Was darfst du?** ([[Autorisierung]]). Ein Login-Dienst löst vor allem die erste. Die zweite musst du in deiner App und Datenbank selbst regeln. Für die erste Frage sind **[[Passkey|Passkeys]]** und die Anmeldung über ein bestehendes Konto meist die bessere Wahl als noch ein Passwort.
:::

## Zwei Fragen, die oft verwechselt werden

| | Authentifizierung | Autorisierung |
|---|---|---|
| Frage | Wer bist du? | Was darfst du? |
| Beispiel | Lea meldet sich mit ihrem Passkey an | Lea darf ihre Rechnungen sehen, nicht die von Tom |
| Wann | beim Anmelden | **bei jeder einzelnen Anfrage** |
| Wer löst es | meist ein Login-Dienst | deine App und deine Datenbank |

:::bildlich Ausweiskontrolle und Schlüsselbund
An der Rezeption zeigst du deinen **Ausweis**: Das ist die Authentifizierung. Danach bekommst du einen **Badge**, der nur bestimmte Türen öffnet: Das ist die Autorisierung. Ein echter Ausweis öffnet noch lange nicht den Serverraum.
:::

:::falle «Wir haben Login, also ist es geschützt»
Eine App verlangt eine Anmeldung, prüft danach aber nicht, **wem** ein Datensatz gehört. Wer in der Adresse `/rechnung/1001` auf `/rechnung/1002` ändert, sieht eine fremde Rechnung. Das heisst [[IDOR]]. Wie du es verhinderst, zeigt die Lektion [Zugriffsrechte bauen](#/l/login/zugriffsrechte-bauen).
:::

## Die Anmeldearten im Überblick

| Art | So läuft es | Stärke | Schwäche |
|---|---|---|---|
| **Passwort** | E-Mail und Geheimnis eintippen | kennt jeder | wird wiederverwendet, erraten, abgefischt |
| **E-Mail-Link oder Code** | Link anklicken oder Code abtippen | kein Passwort zu merken | so sicher wie das Postfach; Mails kommen verspätet |
| **Über Google, Microsoft usw.** | Weiterleitung zum bestehenden Konto | kein neues Passwort, dortige Sicherheit gilt mit | du hängst vom Anbieter ab |
| **Passkey** | Fingerabdruck, Gesicht oder PIN am Gerät | kaum abfischbar, schnell | noch nicht überall; Wiederherstellung planen |

## Passwörter: die Regeln haben sich geändert

Die US-Behörde NIST hat ihre Richtlinie überarbeitet. Sie ist in der Schweiz nicht verbindlich, gilt aber als gute Referenz:

- **Länge zählt:** Ist das Passwort der einzige Faktor, sind mindestens **15 Zeichen** verlangt.
- **Keine Zeichenregeln** («ein Grossbuchstabe, ein Sonderzeichen»): Sie führen zu `Sommer2026!`.
- **Kein Wechsel auf Vorrat.** Geändert wird bei Verdacht auf Diebstahl.
- **Sperrliste:** häufige und bereits geleakte Passwörter ablehnen.

Gespeichert wird nie das Passwort selbst, sondern ein **Hash**, ein Fingerabdruck, der sich nicht zurückrechnen lässt. Dafür braucht es ein absichtlich **langsames** Verfahren wie Argon2id oder bcrypt; schnelle wie SHA-256 sind ungeeignet. Die wichtigste Regel für dich: **Speichere keine Passwörter selbst**, wenn ein geprüfter Dienst das übernehmen kann.

## Anmelden mit Google oder Microsoft

Dahinter stecken zwei Standards. **[[OAuth]] 2.0** regelt, dass eine App im Namen einer Person **auf etwas zugreifen** darf, ohne deren Passwort zu kennen. **[[OpenID Connect]]** (OIDC) setzt darauf auf und ergänzt, was für ein Login fehlt: die verlässliche Aussage, **wer** sich angemeldet hat, verpackt in ein **ID Token**.

```mermaid
sequenceDiagram
  participant P as 👤 Person
  participant A as 🧩 Deine App
  participant M as 🔐 Microsoft
  P->>A: «Mit Microsoft anmelden»
  A->>M: Weiterleitung
  P->>M: Anmeldung (Passwort, MFA …)
  M->>A: zurück mit einem Code
  A->>M: Code gegen Tokens tauschen
  M->>A: ID Token: das ist Lea
```

Deine App sieht das Microsoft-Passwort **nie**. Nutzt eine Firma ein zentrales Konto für viele Anwendungen, heisst das **[[SSO]]** (Single Sign-on): einmal anmelden, überall drin – und beim Austritt wird ein Konto gesperrt statt zwanzig.

## Passkeys

Ein Passkey besteht aus einem **Schlüsselpaar**. Der private Schlüssel bleibt auf deinem Gerät oder wird über deinen Passwortmanager auf deine Geräte synchronisiert, der Dienst speichert nur den öffentlichen. Bei der Anmeldung beweist das Gerät, dass es den privaten hat.

Der grosse Vorteil: Ein Passkey ist **an die Domain gebunden**. Auf einer nachgebauten Seite funktioniert er nicht, darum heisst er **phishing-resistent**. Dein Fingerabdruck entsperrt nur das Gerät und wird nicht übertragen.

**Stand 29.12.2026:** Bei Supabase ist die Passkey-Unterstützung laut Dokumentation noch **experimentell**; die Schnittstelle kann sich ändern. Für eine Kunden-App heisst das: Passkey zusätzlich anbieten, nicht als einzigen Weg.

## Mehr-Faktor-Anmeldung (MFA)

[[MFA]] verlangt zwei **verschiedene Arten** von Nachweis: etwas, das du weisst (Passwort), hast (Handy, Sicherheitsschlüssel) oder bist (Fingerabdruck). Zwei Passwörter sind kein zweiter Faktor.

| Zweiter Faktor | Einschätzung |
|---|---|
| **SMS-Code** | besser als nichts; abfischbar, und Nummern lassen sich übernehmen |
| **App-Code (TOTP)**, z. B. Microsoft Authenticator | solide und ohne Zusatzkosten beim Versand; auf gefälschten Seiten trotzdem abfischbar |
| **Passkey oder Sicherheitsschlüssel** | phishing-resistent |

Alle Codes, die man **abtippt**, kann eine gefälschte Seite abgreifen und sofort weiterverwenden.

:::gem Den Wiederherstellungsweg zuerst planen
Die Anmeldung ist nur so stark wie der schwächste Weg zurück ins Konto. Ein Passkey nützt wenig, wenn «Passwort vergessen» mit einem einzigen Mail-Klick alles zurücksetzt. Lege vor dem Start fest, was bei verlorenem Handy gilt – und wer im Team das prüfen darf.
:::

## Was du wählen würdest

- **Interne Firmen-App:** Anmeldung über das Firmenkonto (bei Microsoft 365 über [Entra ID](#/l/login/login-beraten)). Kein eigenes Passwort.
- **App für private Kundschaft:** Google oder Microsoft **und** E-Mail-Link; Passkey als Komfort dazu.
- **Verwaltungszugang:** MFA zwingend, egal wie klein das Projekt ist.

:::berater
Die nützlichste Frage im Kundengespräch ist nicht «Welches Login wollt ihr?», sondern **«Wer sind die Leute, und was passiert, wenn jemand fremd reinkommt?»** Daraus folgt fast alles: Firmenkonto oder offene Registrierung, MFA-Pflicht, Aufwand für Wiederherstellung.
:::

:::spickzettel
- **Authentifizierung** = wer · **Autorisierung** = was, bei **jeder** Anfrage
- Passwort: lang (15+ als einziger Faktor), keine Zeichenregeln, Sperrliste, nur als **Hash**
- **OAuth** = Zugriff erlauben · **OIDC** = Login darauf, mit **ID Token**
- **SSO**: ein Konto, viele Apps, zentral sperrbar
- **Passkey**: Schlüsselpaar, an die Domain gebunden, phishing-resistent
- **MFA**: zwei verschiedene Arten; abgetippte Codes sind abfischbar
:::

:::selbstcheck 3
:::
