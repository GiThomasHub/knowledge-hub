---
title: Frameworks wählen – nach der Form des Ablaufs
level: L3
summary: Wann die Messages API direkt reicht, wann LangChain, LangGraph, das Claude Agent SDK oder Claude Managed Agents passen, was Pydantic AI, CrewAI und DSPy leisten und warum die Form des Ablaufs die Wahl bestimmt, nicht die Beliebtheit.
competencies: [ki-agt-06]
volatility: hoch
last_verified: 2026-12-14
sources:
  - Skill agents-automation, references/frameworks.md (geprüft 27.11.2026)
  - Harness.docx (Teil E/H – LangChain vs. LangGraph, Entscheidungshilfe)
  - https://www.anthropic.com/engineering/building-effective-agents (Abschnitt When and how to use frameworks)
  - https://code.claude.com/docs/en/agent-sdk/overview (abgerufen 14.12.2026)
  - https://code.claude.com/docs/en/agent-sdk/python (abgerufen 14.12.2026)
  - https://code.claude.com/docs/en/agent-sdk/typescript (abgerufen 14.12.2026)
  - https://platform.claude.com/docs/en/managed-agents/overview (abgerufen 14.12.2026)
  - https://platform.claude.com/docs/en/managed-agents/self-hosted (abgerufen 14.12.2026)
  - https://platform.claude.com/docs/en/release-notes/overview (abgerufen 14.12.2026)
  - https://docs.langchain.com/oss/python/langgraph/overview (abgerufen 14.12.2026)
  - https://docs.langchain.com/oss/python/releases/langchain-v1 (abgerufen 14.12.2026)
  - https://pydantic.dev/docs/ai/project/changelog/ (abgerufen 14.12.2026)
  - https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/ (abgerufen 14.12.2026)
  - Github_TradingAgents.docx (Kapitel 4.1 – LangGraph als Rückgrat)
prompts: [mehr, beispiele, kundengespraech, pruef-mich, was-ist-neu]
prompt_context: "Agenten-Frameworks auswählen nach Ablaufform: Messages API mit Tool Use, LangChain (LCEL, create_agent, Middleware), LangGraph (StateGraph, Nodes, Edges, Conditional Edges, Reducer, Checkpointing, Human-in-the-Loop), Claude Agent SDK (query, ClaudeSDKClient, Hooks, eigene Tools), Claude Managed Agents, Pydantic AI, CrewAI, Microsoft Agent Framework, DSPy, LlamaIndex/Haystack; Abstraktionskosten"
---

:::tldr
Die Wahl folgt der **Form des Ablaufs**: **ein Aufruf** → API direkt. **Lineare Kette** → einfacher Code oder LangChain. **Schleifen, Zustand, Verzweigungen, menschliche Freigaben** → **LangGraph**. **Ein Agent wie Claude Code in deiner App** (Dateien, Shell, Subagenten, Hooks) → **Claude Agent SDK**. **Gehostet, ohne eigene Infrastruktur** → **Claude Managed Agents**. Frameworks sparen Routinearbeit, verstecken aber Prompts und Antworten hinter Abstraktionen – darum: mit dem Einfachsten beginnen und verstehen, was darunter passiert.
:::

## Entscheidung in einem Satz

| Situation | Wahl |
|---|---|
| ein Modellaufruf, evtl. mit Schema | **Messages API** direkt |
| volle Kontrolle über jeden Aufruf, eigene Schleife, wenige Werkzeuge | **Messages API mit Tool Use** |
| lineare Pipeline mit vielen Integrationen (Loader, Vektor-DB) | **LangChain** |
| Schleifen, Zustand, Verzweigungen, Human-in-the-Loop, anbieterneutral | **LangGraph** |
| Agent soll arbeiten wie Claude Code – Dateien, Shell, Subagenten, Hooks, Rechte | **Claude Agent SDK** |
| gehostet, mit Gedächtnis und Multi-Agent, ohne eigene Infrastruktur | **Claude Managed Agents** |
| typsicher im Pydantic-Stil, wenig Magie | **Pydantic AI** |
| Teams mit Rollen als Abstraktion | **CrewAI**; im Microsoft-Umfeld **Microsoft Agent Framework** |
| Prompts systematisch gegen eine Metrik optimieren | **DSPy** |
| Schwerpunkt Dokumente und RAG-Pipelines | **LlamaIndex**, **Haystack** |

:::bildlich Werkzeug nach Werkstück
Du nimmst für eine Schraube einen Schraubenzieher, für eine Wand eine Bohrmaschine und für ein Haus einen Kran. Niemand kauft einen Kran, um ein Bild aufzuhängen. Frameworks sind Werkzeuge unterschiedlicher Grösse – die Form des Werkstücks (dein Ablauf) entscheidet, nicht die Bekanntheit des Herstellers.
:::

## LangChain und LangGraph

**LangChain** eignet sich für **lineare** Abläufe und bringt viele Integrationen mit. Seit Version 1.0 ist `create_agent` der schnelle Weg zu einem Agenten: anbieterneutral, mit **Middleware** etwa für menschliche Freigaben, Zusammenfassen am Token-Limit oder Schwärzen von Personendaten – und intern auf der LangGraph-Laufzeit.

**LangGraph** modelliert die Anwendung als **Graph** – sobald Schleifen, Zustand oder Freigaben ins Spiel kommen:

| Baustein | Bedeutung |
|---|---|
| **State** | gemeinsamer Zustand aller Schritte (oft ein Pydantic-Modell) |
| **Nodes** | Funktionen, die den Zustand verändern – LLM-Aufruf oder normaler Code |
| **Edges** | was als Nächstes läuft |
| **Conditional Edge** | der Ort der Entscheidung: Werkzeug-Knoten oder Ende? |
| **Reducer** | wie Updates zusammengeführt werden (z. B. Nachrichten anhängen) |
| **Checkpointer** | Zustand speichern: pausieren, nach Absturz fortsetzen, zurückspulen |

```python
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

g = StateGraph(AgentState)
g.add_edge(START, "denken")
g.add_conditional_edges("denken", braucht_werkzeug, {"ja": "werkzeuge", "nein": END})
g.add_edge("werkzeuge", "denken")              # Zyklus zurück
app = g.compile(checkpointer=checkpointer)     # pausierbar, mit Kurzzeitgedächtnis
```

:::gem Der Graph selbst kostet nichts
In LangGraph-Systemen ist das Rückgrat **gewöhnlicher Code**: Routing, Bedingungen, Werkzeugausführung und Checkpointing rufen kein Sprachmodell auf. Nur die Knoten, die wirklich interpretieren, kosten Tokens. Das macht LangGraph attraktiv für die Trennung von deterministischen Schritten und LLM-Interpretation (Lektion [Rechnen vs. Interpretieren](#/l/agents/rechnen-vs-interpretieren)).
:::

**Faustregel:** Mit `create_agent` starten; einen eigenen StateGraph erst bauen, wenn Standardschleife und Middleware den Ablauf nicht mehr abdecken.

## Claude Agent SDK

Die Bausteine von Claude Code als Bibliothek – für Python und TypeScript (Stand 14.12.2026):

- **`query()`** für einen Auftrag mit einem Strom von Nachrichten. Für fortlaufende Gespräche gibt es in Python **`ClaudeSDKClient`**; in TypeScript setzt man eine Session mit den `query()`-Optionen `continue` oder `resume` fort.
- Eingebaute Werkzeuge für Dateien und Shell, Subagenten, **Hooks** als eigene Funktionen, eigene Werkzeuge prozessintern (Python: `@tool` + `create_sdk_mcp_server`; TypeScript: `tool()` + `createSdkMcpServer()`).
- Rechte, Settings und Sandbox funktionieren wie in Claude Code; Obergrenzen über `max_turns` und `max_budget_usd` (TypeScript: `maxTurns`, `maxBudgetUsd`). Das Budget beruht auf einer Kostenschätzung im Client und kann überschritten werden – Reserve einplanen.
- Grundlage auch der GitHub Action `anthropics/claude-code-action`.

Passt, wenn dein Agent **in einer Codebasis oder einem Dateisystem arbeiten** soll – Code prüfen, Berichte aus Dateien erstellen, Migrationen durchführen.

## Claude Managed Agents

Anthropic betreibt Schleife, Sandbox und Werkzeuge; du konfigurierst den Agenten und rufst ihn per API auf. Dazu kommen gehostetes Gedächtnis (Memory Stores), Ergebnisdefinitionen, Multi-Agent-Orchestrierung und Webhooks. Der Dienst ist noch **Beta** (Stand 14.12.2026). Passt für **Produkte mit vielen Nutzern** und lange, autonome Aufgaben ohne eigene Infrastruktur.

:::falle Datenfrage bei gehosteten Agenten
Beim gehosteten Managed Agents laufen Daten und Ausführung in der Infrastruktur des Anbieters. Der Dienst ist derzeit **weder für Zero Data Retention (ZDR) noch für HIPAA** zugelassen (Stand 14.12.2026). Für Kundendaten, Berufsgeheimnisse oder Personendaten gelten deshalb die Fragen aus der Lektion [Datenfrage Schweiz](#/l/ai-security/datenfrage-schweiz): Vertrag (DPA), Kontotyp, Datenstandort, Pseudonymisierung. Bequemlichkeit ersetzt keine Datenschutzprüfung.
:::

:::gem Selbst betreiben geht auch – löst aber nicht alles
Seit dem 12.11.2026 gibt es **self-hosted Claude Managed Agents** (Zugang auf Anfrage): Dienst, Sandboxes und Sitzungsverläufe liegen auf eigener Infrastruktur. Für jeden Modellaufruf geht aber weiterhin das **ganze bisherige Gespräch** samt Werkzeug-Ergebnissen an den gewählten Inferenz-Anbieter (Standard: Claude API). Wer «selbst gehostet» verkauft, muss diesen Datenfluss mit erklären. Beim ZDR nennt die Doku nur die selbst betriebene Variante als Ausnahme (unter «Legacy ZDR») – die Bedingungen gehören vertraglich geklärt.
:::

## Die weiteren

| Framework | Stärke | Hinweis |
|---|---|---|
| **Pydantic AI** | typsichere Agenten, Ausgaben als validierte Objekte | gut, wenn das Team ohnehin mit Pydantic arbeitet; V2 seit 23.06.2026 mit Breaking Changes |
| **CrewAI** | Agenten als Team mit Rollen (Recherche, Schreiben, Review) | schnell im Prototyp; Übergaben trotzdem per Schema festlegen |
| **Microsoft Agent Framework** | vereint AutoGen und Semantic Kernel (v1.0 seit 03.04.2026) | im Microsoft-Stack; Microsoft rät, von AutoGen und Semantic Kernel dorthin zu migrieren |
| **DSPy** | Ziel als Signatur, Optimierer sucht beste Anweisungen und Beispiele | lohnt sich, wenn es eine Metrik gibt und Prompt-Tuning zäh wird |
| **LlamaIndex, Haystack** | Dokument- und RAG-Pipelines | Schwerpunkt Wissen, weniger Agentensteuerung |

:::falle Framework zuerst, Problem danach
Anthropic hält fest, dass die erfolgreichsten Umsetzungen meist **keine** komplexen Frameworks nutzten, sondern einfache, kombinierbare Muster. Frameworks erleichtern den Einstieg, erzeugen aber Abstraktionsschichten, die Prompts und Antworten verdecken und das Debuggen erschweren – und sie verleiten dazu, Komplexität einzubauen, wo eine einfachere Lösung reicht. Wer ein Framework nutzt, sollte verstehen, was es darunter tut.
:::

## Entscheidungsweg

```mermaid
flowchart TD
  A{"Ein Aufruf<br/>genügt?"} -- ja --> API["Messages API"]
  A -- nein --> B{"Feste Schritte,<br/>linear?"}
  B -- ja --> C["Eigener Code oder<br/>LangChain"]
  B -- nein --> D{"Arbeitet in Dateien/Shell<br/>wie Claude Code?"}
  D -- ja --> SDK["Claude Agent SDK"]
  D -- nein --> E{"Schleifen, Zustand,<br/>Freigaben?"}
  E -- ja --> LG["LangGraph"]
  E -- nein --> F{"Gehostet, viele Nutzer,<br/>keine eigene Infrastruktur?"}
  F -- ja --> MA["Claude Managed Agents"]
  F -- nein --> API2["Messages API mit Tool Use"]
```

:::berater Im Kundengespräch
Kunden fragen oft «LangChain oder etwas anderes?», bevor der Ablauf klar ist. Die bessere Reihenfolge: Ablauf skizzieren (welche Schritte, wo Schleifen, wo Freigaben, wo Daten), dann das kleinste Werkzeug wählen, das diese Form abbildet. Typischer Einwand: «Mit einem Framework sind wir flexibler für später.» – Flexibilität, die man nicht braucht, bezahlt man mit Debugging-Aufwand. Ein Wechsel von direktem API-Code zu LangGraph ist später gut machbar; das Entfernen eines tief verankerten Frameworks oft nicht.
:::

:::spickzettel
- Wahl nach **Ablaufform**, nicht nach Bekanntheit
- Ein Aufruf → **API** · linear → **Code / LangChain** · Schleifen + Zustand + Freigaben → **LangGraph**
- Arbeitet wie Claude Code in Dateien/Shell → **Claude Agent SDK** · gehostet, viele Nutzer → **Managed Agents** (Beta, nicht ZDR)
- LangGraph: **State, Nodes, Edges, Conditional Edge, Reducer, Checkpointer**
- `create_agent` zuerst, eigener StateGraph erst bei Bedarf
- Pydantic AI (typsicher) · CrewAI (Rollen) · DSPy (Prompt-Optimierung) · LlamaIndex/Haystack (RAG)
- Frameworks **verdecken Prompts** – verstehen, was darunter passiert
- Gehostet = **Datenfrage** prüfen
:::

:::selbstcheck 3
