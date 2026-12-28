---
title: GitHub-Token – fine-grained, minimal und richtig gepflegt
level: L2
summary: Was ein Personal Access Token ist, welche Berechtigung wofür nötig ist (Metadata, Contents, Pull requests, Actions), warum Contents-Schreibrecht auch Mergen heisst und wann du einen Token bearbeitest, erneuerst oder sperrst.
competencies: [ki-git-06]
volatility: mittel
last_verified: 2026-12-28
sources:
  - https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens (Arten, Grenzen, Ablauf; geprüft 28.12.2026)
  - https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens
  - https://docs.github.com/en/rest/actions/workflow-runs (Actions lesen und schreiben, geprüft 28.12.2026)
  - https://docs.github.com/en/rest/pulls/pulls (PR lesen, erstellen, mergen; geprüft 28.12.2026)
  - https://docs.github.com/en/rest/repos/contents (Contents und Workflows)
  - https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api (404, X-Accepted-GitHub-Permissions)
  - https://github.com/doleksy/podman4ai/issues/62 (Praxisbericht vom 06.11.2026, Berechtigung bearbeiten ohne neuen Wert)
prompts: [mehr, einfach, beispiele, pruef-mich, finde-den-fehler]
prompt_context: "GitHub Personal Access Token: fine-grained vs. classic, Resource owner, Repository access, Berechtigungen Metadata read, Contents read/write, Pull requests read/write, Actions read für CI-Status, Workflows; Mergen braucht Contents write; Ablauf 30 Tage Standard, 1 bis 366 Tage oder ohne; Edit vs. Regenerate vs. Delete; 403 und 404 bei fehlenden Rechten, Header X-Accepted-GitHub-Permissions; Ablage auf dem Server, nie im Frontend; Beispiel Todo-App mit GitHub-Abgleich"
---

:::tldr
Ein **Personal Access Token** ist ein Ausweis, mit dem ein Programm **in deinem Namen** bei GitHub anfragt. Nimm einen **fine-grained** Token: Er gilt nur für ausgewählte Repos und nur für einzeln erlaubte Berechtigungen. Fehlt einer App eine Berechtigung, **bearbeitest** du den Token. **Regenerate** brauchst du nur, wenn der Token abläuft oder jemand ihn gesehen hat – danach musst du den neuen Wert überall eintragen.
:::

## Wozu ein Token?

Wenn du im Browser auf GitHub arbeitest, bist du mit Passwort und zweitem Faktor angemeldet. Ein Skript, eine App oder ein KI-Agent kann das nicht. Dafür gibt es den Token: eine lange Zeichenfolge, die bei jeder Anfrage mitgeschickt wird. **Wer sie hat, darf alles, was der Token darf** – ohne Passwort und ohne zweiten Faktor. GitHub schreibt darum, man solle Tokens wie Passwörter behandeln.

:::bildlich Schlüssel für die Reinigungskraft
Ein **klassischer Token** ist dein kompletter Schlüsselbund: Haus, Auto, Büro. Ein **fine-grained Token** ist ein Schlüssel, der nur die Haustür öffnet (dieses Repo), nur werktags gilt (Ablaufdatum) und nicht in den Tresor passt (Berechtigung). Soll die Person neu auch den Keller putzen, erweiterst du die Berechtigung des Schlüssels. Das Schloss **auszuwechseln** ist erst nötig, wenn der Schlüssel verloren ging – und dann brauchen alle einen neuen.
:::

## Fine-grained oder classic?

| | **Fine-grained** (`github_pat_…`) | **Classic** |
|---|---|---|
| Repos | ausgewählte eines Besitzers | **alle**, auf die du Zugriff hast |
| Rechte | einzeln, je lesen oder schreiben | grobe Bereiche wie `repo` |
| Organisation | kann eine Freigabe verlangen | weniger Kontrolle |
| Empfehlung von GitHub | wenn immer möglich | nur, wo fine-grained nicht reicht |

Grenzen fine-grained (Stand 28.12.2026): höchstens 50 Tokens pro Person, ein Token gilt nur für **einen** Besitzer, und einige Schnittstellen fehlen, darunter Packages und die **Checks API**. Lesezugriff auf **öffentliche** Repos ist immer dabei.

## Welche Berechtigung wofür?

Beispiel: Eine Todo-App zeigt deine Repos, macht aus offenen Pull Requests Todos, prüft den Aufbau der Repos und legt eine `todo.md` per Draft-PR ab.

| Berechtigung | Lesen erlaubt | Schreiben erlaubt zusätzlich | Braucht die App |
|---|---|---|---|
| **Metadata** | Repo finden, Grunddaten | – (nur lesen) | lesen |
| **Contents** | Dateien, Branches, Commits | committen, pushen, **PR mergen** | schreiben (für `todo.md`) |
| **Pull requests** | PRs auflisten | PR erstellen und ändern | schreiben (Draft-PR) |
| **Actions** | Workflow-Läufe, Ergebnis, Logs | neu starten, abbrechen, löschen | **nur lesen** (CI grün oder rot) |
| **Workflows** | – | Dateien in `.github/workflows/` ändern | nein |

**So gehst du vor:** pro Funktion der App fragen «Was muss sie lesen, was ändern?», nur das ankreuzen und im Zweifel mit **lesen** beginnen. Eine fehlende Berechtigung fällt sofort auf, eine überflüssige erst nach dem Vorfall ([[Least Privilege]]).

:::falle «Der Agent darf nur Draft-PRs machen»
Mit dem Token allein stimmt das nicht. Laut GitHub braucht das **Mergen** die Berechtigung **Contents: schreiben** – dieselbe, die ein Agent braucht, um seinen Branch zu pushen. Ein Token, der einen Draft-PR vorbereiten kann, kann also auch mergen und direkt auf `main` schreiben. Verhindern kann das nur ein **[[Ruleset]]** auf GitHub (Lektion [Repo absichern](#/l/git-github/repo-absichern-und-agenten)).
:::

## Token erstellen

1. GitHub: **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**.
2. **Name** nach Zweck, z. B. «Todo-App Abgleich». Ein Token pro Anwendung – dann kannst du einen einzelnen sperren.
3. **Expiration:** Vorgabe 30 Tage, möglich sind 1 bis 366 Tage oder unbegrenzt. Mit Ablaufdatum gleich eine Erinnerung setzen.
4. **Resource owner** und **Repository access:** nur die nötigen Repos.
5. **Permissions** gemäss Tabelle, dann **Generate token**. Der Wert erscheint **nur einmal**.
6. Direkt am Ziel eintragen: auf dem **Server** (Secret der Funktion, Secret Manager) oder in einer nicht eingecheckten `.env`. Nie ins Frontend, ins Repo, in ein Ticket oder in einen Chat.

## Bearbeiten, erneuern oder löschen?

| Situation | Aktion | Was passiert |
|---|---|---|
| App braucht ein Recht mehr oder weniger | **Edit** → Permissions → **Update** | Rechte ändern sich, der Wert bleibt (siehe Hinweis) |
| Token läuft bald ab | **Regenerate** | **neuer Wert** – überall eintragen, wo der alte steht |
| Token in Chat, Log oder Repo gelandet | sofort **Regenerate** oder **Delete** | der alte Wert ist wertlos |
| App wird nicht mehr genutzt | **Delete** | Zugriff ist weg |

Hinweis: Dass der Wert beim Bearbeiten gleich bleibt, ist in der Praxis bestätigt (Bericht vom 06.11.2026), steht aber nicht ausdrücklich in der GitHub-Doku. Funktioniert die App nach dem Bearbeiten nicht mehr, trage den Token neu ein. Tokens, die ein Jahr lang unbenutzt sind, entfernt GitHub automatisch.

## Wenn es nicht klappt

| Antwort | Wahrscheinliche Ursache |
|---|---|
| **401** | Token falsch kopiert, abgelaufen oder gelöscht |
| **403** | Token gültig, aber die Berechtigung fehlt – oder das Anfragelimit ist erreicht |
| **404** bei einem Repo, das es gibt | privates Repo ist beim Token **nicht ausgewählt**. GitHub antwortet so, um die Existenz nicht zu verraten |
| Nur öffentliche Repos sichtbar | unter Repository access fehlen die privaten |

:::gem GitHub sagt dir, was fehlt
Jede Antwort der REST-API kann den Header **`X-Accepted-GitHub-Permissions`** enthalten, z. B. `actions=read`. Er nennt die Berechtigung, die der Aufruf braucht. Das ist schneller als Raten und verhindert, dass man «zur Sicherheit» alles auf Schreiben stellt.
:::

Brauchst du überhaupt einen Token? In **GitHub Actions** meist nicht, dort gibt es den automatischen `GITHUB_TOKEN`. Für **Git auf deinem PC** ist `gh auth login` einfacher (Lektion [Einrichten unter WSL](#/l/git-github/einrichten-wsl)). Für eine Anwendung, die viele Personen nutzen, ist eine **GitHub App** die bessere Wahl, weil sie nicht an einer einzelnen Person hängt.

:::berater Im Kundengespräch
Die Standardfrage bei jeder Integration: «Welcher Token steckt dahinter, wem gehört er, was darf er und wann läuft er ab?» Meist ist es ein unbegrenzter klassischer Token einer Person, die nicht mehr im Unternehmen ist. Typischer Einwand: «Mit Vollzugriff funktioniert es wenigstens.» – Ja, auch für den Angreifer. Der Aufwand für fünf richtige Häkchen ist einmalig zehn Minuten.
:::

:::spickzettel
- Token = Ausweis **in deinem Namen**; wie ein Passwort behandeln
- **Fine-grained**: ausgewählte Repos, einzelne Rechte, Ablaufdatum; **ein Token pro Anwendung**
- **Metadata** lesen (immer) · **Contents** Dateien · **Pull requests** PRs · **Actions** lesen = CI-Status
- **Contents: schreiben** = pushen **und mergen** → `main` mit Ruleset schützen
- Recht fehlt → **Edit** · läuft ab oder geleakt → **Regenerate** und neuen Wert eintragen · nicht mehr nötig → **Delete**
- **403** = Recht fehlt · **404** = privates Repo nicht ausgewählt · Header `X-Accepted-GitHub-Permissions`
- Ablage auf dem **Server**, nie im Frontend oder Repo
:::

:::selbstcheck 3
