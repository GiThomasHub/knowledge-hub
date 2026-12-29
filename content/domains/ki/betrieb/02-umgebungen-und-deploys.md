---
title: Test und Produktion – automatisch ausliefern, mit Rückweg
level: L2
summary: Zwei Supabase-Projekte, ein GitHub-Workflow für Migrationen und Funktionen, Freigabe vor Produktion, abwärtskompatible Änderungen und was du tust, wenn ein Deploy schiefgeht.
competencies: [ki-ops-02]
volatility: hoch
last_verified: 2026-12-29
sources:
  - https://supabase.com/docs/guides/deployment/managing-environments (Test und Produktion mit GitHub Actions, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/local-development/cli/migrating-to-v3 (CLI v3, --remote und --yes, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/local-development/cli-workflows (Vorschau mit --dry-run)
  - https://supabase.com/docs/reference/cli/supabase-db-push (Datenbankpasswort in CI)
  - https://github.com/supabase/setup-cli (Action für die CLI)
  - https://supabase.com/changelog/scoped-personal-access-tokens-ga (Zugangstoken auf Projekte und Rechte einschränken, geprüft 29.12.2026)
  - https://supabase.com/pricing (zwei Gratisprojekte, geprüft 29.12.2026)
  - https://supabase.com/docs/guides/platform/manage-your-usage/branching (Preview Branches, Preis, geprüft 29.12.2026)
  - https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments (Environments und Freigaben, geprüft 29.12.2026)
  - https://docs.github.com/actions/deployment/targeting-different-environments/using-environments-for-deployment (Verfügbarkeit nach Plan)
  - https://martinfowler.com/bliki/ParallelChange.html (ausbauen, umziehen, abbauen)
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler, kundengespraech]
prompt_context: "Test- und Produktivumgebung mit zwei Supabase-Projekten, lokales Supabase mit Docker Desktop, GitHub Actions mit supabase/setup-cli, supabase link, db push --yes --remote, functions deploy --yes, Secrets SUPABASE_ACCESS_TOKEN SUPABASE_DB_PASSWORD SUPABASE_PROJECT_ID, GitHub Environments und Freigaben je nach Plan, expand and contract, Rückweg bei fehlgeschlagenem Deploy; Windows"
---

:::tldr
Jede Änderung geht denselben Weg: **lokal → Test → Produktion**, ausgeliefert von einem Workflow statt von Hand. Code holst du mit einem früheren Stand zurück, **Daten nicht**. Darum werden Schemaänderungen so gebaut, dass die alte und die neue App damit leben können.
:::

## Der Aufbau

```mermaid
flowchart LR
  L["💻 Lokal<br/>Docker Desktop"] -->|Pull Request| T["🧪 Test<br/>Supabase-Projekt 1"]
  T -->|geprüft, Merge| P["🏭 Produktion<br/>Supabase-Projekt 2"]
```

- **Zwei Projekte**, je eigene Adresse, Schlüssel, Benutzer und Secrets.
- Im Gratisplan sind zwei aktive Projekte möglich; damit ist aber auch der ganze Platz belegt. Für echte Kundendaten gehört Produktion in den Bezahlplan.
- Kostenlose Alternative zum Testprojekt: das **lokale Supabase** (`supabase start`). Es zeigt aber nicht alles, etwa Mailversand und echte Adressen.
- **Preview Branches** sind eine weitere Möglichkeit: in den Bezahlplänen eine eigene Umgebung pro Branch, ab USD 0.01344 pro Stunde, **nicht** vom Ausgabendeckel erfasst (Stand 29.12.2026). Vergessene Branches kosten weiter.

:::bildlich Theaterprobe
Lokal übst du deinen Text allein. Die **Testumgebung** ist die Hauptprobe auf der echten Bühne ohne Publikum. **Produktion** ist die Vorstellung: Dort wird nichts mehr ausprobiert.
:::

## Ausliefern mit GitHub Actions

Der Workflow liegt im Repo unter `.github/workflows/`. Er läuft, wenn sich auf `main` etwas unter `supabase/` ändert:

```yaml
name: Produktion ausliefern
on:
  push:
    branches: [main]
    paths: ["supabase/**"]
  workflow_dispatch:
concurrency: produktion        # nie zwei Deploys gleichzeitig
permissions:
  contents: read
jobs:
  deploy:
    runs-on: ubuntu-latest
    environment: produktion
    env:
      SUPABASE_ACCESS_TOKEN: ${{ secrets.SUPABASE_ACCESS_TOKEN }}
      SUPABASE_DB_PASSWORD: ${{ secrets.SUPABASE_DB_PASSWORD }}
      SUPABASE_PROJECT_ID: ${{ secrets.SUPABASE_PROJECT_ID }}
    steps:
      - uses: actions/checkout@v7
      - uses: supabase/setup-cli@v3
      - run: supabase link --project-ref "$SUPABASE_PROJECT_ID"
      - run: supabase db push --yes --remote
      - run: supabase functions deploy --yes
```

| Zeile | Warum |
|---|---|
| `--remote` | ab CLI-Version 3 zielt `db push` sonst auf die **lokale** Datenbank |
| `--yes` | ohne Bestätigung bricht ein unbeaufsichtigter Lauf ab |
| erst `db push`, dann Funktionen | neuer Code findet die neuen Spalten vor |
| `concurrency` | zwei Merges kurz nacheinander überholen sich nicht |

Hast du keine Edge Functions, entfällt die letzte Zeile. Für das Testprojekt nimmst du denselben Workflow mit anderen Secrets und anderem Auslöser, etwa beim Push auf einen Branch `develop`, wie Supabase es vorschlägt, oder von Hand. Vorher prüfen, was passieren würde:

```bash
supabase db push --dry-run --remote
```

:::gem Der Token kann weniger als du
Gib dem Zugangstoken im Workflow nur Zugriff auf die Projekte, die er ausliefert, und nur die verlangten Rechte. Und pinne fremde Actions auf eine feste Commit-Kennung statt auf `@v3`, wie bei [Secrets und Lieferkette](#/l/secure-coding/secrets-und-lieferkette) beschrieben.
:::

## Freigabe vor Produktion

GitHub kennt **Environments** mit eigenen Secrets und Freigaben durch eine Person. Was davon geht, hängt von Repo und Plan ab (Stand 29.12.2026):

| Repo | Environments und deren Secrets | Pflicht-Freigabe |
|---|---|---|
| **öffentlich** | alle Pläne | ja |
| **privat**, Gratisplan | nein | nein |
| **privat**, Pro oder Team | ja | nein, erst Enterprise |

Für ein privates Repo im Gratisplan lässt du die Zeile `environment:` weg und legst die Werte als **Repository-Secrets** ab. Als Freigabe dient dann: `push` aus dem Auslöser streichen und den Lauf unter **Actions → Run workflow** von Hand starten.

:::falle Gemergt ist nicht ausgeliefert
Ein grüner Merge sagt nichts darüber, ob der Deploy geklappt hat. Schau nach dem Merge in **Actions** nach und richte dir die Mail bei fehlgeschlagenen Läufen ein.
:::

## Änderungen ohne Bruch: erst dazu, dann weg

Eine Spalte `name` in `vorname` und `nachname` zu trennen, in **einem** Schritt, bricht jede App, die noch die alte Spalte liest. Das Muster **«expand and contract»** macht drei Schritte daraus:

1. **Ausbauen:** neue Spalten dazufügen, alte behalten. Die App schreibt in beide.
2. **Umziehen:** bestehende Daten kopieren, App auf die neuen Spalten umstellen.
3. **Abbauen:** alte Spalte erst löschen, wenn nichts sie mehr liest – in einem **späteren** Deploy.

## Wenn es schiefgeht

| Was ging schief | Rückweg |
|---|---|
| Oberfläche | den Merge rückgängig machen (`git revert`, neuer Pull Request) |
| Edge Function | früheren Stand aus Git holen und erneut deployen |
| Migration angewendet, Schema falsch | **neue** Migration, die es korrigiert; alte Dateien nicht ändern |
| Daten gelöscht oder verfälscht | nur aus dem **Backup** oder per Point-in-Time-Recovery |

:::falle Eine angewendete Migration nachträglich ändern
Die Datenbank merkt sich, welche Dateien schon liefen. Wer eine davon bearbeitet, ändert in Produktion **nichts** – lokal entsteht aber ein anderer Stand als online.
:::

:::berater
Frag nach dem **Rückweg**, bevor jemand «deployen» sagt: «Was tun wir, wenn es in zehn Minuten nicht geht?» Eine Antwort wie «Wir schauen dann» heisst, dass es keinen gibt. Riskante Änderungen nicht am Freitagabend ausliefern.
:::

:::spickzettel
- **lokal → Test → Produktion**, Workflow statt Handarbeit
- CLI v3: `db push --yes --remote`; erst Datenbank, dann Code
- Secrets: Zugangstoken, Datenbankpasswort, Projekt-ID
- Freigaben: öffentlich ja, privat im Gratisplan nein
- **Ausbauen, umziehen, abbauen**
- Code zurück per Git, **Daten nur per Backup**
:::

:::selbstcheck 3
:::
