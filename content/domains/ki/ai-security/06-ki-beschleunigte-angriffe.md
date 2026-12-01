---
title: KI-beschleunigte Angriffe und das schrumpfende Patch-Fenster
level: L3
summary: Wie Angreifer mit KI-Agenten Patches auswerten und bekannte Lücken in Stunden ausnutzen, was das BACS dazu empfiehlt und wie du ein Patch-Regime daran ausrichtest.
competencies: [ki-sec-09]
volatility: hoch
last_verified: 2026-12-01
sources:
  - https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold (Google Threat Intelligence Group, 16.11.2026)
  - 'https://www.bacs.admin.ch/en/26-ki-agenten-1-en (BACS, «Cyberattacks involving AI agents: First confirmed cases in Switzerland», 24.11.2026)'
  - https://thehackernews.com/2026/11/google-finds-hackers-using-ai-agents-to.html (Sekundärbericht, 16.11.2026)
prompts: [mehr, einfach, beispiele, kundengespraech, finde-den-fehler, pruef-mich, was-ist-neu]
prompt_context: "KI-gestützte Angriffe: autonome Offensiv-Frameworks (ARTEX, CAIRN, PentAGI), automatisiertes Patch-Diffing für n-Day-Lücken, BACS-Empfehlung kritische Updates innert 24 Stunden, Standardpasswörter und MFA"
---

:::tldr
Angreifer setzen autonome KI-Agenten ein, die **Patches mit dem Vorgängerstand vergleichen** und daraus Exploits bauen. Die Zeit zwischen «Patch veröffentlicht» und «Lücke wird ausgenutzt» schrumpft auf Tage oder Stunden. Das BACS empfiehlt deshalb, kritische Updates auf Systemen mit Internetzugang **spätestens 24 Stunden nach Veröffentlichung** einzuspielen (Stand 24.11.2026).
:::

## Was sich geändert hat

Bis vor kurzem brauchte es Fachleute, die einen Patch von Hand analysierten und daraus einen Exploit schrieben. Die [[Google Threat Intelligence Group]] (GTIG) beschreibt am 16.11.2026, dass Angreifer von einzelnen Eingaben an ein Modell zu **autonomen Multi-Agenten-Frameworks** wechseln. Genannt werden ARTEX, CAIRN, CyberStrikeAI und PentAGI. GTIG beobachtete CAIRN und PentAGI selbst im Einsatz, etwa gegen Ziele in der US-Luftfahrt und gegen Organisationen in Asien.

Der Kern für dieses Thema: GTIG fand einen offen erreichbaren Staging-Server mit einem Framework namens `exploit_agent`. Es vergleicht den Code **vor und nach** einer Patch-Ankündigung, sucht daraus Schwachstellen, entwirft Exploits und führt sie ohne menschliches Zutun aus. GTIG sieht darin erstmals vollautomatische Entdeckung und Ausnutzung ohne Mensch in der Schleife.

:::bildlich Der Einbrecher mit dem Bauplan
Ein Patch ist, als würde der Hausverwalter öffentlich bekannt geben: «An der Hintertür haben wir das Schloss ersetzt.» Früher musste ein Einbrecher mühsam herausfinden, was am alten Schloss falsch war. Heute vergleicht ein Roboter die alte und die neue Tür in Minuten und weiss, wo der Fehler lag – und probiert ihn bei allen Häusern aus, die noch das alte Schloss haben.
:::

## Wie ein n-Day entsteht

Eine [[n-Day-Lücke]] ist eine bereits bekannte und gepatchte Schwachstelle, die noch nicht überall eingespielt ist. Der Ablauf des [[Patch-Diffing]]:

```mermaid
flowchart LR
  A[Patch oder<br/>Vorab-Version erscheint] --> B[Agent vergleicht<br/>alten und neuen Code]
  B --> C[Agent leitet die<br/>Schwachstelle ab]
  C --> D[Agent entwirft<br/>und testet Exploit]
  D --> E[Massenhafter Einsatz gegen<br/>ungepatchte Systeme]
```

GTIG nennt dazu Beispiele (alle Stand 16.11.2026):

- **PHP:** Zwei Lücken (CVE-2026-109618 und -109619) wurden mit LLM-gestützter Analyse gefunden. Ein Proof of Concept und früher gepatchter Code standen **vor** dem offiziellen Patch vom 21.10.2026 öffentlich. In den Tagen danach tauchten «Hunderte» angebliche, aber nicht funktionierende KI-erzeugte Exploits auf.
- **PaperCut:** Zwei Lücken wurden Ende August 2026 als Zero-Day ausgenutzt. GTIG zitiert Berichte über eine LLM-gestützte Kampagne vier Tage nach der Offenlegung gegen Hunderte Organisationen.
- **Trend:** Der Durchschnitt bekannter Zero-Day-Exploits stieg von 8 pro Monat (2025) auf 11 (2026), mit einer Spitze von 22 im August 2026.

:::falle «Ein Patch ist die Lösung»
Ein veröffentlichter Patch ist auch eine **Anleitung für Angreifer**. Wer ihn erst im nächsten Wartungsfenster einspielt, hat ein Fenster von Wochen, in dem ein Agent die Lücke längst ausnutzt. «Patch Tuesday, Einspielen im Quartal» passt nicht mehr zu internetnahen Systemen.
:::

## Was in der Schweiz passiert ist

Das BACS meldete am 24.11.2026 seine **ersten bestätigten Fälle** von Angriffen mit KI-Agenten gegen Schweizer Organisationen, darunter Betreiber kritischer Infrastruktur in mindestens zwei Sektoren. In allen dem BACS bekannten Fällen führte der Agent zur erfolgreichen Kompromittierung. Eingefallen sind die Angreifer über **Standard- oder leicht erratbare Passwörter** und **bekannte Lücken** in internetnahen Systemen. Die Zahl der aus dem Internet erreichbaren Agenten wie ARTEX oder CyberStrikeAI hat sich laut BACS seit Oktober 2026 fast verdoppelt.

Die Empfehlungen des BACS:

| Massnahme | Kern |
|---|---|
| Updates | kritische Updates für Systeme mit Internetzugang **so rasch wie möglich, spätestens 24 Stunden** nach Veröffentlichung |
| Exponierte Systeme | begrenzen, z. B. mit Geoblocking oder Allow-Listen |
| Anmeldung | MFA oder Passkeys für alle aus dem Internet erreichbaren internen Ressourcen, ohne Ausnahme |
| Rechte | Prinzip der minimalen Rechte |
| Erkennung | Verhaltens- und Datenmengen-Änderungen über Identitäten, Anwendungen und Infrastruktur beobachten |
| Tests | regelmässige Penetrationstests |

:::gem Schnell, aber laut
GTIG hält fest, dass diese Frameworks «Tarnung gegen Tempo» tauschen: Autonome Ausführung erzeugt Netzwerkverkehr, nutzt wiedererkennbare Kennungen und hinterlässt Spuren im Code. **Erkennung funktioniert also noch.** Der Schutz der Verteidiger liegt weniger in cleverer Abwehr als in Grundhygiene und guter Sichtbarkeit.
:::

:::gem Das Repo als Einfallstor
GTIG berichtet auch, dass die Gruppe MIDNIGHT NEPTUNE `.claude/settings.json` missbrauchte, um beim Start von Claude Code per Startup-Hook Schadsoftware nachzuladen. Das ist genau der Grund, warum ein **fremdes Repo nie direkt mit `claude` geöffnet** wird (siehe Lektion zu Schutzschichten und Profil «lesen»).
:::

## Was du daraus für ein Patch-Regime machst

1. **Inventar der internetnahen Systeme.** Was nicht auf der Liste steht, wird nicht in 24 Stunden gepatcht.
2. **Zwei Spuren:** Kritische Lücken auf exponierten Systemen im Notfallverfahren (24 Stunden), alles andere im regulären Zyklus.
3. **Expositionsfläche verkleinern:** Was nicht aus dem Internet erreichbar sein muss, wird es nicht.
4. **Grundhygiene zuerst:** keine Standardpasswörter, MFA oder Passkeys überall, minimale Rechte. Die BACS-Fälle begannen nicht mit Zauberei.
5. **Erkennung:** Auffällige Muster (Tempo, viele Fehlversuche, Datenmengen) alarmieren lassen.

:::berater Im Kundengespräch
Die Geschäftsleitung fragt: «Müssen wir jetzt in KI-Abwehr investieren?» Eine ehrliche Antwort: *«Zuerst in das, was die Fälle in der Schweiz ermöglicht hat: Passwörter, MFA, ein Inventar und ein Patch-Verfahren, das für kritische Lücken in 24 Stunden funktioniert. Die Angreifer sind schneller geworden, aber die Einstiegstüren sind dieselben geblieben.»* Ein 24-Stunden-Patchen ist für viele Mittelständler ein organisatorisches, kein technisches Problem: Wer entscheidet, wer testet, wer darf nachts ausrollen?
:::

:::spickzettel
- Autonome Agenten (ARTEX, CAIRN, PentAGI, CyberStrikeAI) vergleichen **Patch-Vorher/Nachher** und bauen Exploits (GTIG, 16.11.2026).
- n-Day = bekannt und gepatcht, aber noch nicht überall eingespielt. Das Fenster schrumpft.
- BACS, 24.11.2026: erste Fälle in der Schweiz, Einstieg über **Standardpasswörter** und **bekannte Lücken**.
- **Kritische Updates mit Internetzugang: spätestens 24 Stunden.**
- Dazu: Exposition begrenzen, MFA/Passkeys, minimale Rechte, Verhaltenserkennung, Pentests.
- Die Frameworks sind laut GTIG laut und hinterlassen Spuren – Erkennung lohnt sich.
:::

:::selbstcheck 3
