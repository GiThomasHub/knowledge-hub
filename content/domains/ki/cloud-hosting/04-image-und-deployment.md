---
title: Vom Code zum laufenden Dienst – Image bauen, Registry, Deployment
level: L2
summary: Wie aus Code ein betriebsfertiges Container-Image wird, wie es über eine Registry auf eine Plattform wie Google Cloud Run kommt und welche Einstellungen (Port, Region, Limits, Secrets, Kontoschlüssel in CI) über Sicherheit und Kosten entscheiden.
competencies: [ki-cld-04]
volatility: hoch
last_verified: 2026-12-01
sources:
  - https://cloud.google.com/run/docs/container-contract (Port aus Umgebungsvariable PORT)
  - https://cloud.google.com/run/docs/deploying-source-code (gcloud run deploy --source)
  - https://cloud.google.com/run/pricing (Gratiskontingent, Stand 01.12.2026)
  - https://cloud.google.com/run/docs/configuring/secrets
  - https://cloud.google.com/run/docs/configuring/max-instances
  - https://cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling
  - https://github.com/google-github-actions/auth (Workload Identity Federation statt Schlüsseldatei)
  - https://docs.docker.com/build/building/best-practices/
  - https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html (geprüft 25.12.2026)
  - https://docs.astral.sh/uv/guides/integration/docker/
  - Lektionen container/grundbausteine und container/alltag-und-fehler
prompts: [mehr, beispiele, pruef-mich, finde-den-fehler]
prompt_context: "Deployment-Ablauf: Code → Dockerfile → docker build → Tag → Push in Registry (Google Artifact Registry, Amazon ECR, GitHub Container Registry, Docker Hub) → Deploy (Cloud Run, AWS ECS) → URL; Dockerfile für Betrieb: schlankes Basis-Image, .dockerignore, Abhängigkeiten zuerst für Cache, nicht als root, auf 0.0.0.0 und $PORT lauschen, keine Secrets im Image; gcloud run deploy mit --source, --region europe-west6, --max-instances, --set-secrets; Cloud Run Gratiskontingent 2 Mio. Anfragen, 180 000 vCPU-Sekunden, 360 000 GiB-Sekunden pro Monat; Scale-to-Zero; Cloud Run Jobs bis 24 Std.; CI mit GitHub Actions und Workload Identity Federation statt JSON-Schlüssel"
---

:::tldr
Der Weg in die Cloud hat fünf Stationen: **Dockerfile** schreiben → **Image bauen** → mit Versions-Tag in eine **[[Registry]]** hochladen → auf einer Plattform **deployen** → über eine **URL** erreichen. Drei Einstellungen entscheiden über Erfolg, Sicherheit und Kosten: Die App lauscht auf **`0.0.0.0` und dem Port aus `$PORT`**, **Secrets** kommen zur Laufzeit aus einem Secret Manager und nie ins Image, und eine **Obergrenze der Instanzen** schützt vor Kostenexplosionen. In CI ersetzt **Workload Identity Federation** den gefährlichen Schlüssel-Download.
:::

## Die fünf Stationen

```mermaid
flowchart LR
  C["📄 Code +<br/>Dockerfile"] -- "docker build" --> I["💿 Image<br/>meine-app:1.4.0"]
  I -- "docker push" --> R["🏬 Registry<br/>(Artifact Registry, ECR, GHCR)"]
  R -- "deploy" --> P["☁️ Plattform<br/>(Cloud Run, ECS)"]
  P --> U["🌐 https://…run.app"]
```

| Station | Werkzeug | Ergebnis |
|---|---|---|
| Bauplan | `Dockerfile`, `.dockerignore` | reproduzierbares Rezept |
| Bauen | `docker build -t meine-app:1.4.0 .` oder Cloud Build | Image |
| Ablegen | Registry: Google **Artifact Registry**, Amazon **ECR**, **GitHub Container Registry**, Docker Hub | Image mit Tag, für die Plattform abrufbar |
| Betreiben | Google **Cloud Run**, AWS ECS Fargate (mit «Express Mode»), Fly.io, Render | laufender Dienst |
| Erreichen | URL der Plattform oder eigene Domain | erreichbare App |

:::bildlich Fertiggericht statt Rezept
Das Dockerfile ist das **Rezept**, das Image das **vakuumierte Fertiggericht**, die Registry das **Kühlhaus** mit Etiketten (Tags), die Plattform die **Kantine**, die so viele Portionen aufwärmt, wie Gäste kommen – und den Herd abstellt, wenn niemand da ist.
:::

## Ein Dockerfile für den Betrieb

Beispiel für eine Python-App mit [[uv]] (Muster aus der uv-Dokumentation):

```dockerfile
FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv
WORKDIR /app

# Abhängigkeiten zuerst → Schicht bleibt im Cache, solange sich uv.lock nicht ändert
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY src ./src
RUN useradd --create-home app
USER app

# Cloud Run setzt PORT; lauschen auf 0.0.0.0, nicht 127.0.0.1
CMD ["sh", "-c", "uv run uvicorn src.main:app --host 0.0.0.0 --port ${PORT:-8080}"]
```

Dazu eine **`.dockerignore`** mit mindestens `.git`, `.env`, `.venv`, `__pycache__` – sonst landen Secrets und unnötige Dateien im Image.

:::falle Secrets im Image
`ENV OPENAI_API_KEY=…` im Dockerfile oder eine mitkopierte `.env` landen in einer **Schicht** des Images. Wer das Image aus der Registry zieht, kann sie auslesen – auch wenn eine spätere Zeile die Datei löscht. Secrets kommen **zur Laufzeit** hinein: als Verweis auf einen Secret Manager oder als Umgebungsvariable der Plattform, nie als Teil des Images.
:::

:::falle 127.0.0.1 im Container
Eine App, die auf `127.0.0.1` lauscht, ist im Container nur für sich selbst erreichbar – die Plattform meldet dann «Container failed to start and listen on the port». Lösung: `0.0.0.0` und den Port aus der Umgebungsvariable `PORT` (Lektion [Alltag und Fehler](#/l/container/alltag-und-fehler)).
:::

## Deployment auf Cloud Run

Am einfachsten direkt aus dem Quellcode – Cloud Run baut das Image selbst und legt es in die Artifact Registry:

```bash
gcloud run deploy meine-app \
  --source . \
  --region europe-west6 \
  --max-instances 3 \
  --set-secrets OPENAI_API_KEY=openai-key:latest \
  --no-allow-unauthenticated
```

`europe-west6` ist Zürich, `--max-instances` die Kostenbremse, `--set-secrets` holt den Schlüssel zur Laufzeit aus dem Secret Manager, und `--no-allow-unauthenticated` lässt nur angemeldete Aufrufer zu.

Stand 01.12.2026 laut Preisseite enthält Cloud Run pro Rechnungskonto und Monat ein **Gratiskontingent** von **2 Millionen Anfragen**, **180 000 vCPU-Sekunden** und **360 000 GiB-Sekunden** (anfragebasierte Abrechnung). Ohne Anfragen fährt der Dienst auf **null Instanzen** herunter und kostet dann nichts für Rechenzeit; der erste Aufruf danach braucht einen kurzen **Kaltstart**. Für Hintergrundarbeiten ohne HTTP gibt es **Cloud Run Jobs**, die bis zu 24 Stunden laufen können.

:::gem Tags statt latest
Deploye `meine-app:1.4.0` oder den Commit-Hash, nicht `latest`. Dann ist klar, welche Version läuft, und ein Rückweg auf die vorherige Version ist ein einziger Befehl. `latest` heisst nur «zuletzt so benannt» – nicht «die richtige Version».
:::

## Automatisch aus GitHub deployen

In einem GitHub-Actions-Workflow muss sich die Pipeline bei Google Cloud anmelden. Die alte Methode – einen **JSON-Schlüssel** eines Dienstkontos als GitHub-Secret ablegen – erzeugt einen langlebigen Schlüssel, der gestohlen werden kann. Empfohlen ist **Workload Identity Federation**: GitHub weist sich mit einem kurzlebigen Token aus, Google tauscht es gegen eine zeitlich begrenzte Berechtigung. Kein dauerhafter Schlüssel, nichts zum Rotieren. Bei AWS heisst das Gegenstück **OIDC-Rolle für GitHub Actions**.

## Dasselbe bei AWS

| Schritt | Google Cloud | AWS |
|---|---|---|
| Registry | Artifact Registry | Elastic Container Registry (ECR) |
| Container betreiben | Cloud Run | ECS mit Fargate (Express Mode) |
| Funktion | Cloud Run functions | Lambda (auch mit Container-Image) |
| Secrets | Secret Manager | Secrets Manager / Parameter Store |
| Region Schweiz | `europe-west6` (Zürich) | `eu-central-2` (Zürich) |

AWS **App Runner** nimmt seit dem 30.04.2026 keine neuen Kunden mehr auf; AWS empfiehlt stattdessen **ECS Express Mode**.

:::berater Im Kundengespräch
«Die App läuft bei mir lokal – wie lange dauert es, bis sie online ist?» Mit Container und Cloud Run oft unter einer Stunde. Die eigentliche Arbeit liegt danach: Wer darf sie aufrufen? Wo liegen die Secrets? Was kostet sie bei zehnfacher Last? Wer merkt, wenn sie ausfällt? Diese vier Fragen gehören in jede Offerte für ein Deployment.
:::

:::spickzettel
- **Dockerfile → build → Tag → Registry → Deploy → URL**
- Dockerfile: schlankes Basis-Image, **Abhängigkeiten zuerst**, **nicht root**, `.dockerignore` mit `.env`
- Lauschen auf **`0.0.0.0`** und **`$PORT`**
- **Secrets zur Laufzeit** (Secret Manager), nie im Image
- Cloud Run: `--source`, `--region europe-west6`, **`--max-instances`**, `--set-secrets`, Zugriff einschränken
- Gratiskontingent Cloud Run (Stand 01.12.2026): **2 Mio. Anfragen, 180 000 vCPU-s, 360 000 GiB-s/Monat**; Scale-to-Zero, Kaltstart
- **Versions-Tags** statt `latest`
- CI: **Workload Identity Federation** (Google) bzw. **OIDC-Rolle** (AWS) statt JSON-Schlüssel
:::

:::selbstcheck 3
