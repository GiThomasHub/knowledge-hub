---
title: LLMjacking – gestohlene API-Schlüssel und wie du den Schaden begrenzt
level: L3
summary: Wie Angreifer gestohlene LLM-Zugänge weiterverkaufen, warum die Rechnung beim Kontoinhaber landet und welche Schutzmassnahmen die Anthropic-Plattform dagegen bietet.
competencies: [ki-sec-10]
volatility: hoch
last_verified: 2026-12-01
sources:
  - https://www.sysdig.com/blog/llmjacking-stolen-cloud-credentials-used-in-new-ai-attack (Sysdig, 06.05.2024, Ursprung des Begriffs)
  - https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold (GTIG, 16.11.2026)
  - https://platform.claude.com/docs/en/manage-claude/api-keys (Developer API Keys, geprüft 01.12.2026)
  - https://platform.claude.com/docs/en/manage-claude/workspaces (Workspaces, geprüft 01.12.2026)
  - https://platform.claude.com/docs/en/api/rate-limits (Rate und Spend Limits, geprüft 01.12.2026)
prompts: [mehr, einfach, beispiele, kundengespraech, finde-den-fehler, pruef-mich, was-ist-neu]
prompt_context: "LLMjacking: gestohlene LLM-API-Schlüssel und Cloud-Zugänge, Weiterverkauf, Kostenmissbrauch; Gegenmassnahmen: Ablaufdatum, Service-Account-Keys, Workspaces, Spend Limits, IP-Allowlist, Secret-Management"
---

:::tldr
Beim **LLMjacking** stehlen Angreifer Zugangsdaten zu LLM-Diensten und verkaufen oder nutzen den Zugang auf fremde Rechnung. Du merkst es erst an der Kostenseite. Begrenzen lässt sich der Schaden mit **kurzlebigen, eng zugeschnittenen Schlüsseln, Workspaces und Ausgabenlimits** – und indem Schlüssel gar nicht erst in Code, Repos oder Logs landen.
:::

## Was LLMjacking ist

Der Begriff stammt von Sysdig (06.05.2024). Angreifer nutzen gestohlene Cloud-Zugangsdaten, um gehostete Sprachmodelle anzusprechen. Das Motiv laut Sysdig: den **LLM-Zugang an andere Kriminelle weiterverkaufen, während der Kontoinhaber die Rechnung zahlt**. Im Sysdig-Fall war der Einstieg eine bekannte Laravel-Lücke; der Worst-Case wurde auf über 46 000 US-Dollar Kosten pro Tag geschätzt. Die Angreifer prüften ausserdem die Logging-Einstellungen, um nicht aufzufallen.

Die [[Google Threat Intelligence Group]] nennt LLMjacking im November 2026 als verbreitetes Muster: einzelne Tage mit betrügerischen Belastungen über 100 000 US-Dollar und kumulierten Missbrauch bis etwa eine Million US-Dollar. Daneben nennt GTIG **LLM-Mixer** (z. B. APIMart und JetNight), die im Umfeld solchen Missbrauchs auftauchen.

:::bildlich Die geklaute Tankkarte
Ein API-Schlüssel ist wie eine Firmentankkarte ohne PIN. Wer sie findet, tankt nicht für sich, sondern verkauft die Tankfüllungen an andere Autofahrer. Du merkst es erst, wenn die Monatsabrechnung kommt. Eine Karte mit Tageslimit, Ablaufdatum und gesperrtem Tankstellennetz richtet weit weniger Schaden an.
:::

## Wo Schlüssel verloren gehen

- Im **Repo** oder in einer `.env`, die versehentlich committet wird.
- In **Logs, Traces und Fehlermeldungen**, die den Schlüssel enthalten.
- In **Skripten und Notebooks**, die geteilt werden.
- In der **Umgebung eines Agenten**: Ein Prozess, der Umgebungsvariablen erbt, sieht auch deinen Schlüssel (siehe Lektion zur Sandbox: `credentials` mit `deny`).
- Über eine **kompromittierte Entwicklermaschine** oder eine ausgenutzte Lücke im Server, auf dem der Schlüssel liegt.

## Schaden begrenzen: Kontrollen der Anthropic-Plattform

Stand 01.12.2026, laut der Plattformdokumentation:

| Kontrolle | Wirkung |
|---|---|
| **Ablaufdatum** beim Erstellen | 3 Stunden, 1, 7 oder 30 Tage, eigenes Datum oder «Never». Nachträglich nicht änderbar; abgelaufene Schlüssel liefern 401. |
| **Schlüsselart** | Persönliche Schlüssel, **Service-Account-Schlüssel** (überleben das Ausscheiden einer Person) oder ältere Workspace-Schlüssel. |
| **Workspaces** | Ein Schlüssel eines Workspace erreicht nur dessen Ressourcen. Archivieren sperrt innert Sekunden alle Schlüssel dieses Workspace, unwiderruflich. |
| **Ausgabenlimit** | Monatliches Limit unterhalb der Tier-Obergrenze, pro Organisation und pro Workspace. Bei Erreichen gibt die API einen Fehler zurück. |
| **IP-Allowlist** (Beta) | Ein geleakter Schlüssel funktioniert nur von erlaubten Adressen. |
| **Schlüssel deaktivieren oder löschen** | Deaktivieren ist umkehrbar, Löschen endgültig. |
| **Schlüsselerstellung abschalten** | Organisations-Admins können das Erstellen neuer Schlüssel unterbinden. |

:::falle Das Limit des Standard-Workspace
Die Doku weist darauf hin, dass ein Ausgabenlimit im **Standard-Workspace** Nutzung über die Console, Managed Agents oder Claude Code nicht zwingend stoppt. Wer sich auf «wir haben ein Limit gesetzt» verlässt, sollte prüfen, **welche** Nutzung es abdeckt – und Limits dort setzen, wo die Schlüssel tatsächlich laufen.
:::

:::merke
Workspace-Rollen wie «Workspace Limited Developer» sind laut Doku **keine Sicherheitskontrolle**. Sie ordnen Arbeit, sie verhindern keinen Missbrauch.
:::

## Ein Vorgehen in vier Schritten

1. **Inventarisieren:** Welche Schlüssel gibt es, wem gehören sie, wo liegen sie? (Passt zum Agenten-Inventar aus der Beratungslektion.)
2. **Verkleinern:** Pro Anwendung ein eigener Schlüssel in einem eigenen Workspace, mit Ablaufdatum und, wo möglich, IP-Allowlist.
3. **Begrenzen:** Monatliches Ausgabenlimit pro Workspace, dazu ein Alarm bei ungewöhnlichem Verbrauch (Kosten, Anfragen, Modelle, Uhrzeiten).
4. **Reagieren üben:** Wer sperrt wann, wie wird rotiert, wer informiert die Finanzabteilung? Ein Schlüssel im Repo gilt als **kompromittiert**, auch wenn der Commit wieder gelöscht wurde.

:::berater Im Kundengespräch
Ein Team meldet: «Unser Schlüssel lag kurz im Repo, wir haben ihn wieder gelöscht.» Die richtige Antwort ist immer: **rotieren**, nicht hoffen. Dazu die Frage an die Geschäftsleitung: *«Was dürfte ein einzelner Schlüssel maximal kosten, bevor er jemandem auffällt?»* Wenn niemand eine Zahl nennen kann, fehlt das Limit.
:::

:::spickzettel
- LLMjacking = gestohlene LLM-Zugänge, **Weiterverkauf**, Rechnung beim Kontoinhaber (Sysdig 2024; GTIG 2026).
- Schlüssel kurzlebig (Ablaufdatum), eng zugeschnitten (Workspace, Service-Account), begrenzt (Ausgabenlimit, IP-Allowlist).
- Archivieren eines Workspace sperrt alle seine Schlüssel sofort.
- Limit im Standard-Workspace deckt nicht jede Nutzung ab – prüfen.
- Geleakter Schlüssel = rotieren, auch nach Löschen des Commits.
- Schlüssel nicht in Repo, Logs oder Agenten-Umgebung.
:::

:::selbstcheck 3
