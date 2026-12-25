---
title: Livegang – eigene Domain, DNS, HTTPS und Pflichten in der Schweiz
level: L2
summary: Wie du eine eigene Domain mit dem Hosting verbindest, ohne die E-Mail zu zerstören, HTTPS sicherstellst und vor dem Livegang Impressum, Datenschutz, Backup und Überwachung prüfst.
competencies: [ki-cld-08]
volatility: mittel
last_verified: 2026-12-25
sources:
  - https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site (DNS-Werte, geprüft 25.12.2026)
  - https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages
  - https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https
  - https://www.cloudflare.com/learning/dns/dns-records/ (Record-Typen)
  - https://order.cyon.ch/order/public/ (Domainpreis, geprüft 25.12.2026)
  - https://www.seco.admin.ch/de/onlinehandel (Art. 3 Abs. 1 Bst. s UWG)
  - https://www.fedlex.admin.ch/eli/cc/2022/491/de (DSG Art. 19)
  - https://www.edoeb.admin.ch/dam/de/sd-web/ByXs53ExpIEy/20260327%20Merkblatt%20Cookies_DE.pdf (EDÖB-Merkblatt Cookies, 27.03.2026)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Website-Livegang: Domain beim Registrar, DNS-Records A, AAAA, CNAME, MX, TXT; GitHub Pages mit eigener Domain (A-Records 185.199.108.153 bis 185.199.111.153, www als CNAME auf benutzer.github.io, Domain verifizieren, Enforce HTTPS, bis 24 Stunden); Windows-Prüfung mit Resolve-DnsName; MX-Einträge beim Umzug nicht löschen; Schweiz: Impressum nach Art. 3 Abs. 1 Bst. s UWG, Informationspflicht Art. 19 DSG, Cookies Art. 45c FMG; Backup, Monitoring, Kostenbremse, Test am Smartphone"
---

:::tldr
«Online» heisst noch nicht «fertig». Zum Livegang gehören eine **Domain**, passende **[[DNS]]-Einträge**, **HTTPS** und in der Schweiz je nach Seite **Impressum**, **Datenschutzerklärung** und ein korrekter Umgang mit **Cookies**. Die häufigste teure Panne: Beim Umstellen der Website werden die **Mail-Einträge** mitgelöscht.
:::

## Domain und DNS

Die **Domain** (z. B. `meinverein.ch`) mietest du jährlich bei einem Registrar. Bei cyon kosten Domains ab CHF 14.90 pro Jahr (Stand 25.12.2026). Das **DNS** ist das Verzeichnis, das sagt, wohin die Domain zeigt:

| Record | Zweck |
|---|---|
| **A** | Name → IPv4-Adresse |
| **AAAA** | Name → IPv6-Adresse |
| **CNAME** | Name → anderer Name (Alias), typisch für `www` |
| **MX** | wohin E-Mails zugestellt werden |
| **TXT** | Text, etwa zum Nachweis, dass dir die Domain gehört |

:::bildlich Schild, Wegweiser und Briefkasten
Die Domain ist dein **Firmenschild**, das DNS der **Wegweiser** am Bahnhof. A- und CNAME-Records zeigen Besuchern den Weg zum Laden, der MX-Record zeigt der Post den Weg zum **Briefkasten**. Wer den Wegweiser neu beschriftet, darf den Briefkasten nicht vergessen.
:::

## Beispiel: GitHub Pages mit eigener Domain (Windows)

1. Domain in den Einstellungen deines GitHub-Kontos unter **Pages** **verifizieren** (TXT-Record). Das verhindert, dass jemand anderes sie auf Pages übernimmt.
2. Im Repo unter **Settings → Pages → Custom domain** `meinverein.ch` eintragen.
3. Beim DNS-Anbieter vier **A-Records** für die Hauptdomain setzen: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`.
4. Für `www` einen **CNAME** auf `<benutzer>.github.io` setzen (ohne Repo-Namen).
5. In PowerShell prüfen:

```powershell
Resolve-DnsName meinverein.ch -Type A
Resolve-DnsName www.meinverein.ch -Type CNAME
```

6. **Enforce HTTPS** aktivieren.

DNS-Änderungen können laut GitHub bis zu **24 Stunden** brauchen. Plane den Livegang darum nicht eine Stunde vor dem Termin.

```mermaid
flowchart LR
  B["👤 Browser"] -- "Wo ist meinverein.ch?" --> D["📇 DNS"]
  D -- "A-Record oder CNAME" --> B
  B -- "HTTPS" --> H["🌐 Hosting"]
  M["✉️ Absender"] -- "MX-Record" --> P["📬 Mailserver"]
```

:::falle Website umgezogen, E-Mail tot
Beim Wechsel des Hostings werden alle DNS-Einträge «aufgeräumt» oder die Nameserver umgestellt – und die **MX-Records** fehlen. Vorher die ganze DNS-Zone notieren und nur die Einträge ändern, die zur Website gehören. Achtung: Zeigt der MX-Record auf die Hauptdomain selbst, hängt die Post auch an deren A-Record – dann zuerst der Mail einen eigenen Namen geben.
:::

:::gem TTL vorher senken
Jeder DNS-Eintrag hat eine **TTL** (Gültigkeit im Zwischenspeicher). Senke sie einen Tag vor dem Umzug, z. B. auf 300 Sekunden. Dann wirkt die Umstellung – und ein allfälliges Zurückstellen – viel schneller.
:::

## HTTPS

**HTTPS** verschlüsselt die Verbindung und belegt, dass der Server zur Domain gehört. GitHub Pages unterstützt es auch mit eigener Domain; viele andere Anbieter stellen das Zertifikat ebenfalls automatisch aus. Selbst kümmern musst du dich vor allem auf einem **eigenen Server**: Zertifikat einrichten, automatische Erneuerung prüfen und HTTP auf HTTPS umleiten.

## Pflichten in der Schweiz

Das ist eine Orientierung, **keine Rechtsberatung** (Stand 25.12.2026).

| Thema | Wann | Was |
|---|---|---|
| **Impressum** (Art. 3 Abs. 1 Bst. s UWG) | du bietest Waren, Werke oder Leistungen elektronisch an | Identität, Kontaktadresse, gültige E-Mail-Adresse |
| **Bestellablauf** (gleiche Norm) | Online-Shop | Schritte zum Vertrag erklären, Eingabefehler korrigierbar machen, Bestellung sofort per E-Mail bestätigen |
| **Datenschutzerklärung** (Art. 19 DSG) | du beschaffst Personendaten (Formular, Login, Statistik, Server-Logs) | mindestens Verantwortliche mit Kontakt, Zweck, Empfänger; bei Bekanntgabe ins Ausland auch der Staat |
| **Cookies** (Art. 45c FMG) | du speicherst oder liest Daten auf dem Gerät | informieren und Ablehnen ermöglichen |

Zu den Cookies sagt das Merkblatt des EDÖB: Für nicht notwendige Cookies genügen grundsätzlich Information und Widerspruchsmöglichkeit; **vorgängige ausdrückliche Einwilligung** braucht es bei unerwarteter oder risikoreicher Bearbeitung und bei besonders schützenswerten Daten. Richtet sich die Seite auch an Personen in der EU, können zusätzlich strengere EU-Regeln gelten.

:::gem Weniger sammeln, weniger erklären
Keine Tracking-Dienste, keine eingebetteten Fremdinhalte und Schriften vom eigenen Server: Damit fliessen weniger Daten an Dritte, die Datenschutzerklärung wird kürzer und oft erübrigt sich die Frage nach dem Cookie-Banner.
:::

## Checkliste vor dem Livegang

- Domain gehört der **richtigen Person oder Organisation** (nicht privat dem Praktikanten), Verlängerung automatisch
- **HTTPS** erzwungen, `www` und ohne `www` führen ans Ziel
- E-Mail funktioniert nach der DNS-Umstellung noch
- Am **Smartphone** und im Desktop-Browser getestet, Formulare wirklich abgeschickt
- **Keine Secrets** im Frontend oder im Repo
- Impressum, Datenschutzerklärung, Cookies geprüft
- **Backup** eingerichtet und einmal zurückgespielt
- **Überwachung**: jemand erfährt, wenn die Seite ausfällt
- **Kostenbremse** bei nutzungsbasierten Diensten
- Zugänge dokumentiert, Mehr-Faktor-Anmeldung aktiv

:::berater Im Kundengespräch
Die Frage «Wem gehört die Domain, und wer kommt ans DNS?» zuerst stellen. Oft liegt beides bei einer früheren Agentur oder einer Privatperson – dann ist das die erste Aufgabe, noch vor der Wahl des Hostings. Typischer Einwand: «Ein Impressum braucht doch niemand.» Antwort: Wer elektronisch etwas anbietet, braucht die Angaben, und für alle anderen schaffen sie Vertrauen.
:::

:::spickzettel
- Domain jährlich beim Registrar; DNS: **A, AAAA, CNAME, MX, TXT**
- GitHub Pages: 4 **A-Records**, `www` als **CNAME**, Domain **verifizieren**, **Enforce HTTPS**, bis **24 h**
- Windows: `Resolve-DnsName`
- Beim Umzug **MX nicht anfassen**, TTL vorher senken
- Schweiz: **Impressum** (UWG), **Datenschutzerklärung** (DSG Art. 19), **Cookies** (FMG Art. 45c)
- Vor dem Start: Smartphone, Secrets, Backup, Überwachung, Kostenbremse, MFA
:::

:::selbstcheck 3
