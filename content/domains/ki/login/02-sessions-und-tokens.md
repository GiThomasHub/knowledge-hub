---
title: Sessions und Tokens – angemeldet bleiben, ohne die Tür offen zu lassen
level: L2
summary: Was nach dem Login passiert, was im JWT steht, wo Tokens liegen, wie XSS, CSRF und CORS zusammenhängen und warum Rücksprung-Adressen und Mailversand oft den Livegang stoppen.
competencies: [ki-auth-02]
volatility: hoch
last_verified: 2026-12-29
sources:
  - https://supabase.com/docs/guides/auth/sessions (Access und Refresh Token, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/auth/signout (Token bleibt bis Ablauf gültig, geprüft 29.12.2026)
  - https://www.rfc-editor.org/rfc/rfc7519.txt (Aufbau und Signatur eines JWT)
  - https://supabase.com/docs/guides/auth/server-side/advanced-guide (localStorage, Cookies, HttpOnly, PKCE, geprüft 29.12.2026)
  - https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html (localStorage)
  - https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html (Cookie-Attribute)
  - https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html (CSRF)
  - https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html (CSP als zweite Verteidigungslinie)
  - https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS (CORS)
  - https://www.rfc-editor.org/info/rfc9700/ (Code-Flow statt Implicit Flow)
  - https://supabase.com/docs/guides/auth/redirect-urls (Rücksprung-Adressen, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/auth/auth-smtp (eigener Mailversand, Limiten, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/auth/auth-email-templates (Mail-Scanner verbrauchen Links, geprüft 29.12.2026)
  - https://supabase.com/changelog (Vorlagen im Gratisplan seit 03.06.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Sessions und Tokens mit Supabase Auth: Access Token als JWT (5 Minuten bis 1 Stunde), Refresh Token einmal verwendbar, Token nach Abmelden bis Ablauf gültig; JWT signiert, nicht verschlüsselt; supabase-js speichert standardmässig im localStorage, bei SSR in Cookies; XSS, CSRF, SameSite, CORS; PKCE; Site URL und Redirect URLs; eigener SMTP-Versand (Standard 2 Mails pro Stunde nur an Teammitglieder), SPF DKIM DMARC, Mail-Scanner; Windows"
---

:::tldr
Nach dem Login bekommt der Browser einen **kurzlebigen Ausweis** (Access Token) und einen **Verlängerungsschein** ([[Refresh Token]]). Wer diese beiden stiehlt, **ist** die Person – ohne Passwort. Darum zählt, wo sie liegen und ob fremdes Skript in deiner Seite laufen kann. Und bevor echte Leute sich anmelden: Rücksprung-Adresse und Mailversand einrichten.
:::

## Was nach dem Login passiert

Eine [[Session]] ist die Zeit, in der du angemeldet bist. Bei Supabase besteht sie aus zwei Teilen (Stand 29.12.2026):

| Teil | Was es ist | Lebensdauer |
|---|---|---|
| **Access Token** | ein [[JWT]], geht mit jeder Anfrage mit | kurz, üblich 5 Minuten bis 1 Stunde |
| **Refresh Token** | zufällige Zeichenfolge, holt ein neues Paar | läuft nicht ab, aber **nur einmal verwendbar** |

Die Bibliothek erneuert das Paar von selbst. Standardmässig bleibt eine Session bestehen, bis man sich abmeldet; zeitliche Grenzen lassen sich erst ab dem Pro-Plan einstellen.

:::bildlich Skipass und Depotkarte
Das Access Token ist der **Tagespass**: Die Liftschranke prüft ihn, ohne an der Kasse nachzufragen, und am Abend verfällt er. Das Refresh Token ist die **Depotkarte**, mit der du an der Kasse einen neuen holst – und dabei eine neue Depotkarte bekommst. Die alte ist wertlos.
:::

## Was in einem JWT steht

Ein JWT hat drei Teile: Kopf, Inhalt und **Signatur**. Die Signatur beweist, dass der Inhalt vom Aussteller stammt und nicht verändert wurde.

:::falle Signiert ist nicht verschlüsselt
Den Inhalt eines üblichen JWT kann **jeder lesen**, der ihn in die Hände bekommt. Keine Geheimnisse, keine heiklen Personendaten hineinschreiben.
:::

Weil ein Server das Token allein anhand der Signatur prüfen kann, muss er nicht jedes Mal nachfragen. Die Kehrseite: **Abmelden oder Sperren wirkt nicht sofort.** Das Refresh Token wird widerrufen, das Access Token gilt aber bis zu seinem Ablauf weiter. Bei heiklen Daten wählst du darum eine kurze Laufzeit.

## Wo der Ausweis liegt

| Ort | Kann JavaScript lesen? | Geht automatisch mit? | Hauptrisiko |
|---|---|---|---|
| **localStorage** (Standard von `supabase-js`) | ja | nein | [[Cross-Site Scripting]] liest die Tokens aus |
| **Cookie** ohne `HttpOnly` (üblich bei `@supabase/ssr`) | ja | ja | XSS **und** [[CSRF]] bedenken |
| **Cookie** mit `HttpOnly`, `Secure`, `SameSite` | nein | ja | CSRF; braucht einen Server, der die Session führt |

- **XSS:** Fremdes Skript läuft in **deiner** Seite, etwa weil du Benutzereingaben ungefiltert als HTML ausgibst. Es darf alles, was dein Skript darf.
- **CSRF:** Eine **fremde** Seite löst eine Anfrage an deine App aus, und der Browser hängt das Cookie an. Gegenmittel: `SameSite=Lax` oder `Strict` und ein Anti-CSRF-Token. Sendet dein Code das Token selbst im `Authorization`-Header, hängt der Browser nichts automatisch an.

`HttpOnly` klingt nach der klaren Antwort, passt aber nicht zu jeder Architektur: Laut Supabase braucht die Browser-Seite bei deren Cookie-Variante Zugriff auf das Refresh Token. Umso wichtiger ist dort, **XSS zu verhindern**: Eingaben nie als HTML einfügen, wenig Fremdskripte laden, eine Content Security Policy setzen.

## CORS: oft falsch verstanden

**[[CORS]]** regelt, welche **anderen Herkünfte** (Domain, Protokoll oder Port) im Browser die Antwort deines Servers lesen dürfen. Die Fehlermeldung in der Konsole heisst meist: Dein Server erlaubt die Adresse deiner Oberfläche nicht.

CORS schützt **nicht** deinen Server. Wer die Anfrage mit einem Skript oder `curl` schickt, ist davon nicht betroffen. Die Prüfung, wer was darf, bleibt Aufgabe des Servers bzw. der [Zugriffsregeln](#/l/login/zugriffsrechte-bauen). Wie du CORS in einer Funktion setzt, steht bei [Edge Functions](#/l/cloud-hosting/edge-functions-deployen).

## Anmeldung über Weiterleitung: PKCE und Rücksprung

Bei der Anmeldung über einen Anbieter kommt der Browser zu deiner App zurück. Moderne Apps nutzen dafür den **Code-Flow mit [[PKCE]]**: Zurück kommt nur ein Code, der sich allein mit einem Geheimnis einlösen lässt, das die startende App erzeugt hat. Der ältere «Implicit Flow», bei dem das Token direkt in der Adresse steht, soll laut den OAuth-Sicherheitsregeln nicht mehr verwendet werden.

**Wohin** zurückgesprungen werden darf, steht bei Supabase unter **Authentication → URL Configuration**:

- **Site URL** steht anfangs auf `http://localhost:3000`. Vor dem Livegang auf die echte Adresse ändern.
- **Redirect URLs** ist die Erlaubnisliste. Für die Produktion die **genaue** Adresse eintragen; Platzhalter (`**`) nur für lokale Entwicklung und Vorschauen.

:::falle Login funktioniert nur auf deinem Laptop
Nach dem Livegang führt der Link aus der Mail auf `localhost`. Ursache: Die Site URL wurde nie geändert.
:::

## E-Mails: der häufigste Stolperstein

Bestätigungen, Links und Passwort-Zurücksetzen brauchen Mailversand. Der eingebaute Versand von Supabase ist nur zum Ausprobieren gedacht (Stand 29.12.2026):

- er sendet **nur an Adressen deines Projektteams**,
- höchstens **2 Mails pro Stunde**,
- neue Gratisprojekte können damit seit dem 03.06.2026 die Vorlagen nicht anpassen.

Vor dem ersten echten Benutzer richtest du darum einen **eigenen SMTP-Versand** ein. Danach gilt zunächst eine Grenze von 30 Mails pro Stunde, die du unter **Rate Limits** anpasst. Beim Mail-Anbieter **SPF, DKIM und DMARC** einrichten, sonst landet vieles im Spam. Gegen Bots, die fremde Adressen registrieren, hilft ein CAPTCHA.

:::gem Der Mail-Scanner klickt zuerst
Sicherheitsfilter wie **Safe Links** von Microsoft Defender öffnen Links in eingehenden Mails. Ein Einmal-Link ist dann schon verbraucht, und die Person sieht «Token has expired or is invalid» – typisch bei Firmenkunden. Abhilfe: einen **Code** zum Abtippen senden oder den Link auf eine Seite führen, die erst nach Klick auf einen Knopf bestätigt.
:::

## Kurzer Test vor dem Livegang (Windows)

1. In Edge `F12` öffnen, Reiter **Anwendung**: Wo liegen die Tokens?
2. Abmelden und prüfen, dass sie verschwinden.
3. Mit einer Adresse **ausserhalb** deines Teams registrieren.
4. Den Link auf einem **anderen Gerät** öffnen.

:::berater
«Meine Leute bekommen die Mail nicht» ist fast nie ein Fehler im Code. Frage zuerst nach Versandweg, Absender-Domain und Firmen-Mailfilter. Halte im Angebot fest, **wem die Absender-Domain gehört** und wer die DNS-Einträge setzt.
:::

:::spickzettel
- Session = **Access Token** (kurz, JWT) + **Refresh Token** (einmal verwendbar)
- JWT ist **signiert, nicht verschlüsselt**; nach Abmelden bis Ablauf gültig
- localStorage: XSS liest mit · Cookies: an **CSRF** denken (`SameSite`)
- **CORS** ist eine Browser-Regel, **keine** Zugriffskontrolle
- Code-Flow mit **PKCE**; Site URL und Redirect URLs prüfen
- Eigener **SMTP** vor dem Livegang; SPF, DKIM, DMARC
:::

:::selbstcheck 3
:::
