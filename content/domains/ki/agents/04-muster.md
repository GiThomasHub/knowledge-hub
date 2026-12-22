---
title: Muster für Workflows und Agenten
level: L3
summary: Die Bausteine Prompt Chaining, Routing, Parallelisierung, Orchestrator-Worker und Evaluator-Optimizer, wann welcher passt, Pipeline vs. dynamisches Multi-Agenten-System, State und Rollen-Isolierung, zwei Praxisbeispiele und Anti-Muster.
competencies: [ki-agt-04]
volatility: mittel
last_verified: 2026-12-21
sources:
  - https://www.anthropic.com/engineering/building-effective-agents (abgerufen 27.11.2026)
  - Skill agents-automation, references/muster.md (geprüft 21.12.2026)
  - Harness.docx (Teil E – Workflows, Teil F – Code-Analyse eines Workflows)
  - agents_plugins_subagents_masterclass (1).docx
  - Konzeptnotiz «Multi-Agenten-Systeme und Prompt Chaining» (21.12.2026, eigene Notiz)
prompts: [mehr, beispiele, finde-den-fehler, pruef-mich, kundengespraech]
prompt_context: "Agenten-Muster nach Anthropic: Prompt Chaining mit Gates, Routing (Klassifikator, kleines Modell), Parallelisierung (Sectioning, Voting), Orchestrator-Worker, Evaluator-Optimizer, Plan-and-Execute; Pipeline vs. dynamisches Multi-Agenten-System; zentraler State, Rollen-Isolierung, Structured Outputs; Praxisbeispiele Hardware-Pipeline und Fachartikel mit Critic-Loop; Multi-Agent mit Übergabevertrag und Schema; adversarial Review; lange Läufe mit Fortschrittsdatei; Anti-Muster"
---

:::tldr
Die meisten erfolgreichen Agenten-Systeme bestehen nicht aus komplexen Frameworks, sondern aus **einfachen, kombinierbaren Mustern**: **Prompt Chaining** (Schritte hintereinander mit Prüftoren), **Routing** (erst einordnen, dann spezialisiert bearbeiten), **Parallelisierung** (Teile gleichzeitig oder dieselbe Aufgabe mehrfach), **Orchestrator-Worker** (Teilaufgaben erst zur Laufzeit festlegen) und **Evaluator-Optimizer** (erzeugen, bewerten, verbessern). Wähle das Muster nach der **Form der Aufgabe** – und kombiniere erst, wenn eines allein nicht reicht.
:::

## Die fünf Bausteine

| Muster | Ablauf | Passt, wenn … | Beispiel |
|---|---|---|---|
| **Prompt Chaining** | Schritt 1 → Prüftor (Code) → Schritt 2 → … | die Aufgabe in feste Teilschritte zerfällt | Gliederung → Prüfung der Gliederung → Text |
| **Routing** | Klassifikator → spezialisierter Pfad | Eingaben klar unterscheidbare Kategorien haben | Kundenanfrage → Rückerstattung, Technik oder Allgemeines |
| **Parallelisierung – Sectioning** | unabhängige Teile gleichzeitig | Teile sich nicht gegenseitig brauchen | 40 Verträge je einzeln auf Kündigungsfristen prüfen |
| **Parallelisierung – Voting** | dieselbe Aufgabe mehrfach, Mehrheit oder Richter | Fehlalarme oder übersehene Fälle teuer sind | drei unabhängige Prüfungen auf Sicherheitslücken |
| **Orchestrator-Worker** | Orchestrator zerlegt **dynamisch**, Worker erledigen, Orchestrator fügt zusammen | die Teilaufgaben erst zur Laufzeit bekannt sind | Änderung, die je nach Codebasis unterschiedlich viele Dateien betrifft |
| **Evaluator-Optimizer** | Erzeuger → Bewerter mit Kriterien → Überarbeitung, bis erfüllt oder N Runden | klare Qualitätskriterien existieren | Übersetzung mit Glossar-Prüfung, Code bis Tests grün |

Dazu kommt **Plan-and-Execute** für lange Aufgaben: Ein starkes Modell erstellt einen Plan (als Datei oder Schema), einfachere Ausführer arbeiten ihn ab, der Planer passt bei Abweichungen an.

```mermaid
flowchart TB
  subgraph CH["Chaining"]
    A1[Schritt 1] --> G1{Prüftor} --> A2[Schritt 2]
  end
  subgraph RO["Routing"]
    K[Einordnen] --> P1[Pfad A]
    K --> P2[Pfad B]
  end
  subgraph OW["Orchestrator-Worker"]
    O[Orchestrator] --> W1[Worker]
    O --> W2[Worker]
    W1 --> S[Zusammenführen]
    W2 --> S
  end
  subgraph EO["Evaluator-Optimizer"]
    E[Erzeugen] --> B{Bewerten}
    B -- "nicht gut" --> E
  end
```

:::bildlich Die Küche eines Restaurants
- **Chaining** ist das **Rezept**: erst schneiden, dann anbraten, dann abschmecken – und vor dem Anrichten probiert der Koch (Prüftor).
- **Routing** ist der **Pass**: Die Bestellung geht je nach Gericht an die Grill- oder die Pastastation.
- **Sectioning** sind mehrere **Köche**, die gleichzeitig Vorspeise, Hauptgang und Dessert machen.
- **Orchestrator-Worker** ist der **Küchenchef** bei einem Bankett: Er entscheidet erst beim Blick auf die Gästeliste, wer was übernimmt.
- **Evaluator-Optimizer** ist der **Sous-Chef**, der jeden Teller prüft und zurückschickt, bis er stimmt.
:::

## Die Details, die den Unterschied machen

- **[[Prüftor|Prüftore]] im Chaining sind Code, nicht Modell:** Schema gültig? Länge eingehalten? Pflichtfelder da? Ein deterministisches Tor stoppt Fehler, bevor sie sich durch die Kette ziehen.
- **Routing auf kleinem Modell:** Das Einordnen ist eine einfache Aufgabe; ein kleines, schnelles Modell reicht und spart Kosten. Schwierige Fälle gehen an das stärkere Modell.
- **Parallel heisst: Ergebnisse per Schema einsammeln.** Zehn Fliesstext-Antworten zusammenzufügen ist fehleranfällig; zehn gleich strukturierte Objekte nicht.
- **Evaluator-Optimizer braucht eine Bremse:** Abbruch nach N Runden **ohne Fortschritt** – sonst poliert das System endlos.

:::gem Der Prüfer ist ein eigener Auftrag
«Prüf deine Antwort selbst» im selben Aufruf bringt wenig: Das Modell ist auf seine eigene Lösung eingestimmt. Wirksamer ist ein **eigener Aufruf oder Agent mit anderem Auftrag**, z. B. «Versuche, diesen Befund zu widerlegen». Diese **adversariale Prüfung** hebt die Präzision deutlich – ein Befund wird nur berichtet, wenn er den Widerlegungsversuch übersteht.
:::

## Pipeline oder dynamisches Multi-Agenten-System?

Warum überhaupt zerlegen? Eine komplexe Gesamtaufgabe in **einem** Prompt führt oft zu Halluzinationen, Oberflächlichkeit oder Formatfehlern. Besser ist eine Kette spezialisierter Teilaufgaben, jede mit eigenem System-Prompt, Rollenprofil, Kontext und Ausgabeschema.

| | **Prompt Chaining (Pipeline)** | **Multi-Agenten-System (dynamische Orchestrierung)** |
|---|---|---|
| Ablauf | fest: Ausgabe A → Eingabe B → Ausgabe B → Eingabe C | Orchestrator oder Router entscheidet nach jedem Zwischenergebnis, was als Nächstes läuft |
| Steuerung | Code | Modell (Orchestrator) oder Code mit Routing-Regeln |
| Schleifen | nur fest einprogrammierte | Korrekturschleifen (Critic), Wiederholungen, Abzweig zu Tools und Wissensdatenbanken |
| Testbarkeit | hoch: jeder Schritt einzeln | niedriger: Pfade variieren |
| Kosten | planbar | schwanken, Budget und maximale Runden sind Pflicht |

**Faustregel:** Mit der [[Pipeline]] anfangen. Ein [[Orchestrator]] oder Router kommt erst dazu, wenn ein Zwischenergebnis wirklich verändert, **welcher** Schritt folgt.

### Drei technische Voraussetzungen

1. **[[Rollen-Isolierung]]:** Jeder Agent erhält nur den Kontext und die Instruktionen, die er für seine Teilaufgabe braucht – nicht den ganzen Verlauf. Das spart Tokens, lenkt weniger ab und begrenzt, was eine Prompt Injection erreichen kann.
2. **[[Structured Outputs]]:** Übergaben laufen über JSON (oder XML) mit festem Schema statt über Fliesstext. So kann Code zwischen den Schritten validieren.
3. **State Management:** Ein zentrales **[[State-Objekt]]** wird über alle Schritte mit den Ergebnissen der Agenten angereichert. Jeder Agent liest nur seinen Ausschnitt und schreibt nur sein Feld.

:::merke
Pipeline = Ablauf im Code fest. [[Multi-Agenten-System]] = Ablauf wird zur Laufzeit entschieden. Beides braucht Rollen-Isolierung, Schemas und einen zentralen State.
:::

### Praxisbeispiel 1: Hardware-Entwicklung als Pipeline

Ziel: aus einer vagen Idee («automatischer Pflanzenbewässerer») ein baubares Elektronikprojekt machen.

| Stufe | Rolle | Eingabe | Aufgabe | Ausgabe |
|---|---|---|---|---|
| 1 | Requirements Engineer | Nutzeridee | Idee in technische Spezifikation übersetzen: Betriebsspannung, Sensorik, Aktorik, Anforderungen an den Mikrocontroller | Anforderungsprofil (JSON) |
| 2 | Hardware-Architekt | Anforderungsprofil und Zugriff auf einen Bauteilkatalog (RAG oder Tool) | reale, kompatible Bauteile wählen (z. B. ESP32, kapazitiver Bodenfeuchtesensor, 5-V-Relais, Mini-Pumpe), Pin-Kompatibilität und Strombedarf prüfen | Stückliste und Verdrahtungstabelle |
| 3 | Technical Writer | Stückliste und Verdrahtungstabelle | verständliche Bauanleitung mit Sicherheitshinweisen schreiben | Markdown oder HTML |

Zwischen den Stufen prüft **Code**: kommen alle Bauteile aus dem Katalog, liegt der Gesamtstrom unter der Netzteilgrenze, ist jeder Pin nur einmal belegt? Der Katalog ist die Wahrheit, nicht das Modell – erfundene Bauteilnummern sind der typische Fehler dieser Pipeline.

### Praxisbeispiel 2: Fachartikel oder Code-Modul mit Feedback-Loop

1. **Recherche-Agent:** zieht Fakten aus dem Knowledge Hub und liefert die Kernaussagen strukturiert mit Quelle.
2. **Entwurfs-Agent (Writer oder Coder):** schreibt den ersten Entwurf ausschliesslich aus diesen Fakten.
3. **Review-Agent (Critic oder QA):** prüft nach festen Kriterien (Faktentreue, Syntax, Tonalität) und schickt bei Fehlern Korrekturanweisungen zurück an den Entwurfs-Agenten. Erst nach bestandener Prüfung wird freigegeben – und nach **höchstens N Runden** endet der Loop auch ohne Erfolg, mit Übergabe an einen Menschen.

## Mehrere Agenten – wann ja, wann nein

**Ja**, wenn die Aufgabe in **unabhängige** Teile zerfällt (Parallelität), für einen Kontext zu gross ist oder eine **unabhängige Prüfung** braucht.

**Nein**, wenn die Teile eng zusammenhängen und jeder alles wissen muss – dann ist **ein** Agent mit gutem Kontext besser und billiger.

Wenn mehrere, dann mit **Übergabevertrag** pro Rolle:

| Teil des Vertrags | Inhalt |
|---|---|
| Auftrag | eine klar umrissene Aufgabe |
| Eingabe | Schema (JSON), nicht das ganze Transkript |
| Ausgabe | Schema, damit der nächste Schritt es maschinell verarbeiten kann |
| Abbruch | wann der Agent aufgibt und was er dann meldet |

:::falle Fünf Agenten plaudern frei
Mehrere Agenten, die sich gegenseitig freie Texte schicken, wirken in Demos beeindruckend – und verbrennen Tokens, verlieren Informationen zwischen den Übergaben und sind kaum zu debuggen. Multi-Agent-Läufe kosten ein **Vielfaches** eines Einzelagenten. Darum: Rollen, Schemas, Abbruchbedingungen – und erst klein testen (ein Ordner, eine Frage), dann skalieren.
:::

## Lange Läufe über mehrere Kontextfenster

Für Aufgaben über Stunden haben sich diese Gewohnheiten bewährt:

1. **Einrichtungsschritt:** Umgebung vorbereiten, Aufgabenliste als Datei anlegen (`progress.md`, `tasks.json`), Startskript für Tests.
2. **Inkrementell arbeiten:** pro Durchgang ein Teilziel, danach Commit und Fortschrittsnotiz. Der nächste Durchgang liest zuerst Notiz und Git-Log.
3. **Nicht alles auf einmal:** Wer zu viel in einem Durchgang versucht, läuft mitten in der Arbeit aus dem Kontext.
4. **Fertig heisst getestet:** jedes Teilziel mit einem prüfbaren Kriterium.

## Anti-Muster

| Anti-Muster | Besser |
|---|---|
| Agent, wo ein Workflow reicht | Workflow; Agent nur für unvorhersehbare Wege |
| kein Stoppkriterium | Ziel, max. Schritte, Budget, Zeit |
| freies Geplauder zwischen Agenten | Rollen, Schemas, Abbruch |
| «prüf dich selbst» im selben Aufruf | eigener Prüfer mit anderem Auftrag |
| Ergebnis als Fliesstext an den nächsten Schritt | Schema |
| jeder Agent sieht den ganzen Verlauf | Rollen-Isolierung: nur der benötigte Ausschnitt des States |
| Zustand nur implizit im Kontext | zentrales, typisiertes State-Objekt |
| komplexe Gesamtaufgabe in einem Prompt | Pipeline aus spezialisierten Stufen |
| Werkzeugausgaben als vertrauenswürdig behandeln | als untrusted Input behandeln |
| überall das grösste Modell | Modell und Aufwand pro Rolle wählen |
| unbeaufsichtigt ohne Protokoll | Traces und Logs ab dem ersten Tag |

:::berater Im Kundengespräch
Kunden beschreiben Prozesse – keine Muster. Die Übersetzungsleistung: «Ihr Rechnungseingang ist ein **Routing** (Lieferant, Gutschrift, Mahnung), gefolgt von einer **Kette** mit Prüftor (Betrag und MWST rechnerisch prüfen) und einem **Evaluator** für Grenzfälle. Ein frei entscheidender Agent ist dafür nicht nötig.» Typischer Einwand: «Andere bauen Multi-Agent-Systeme.» – Mehrere Agenten lohnen sich bei unabhängigen Teilaufgaben oder unabhängiger Prüfung. Sonst zahlen Sie das Mehrfache für dasselbe Ergebnis.
:::

:::spickzettel
- **Chaining** (feste Schritte + Code-Prüftore) · **Routing** (einordnen, kleines Modell) · **Sectioning** (unabhängig parallel) · **Voting** (mehrfach, Mehrheit)
- **Orchestrator-Worker** = Teilaufgaben **erst zur Laufzeit** bekannt
- **Evaluator-Optimizer** = klare Kriterien + **Abbruch nach N Runden**
- **Plan-and-Execute** für lange Aufgaben, Plan als Datei
- **Pipeline** = fester Ablauf im Code; **MAS** = Orchestrator entscheidet dynamisch; erst Pipeline, dann bei Bedarf MAS
- Voraussetzungen: **Rollen-Isolierung**, **Structured Outputs**, **zentraler State**
- Prüfer = **eigener Auftrag**, am besten «widerlege»
- Multi-Agent nur bei Unabhängigkeit oder unabhängiger Prüfung; **Übergabevertrag mit Schema**
- Lange Läufe: Fortschrittsdatei, ein Teilziel pro Durchgang, Commit, Test
:::

:::selbstcheck 3
