---
title: AWS und Google Cloud – Grundbausteine und ein sicherer Start
level: L3
summary: Wie AWS und Google Cloud aufgebaut sind (Konto, Projekt, Region, IAM), welche Dienste einander entsprechen, was neue Konten gratis erhalten und welche zehn Schritte ein Cloud-Projekt von Anfang an sicher und kostenkontrolliert machen.
competencies: [ki-cld-06]
volatility: hoch
last_verified: 2026-12-01
sources:
  - https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/free-tier.html (Free Tier ab 15.07.2025, geprüft 01.12.2026)
  - https://aws.amazon.com/about-aws/whats-new/2025/07/aws-free-tier-credits-month-free-plan
  - https://aws.amazon.com/blogs/aws/a-new-aws-region-opens-in-switzerland/ (Region Zürich eu-central-2)
  - https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html
  - https://cloud.google.com/free (Gratisguthaben für Neukunden)
  - https://docs.aws.amazon.com/apprunner/latest/dg/apprunner-availability-change.html (geprüft 25.12.2026)
  - https://cloud.google.com/run/pricing (Region Zürich europe-west6, Gratiskontingent)
  - https://cloud.google.com/billing/docs/how-to/budgets (Budget-Alarme begrenzen Ausgaben nicht automatisch)
  - https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps (Spend-Cap-Budgets pausieren ausgewählte Dienste, geprüft 01.12.2026)
  - https://cloud.google.com/iam/docs/using-iam-securely
  - Lektion ai-security/llmjacking
prompts: [mehr, beispiele, pruef-mich, kundengespraech]
prompt_context: "AWS vs. Google Cloud: Konto/Organisation vs. Projekt/Organisation, Regionen (AWS eu-central-2 Zürich, Google europe-west6 Zürich), IAM mit Rollen und Least Privilege, Dienstentsprechungen (EC2/Compute Engine, Lambda/Cloud Run functions, ECS Fargate/Cloud Run, S3/Cloud Storage, RDS/Cloud SQL, DynamoDB/Firestore, Secrets Manager/Secret Manager, EventBridge Scheduler/Cloud Scheduler, SQS/Pub/Sub, Bedrock/Vertex AI, CloudWatch/Cloud Monitoring); Gratis: AWS neue Konten ab 15.07.2025 USD 100 Guthaben plus bis USD 100 durch Aktivitäten, Lambda 1 Mio. Anfragen/Monat dauerhaft gratis; Google Cloud USD 300 Neukundenguthaben, Cloud Run 2 Mio. Anfragen; Budget-Alarm stoppt nicht; Startcheckliste: Root/MFA, kein Root im Alltag, SSO, Budget, Region, keine Langzeitschlüssel, OIDC für CI, Secret Manager, Protokollierung"
---

:::tldr
AWS und Google Cloud folgen demselben Muster: Ein **Konto** bzw. **Projekt** bündelt Ressourcen und Rechnung, jede Ressource liegt in einer **Region** (beide haben eine in **Zürich**), und **IAM** regelt, wer was darf. Fast jeder Dienst hat beim anderen Anbieter ein Gegenstück. Für einen sicheren Start zählen zehn Schritte – die wichtigsten: **MFA**, **kein Root-Konto im Alltag**, **Budget-Alarm** (der aber **nicht** stoppt), **Region festlegen**, **minimale Rechte** und **keine langlebigen Zugangsschlüssel**.
:::

## Wie die Anbieter aufgebaut sind

| Konzept | AWS | Google Cloud |
|---|---|---|
| Abrechnungs- und Isolationseinheit | **Account** (mehrere Accounts in einer Organization) | **Projekt** (mehrere Projekte in einer Organisation, verbunden mit einem Rechnungskonto) |
| Rechte | **IAM**: Benutzer, Rollen, Policies (JSON) | **IAM**: Prinzipale, Rollen, Bindungen |
| Standort | **Region** (z. B. `eu-central-2` Zürich) mit Availability Zones | **Region** (z. B. `europe-west6` Zürich) mit Zonen |
| Bedienung | Konsole, `aws` CLI, CloudFormation/CDK, Terraform | Konsole, `gcloud` CLI, Terraform |

:::bildlich Mietliegenschaft mit Badge-System
Das **Konto bzw. Projekt** ist eine gemietete **Liegenschaft** mit eigener Stromrechnung. Die **Region** ist die **Stadt**, in der sie steht. **IAM** ist das **Badge-System**: Jede Person und jedes Programm bekommt einen Badge, der genau die nötigen Türen öffnet. Das **Root-Konto** ist der Generalschlüssel des Eigentümers – der gehört in den Tresor, nicht an den Schlüsselbund.
:::

## Was einander entspricht

| Aufgabe | AWS | Google Cloud |
|---|---|---|
| Virtuelle Maschine | EC2 | Compute Engine |
| Funktion (Serverless) | Lambda | Cloud Run functions |
| Container ohne Server | ECS mit Fargate (Express Mode); App Runner nur noch für Bestandeskunden | Cloud Run |
| Objektspeicher (Dateien) | S3 | Cloud Storage |
| Relationale Datenbank | RDS, Aurora | Cloud SQL, AlloyDB |
| Dokument/Key-Value | DynamoDB | Firestore |
| Secrets | Secrets Manager | Secret Manager |
| Zeitplan | EventBridge Scheduler | Cloud Scheduler |
| Warteschlange | SQS | Pub/Sub, Cloud Tasks |
| KI-Modelle | Bedrock | Vertex AI |
| Logs und Metriken | CloudWatch | Cloud Logging, Cloud Monitoring |

## Was gratis ist (Stand 01.12.2026)

- **AWS:** Konten, die **ab dem 15.07.2025** eröffnet wurden, erhalten **USD 100 Guthaben** und können durch Einstiegsaktivitäten **bis zu USD 100 zusätzlich** verdienen. Beim Eröffnen wählt man zwischen einem Free-Plan (zeitlich begrenzt) und einem Paid-Plan. Einige Dienste haben dauerhafte Gratiskontingente, z. B. **Lambda mit 1 Million Anfragen pro Monat**.
- **Google Cloud:** Neukunden erhalten ein Startguthaben (laut Google **USD 300**); dauerhafte Kontingente gibt es z. B. bei Cloud Run (**2 Millionen Anfragen pro Monat**).

:::falle Der Budget-Alarm ist keine Bremse
Ein Budget in Google Cloud oder AWS **meldet** das Überschreiten einer Schwelle per E-Mail – es **stoppt** die Ausgaben standardmässig nicht. Ein geleakter Schlüssel oder eine Endlosschleife kann über Nacht Tausende Franken kosten. Echte Bremsen sind: **Kontingente und Limits** pro Dienst (z. B. `--max-instances`), **Ausgabenlimits** bei KI-APIs, enge **IAM-Rechte** und automatische Abschaltung, wo der Anbieter sie anbietet und sie bewusst eingerichtet wurde. Google Cloud bietet dafür **Spend-Cap-Budgets** an: Sie pausieren neue Nutzung, sobald der Betrag erreicht ist – Stand 01.12.2026 aber nur für **Gemini API, Vertex AI (Agent Platform), Cloud Run und Cloud Run functions**, je Projekt und Dienst, nur monatlich und mit Verzögerung: Die Kosten erscheinen oft erst nach bis zu einem Tag, für Überschreitungen bleibst du verantwortlich. Ein bestehendes Alarm-Budget lässt sich nicht umwandeln, es muss neu angelegt werden. Alles andere (etwa Datenbanken oder Speicher) ist damit nicht gedeckt.
:::

## Sicherer Start in zehn Schritten

1. **MFA** auf dem Root- bzw. Owner-Konto, Zugangsdaten sicher verwahren.
2. Root-Konto **nicht im Alltag** nutzen; persönliche Zugänge über **SSO** oder eigene Benutzer mit Rollen.
3. **Budget-Alarme** auf mehreren Stufen (z. B. 50 %, 90 %, 100 %) an mehrere Empfänger.
4. **Region festlegen** (z. B. Zürich) und, wo möglich, andere Regionen per Richtlinie sperren.
5. **Least Privilege**: Dienstkonten bzw. Rollen pro Anwendung mit genau den nötigen Rechten (Lektion [Permissions](#/l/ai-security/permissions) zum gleichen Prinzip bei Claude Code).
6. **Keine langlebigen Zugangsschlüssel** herunterladen; für CI **Workload Identity Federation** bzw. **OIDC-Rollen**.
7. **Secrets** im Secret Manager, nie in Code, Image oder Umgebungsdatei im Repo.
8. **Protokollierung** aktiv lassen (CloudTrail bzw. Cloud Audit Logs) – wer hat wann was geändert?
9. **Getrennte Projekte/Accounts** für Entwicklung und Produktion.
10. **Infrastruktur als Code** (Terraform, CDK) statt Klicks in der Konsole, sobald es mehr als ein Experiment ist.

:::gem Ein Projekt pro Experiment
In Google Cloud kostet ein zusätzliches Projekt nichts. Für Experimente mit KI-Agenten lohnt sich ein **eigenes Projekt mit eigenem Budget**: Läuft etwas aus dem Ruder, löscht man das ganze Projekt – und mit ihm alle Ressourcen, Schlüssel und laufenden Kosten. Bei AWS übernimmt ein separater Account in der Organization diese Rolle.
:::

:::berater Im Kundengespräch
Bevor ein neues Konto eröffnet wird: «Gibt es im Unternehmen bereits AWS, Azure oder Google Cloud – mit Verträgen, Rechnungsstelle und Sicherheitsrichtlinien?» Oft existiert eine sogenannte Landing Zone, und ein privat eröffnetes Konto mit Firmendaten wäre Schatten-IT. Für KMU ohne Cloud-Erfahrung ist die ehrlichere Empfehlung häufig eine einfachere Plattform (Backend-as-a-Service, Container-Hosting) statt eines vollen Hyperscalers.
:::

:::spickzettel
- AWS **Account** ≈ Google **Projekt**; **IAM** regelt Rechte; **Region** bestimmt Standort
- Zürich: **AWS `eu-central-2`**, **Google `europe-west6`**
- Entsprechungen: Lambda ↔ Cloud Run functions · ECS Fargate ↔ Cloud Run · S3 ↔ Cloud Storage · RDS ↔ Cloud SQL · SQS ↔ Pub/Sub · Bedrock ↔ Vertex AI
- Gratis (Stand 01.12.2026): AWS **USD 100 + bis 100** (Konten ab 15.07.2025), Lambda **1 Mio. Anfragen/Monat**; Google **Startguthaben**, Cloud Run **2 Mio. Anfragen/Monat**
- **Budget-Alarm meldet, stoppt nicht** → Limits, max. Instanzen, Ausgabenlimits
- Start: **MFA · kein Root · Budget · Region · Least Privilege · keine Langzeitschlüssel · Secret Manager · Audit-Logs · Dev/Prod getrennt · IaC**
:::

:::selbstcheck 3
