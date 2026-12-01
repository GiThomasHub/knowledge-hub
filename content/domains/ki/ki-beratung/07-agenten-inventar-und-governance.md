---
title: Agenten-Inventar und Agenten-Governance
level: L4
summary: Wie du in einem Unternehmen ein Register der eingesetzten KI-Agenten aufbaust – mit Owner, Werkzeugen, Rechten, Schlüsseln und Stopp-Mechanismus – und warum das Teil jeder KI-Governance sein sollte.
competencies: [ki-ber-07]
volatility: hoch
last_verified: 2026-12-01
sources:
  - https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/ (OWASP Top 10 for Agentic Applications, ASI03, geändert 28.10.2026)
  - https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/ (Liste ASI01–ASI10)
  - https://platform.claude.com/docs/en/manage-claude/api-keys (Schlüsselarten, geprüft 01.12.2026)
  - FINMA-Aufsichtsmitteilung 08/2024 (Inventar der KI-Anwendungen; siehe Lektion «KI-Governance»)
prompts: [mehr, einfach, beispiele, kundengespraech, elevator-pitch, pruef-mich, was-ist-neu]
prompt_context: "Agenten-Inventar und Governance: Register mit Owner, Werkzeugen, MCP-Servern, Rechten, Schlüsseln, Stopp-Mechanismus, Vorfällen; nicht-menschliche Identitäten (OWASP ASI03); Verbindung zu FINMA 08/2024"
---

:::tldr
Ein Unternehmen, das Agenten einsetzt, muss wissen, **welche Agenten es gibt, wem sie gehören, was sie dürfen und wie man sie stoppt**. Das Mittel dafür ist ein **Agenten-Inventar**. Es ist kein Selbstzweck: Ohne Inventar gibt es keine Freigabe, keine Rechtevergabe nach dem Minimalprinzip, keine Reaktion auf Vorfälle und keine Antwort an Prüfer.
:::

## Warum ein Inventar

Ein [[Agent]] handelt eigenständig, ruft Werkzeuge auf und arbeitet mit Zugangsdaten. Aus Sicht der Organisation ist er damit eine Art **Mitarbeiter ohne Personalakte**. Die OWASP-Liste «Top 10 for Agentic Applications» führt unter ASI03 «Identity and Privilege Abuse» genau dieses Problem: Ohne eine **eigene, verwaltete Identität** arbeite ein Agent in einer «Zuordnungslücke» (attribution gap). OWASP empfiehlt kurzlebige, eng zugeschnittene Token pro Aufgabe und die Behandlung von Agenten als **verwaltete nicht-menschliche Identitäten** mit begrenzten Zugangsdaten, Audit-Spuren und Lebenszyklus-Kontrollen.

Für Beaufsichtigte kommt der regulatorische Druck dazu: Die FINMA-Aufsichtsmitteilung 08/2024 erwartet klare Zuständigkeiten und ein **Inventar der KI-Anwendungen** (siehe Lektion «KI-Governance und Regulierung»). Ein Agenten-Inventar ist die konsequente Fortsetzung für den Fall, dass diese Anwendungen autonom handeln.

:::bildlich Das Schlüsselbrett am Empfang
Stell dir ein Bürogebäude vor, in dem jede Mitarbeiterin einen Badge hat, aber niemand weiss, welche Badges an Praktikantinnen, Handwerker und Reinigungsfirmen gingen. Das Inventar ist das **Schlüsselbrett mit Namen**: Es zeigt, welcher Badge zu wem gehört, was er öffnet und wer ihn zurückholt.
:::

## Was ins Inventar gehört

Die folgende Struktur ist eine **Empfehlung aus der Beratungspraxis**, keine amtliche Vorgabe. Passe sie an die Grösse des Unternehmens an.

| Feld | Frage dahinter |
|---|---|
| **Name und Zweck** | Wozu läuft der Agent, welchen Nutzen bringt er? |
| **Owner** | Wer ist verantwortlich, wer vertritt ihn? |
| **Datenklasse** | Welche Daten sieht er (öffentlich, intern, Personendaten, Geheimnisse)? |
| **Werkzeuge und [[MCP]]-Server** | Was kann er aufrufen, was ist freigegeben? |
| **Rechte** | Lesen, Schreiben, Ausführen; auf welchen Systemen? |
| **Identität und Schlüssel** | Welcher Schlüssel oder Service-Account, wo gespeichert, wann läuft er ab? |
| **Betriebsart** | Interaktiv, unbeaufsichtigt, geplant; in welchem Schutzprofil? |
| **Stopp-Mechanismus** | Wer kann ihn wie schnell abschalten? |
| **Freigabe und Review** | Wer hat ihn wann freigegeben, wann wird neu beurteilt? |
| **Vorfälle** | Was ist passiert, was wurde gelernt? |

:::gem Schlüsselart ist ein Governance-Entscheid
Laut Anthropic-Dokumentation überleben **Service-Account-Schlüssel** das Ausscheiden einer Person, persönliche Schlüssel nicht. Wer Agenten produktiv betreibt, will meist Service-Accounts mit einem benannten Owner im Inventar – sonst steht ein Prozess still, wenn ein Mitarbeiter geht, oder schlimmer, läuft mit dem Schlüssel einer Person weiter, die längst nicht mehr im Unternehmen ist.
:::

## Vom Inventar zur Governance

Das Inventar ist die Grundlage, nicht das Ziel. Darauf bauen vier Prozesse auf:

1. **Freigabe:** Neue Agenten oder neue Rechte brauchen eine Freigabe, abgestuft nach Risiko (Datenklasse, Reichweite, Unumkehrbarkeit).
2. **Rechtevergabe:** Minimalprinzip, kurzlebige Zugangsdaten, getrennte Schlüssel pro Agent. Zentral setzen, wo es geht (z. B. [[Managed Settings]] für Claude Code).
3. **Überwachung:** Kosten, Aktionen, Fehler und Auffälligkeiten pro Agent, damit ein Ausreisser einem Owner zugeordnet werden kann.
4. **Stilllegung:** Jeder Agent hat ein Ablaufdatum oder eine Review-Frist. Verwaiste Agenten werden abgeschaltet, ihre Schlüssel gesperrt.

:::falle Das Inventar als Tabelle im Schrank
Ein Register, das einmal gefüllt und nie gepflegt wird, ist schlimmer als keines: Es suggeriert Kontrolle. Verankere die Pflege in einem **bestehenden Prozess** (Onboarding eines Projekts, Freigabe eines Werkzeugs, Schlüsselrotation) und beginne mit den Agenten, die Schreibrechte oder Personendaten haben.
:::

:::falle Schatten-Agenten
Wie bei der [[Schatten-KI]] entstehen Agenten oft in Fachabteilungen, mit privaten Konten und selbst erstellten Schlüsseln. Ein Inventar ohne **Erkennung** (z. B. Abgleich mit Schlüssel- und Kostenübersichten) erfasst nur die Agenten, die ohnehin offiziell sind.
:::

:::berater Im Kundengespräch
Beginne nicht mit einem Register, sondern mit einer Frage: *«Wenn heute Nacht ein Agent etwas Falsches tut – wer wird angerufen, und wie stoppt man ihn?»* Meist ist die Antwort unklar. Daraus entsteht das Inventar als **Antwort auf ein reales Problem**: Owner, Stopp-Mechanismus, Schlüssel. Starte mit einer Pilotliste der fünf wichtigsten Agenten und baue von dort aus. Berichte über regulatorische Entwicklungen (z. B. Registerideen ausländischer Aufsichtsbehörden) sind als Orientierung nützlich, ersetzen aber nicht die Prüfung, was für dein Unternehmen verbindlich ist.
:::

:::spickzettel
- Inventar = **Name, Zweck, Owner, Datenklasse, Werkzeuge/MCP, Rechte, Schlüssel, Betriebsart, Stopp, Review, Vorfälle**.
- OWASP ASI03: Agenten brauchen eine **eigene, verwaltete Identität** (kurzlebig, eng zugeschnitten, mit Audit-Spur).
- Service-Account-Schlüssel mit Owner statt persönlicher Schlüssel für produktive Agenten.
- Darauf aufbauen: Freigabe, Rechtevergabe, Überwachung, Stilllegung.
- Pflege an bestehende Prozesse hängen; Schatten-Agenten aktiv suchen.
- FINMA 08/2024 erwartet ein Inventar der KI-Anwendungen.
:::

:::selbstcheck 2
