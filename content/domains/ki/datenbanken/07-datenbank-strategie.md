---
title: Datenbankstrategie beraten – Betrieb, Datenstandort, Wiederherstellung, Lizenz und Ausstieg
level: L4
summary: Wie du einen Kunden zur Datenbankstrategie berätst – verwaltet oder selbst betrieben, Region und revDSG, Wiederherstellungsziele, Lizenzrisiken, Kostentreiber und ein realistischer Ausstiegsplan.
competencies: [ki-db-07]
volatility: mittel
last_verified: 2026-12-01
sources:
  - https://supabase.com/docs/guides/platform/regions (Region Zürich eu-central-2)
  - https://cloud.google.com/firestore/docs/locations (europe-west6 Zürich)
  - https://aws.amazon.com/blogs/aws/a-new-aws-region-opens-in-switzerland/ (AWS Region Zürich)
  - https://redis.io/blog/what-is-valkey/ (Lizenzunterschiede Redis/Valkey)
  - https://www.postgresql.org/about/licence/
  - Lektion ai-security/datenfrage-schweiz
  - Lektion datenbanken/index-transaktion-migration
prompts: [mehr, beispiele, kundengespraech, elevator-pitch]
prompt_context: "Datenbankstrategie: verwaltet (Managed/DBaaS: Supabase, Neon, Cloud SQL, RDS, Atlas, Schweizer Anbieter) vs. selbst betrieben (VM, Kubernetes, eigener Server); Datenstandort Schweiz (Regionen Zürich bei AWS, Google Cloud, Supabase) und revDSG, US-Anbieter trotz Region CH; RPO und RTO, Point-in-Time-Recovery, Wiederherstellung üben; Lizenzen (PostgreSQL-Lizenz, AGPL, BSD, proprietär); Kostentreiber (Rechenleistung, Speicher, Ausgehender Datenverkehr, Lese-/Schreibvorgänge, Backups, Hochverfügbarkeit); Ausstieg: PostgreSQL portabel, proprietäre Dokument-Datenbanken schwerer; Checkliste für den Kunden"
---

:::tldr
Eine Datenbankstrategie beantwortet fünf Fragen: **Wer betreibt** die Datenbank (Anbieter oder eigenes Team)? **Wo liegen** die Daten (Region, Anbieter, revDSG)? **Wie viel Verlust und Ausfall** ist tragbar (RPO, RTO)? **Welche Lizenz** gilt? Und **wie kommt man wieder heraus**? Für die meisten KMU ist eine **verwaltete PostgreSQL-Datenbank** in einer Schweizer oder EU-Region mit geübter Wiederherstellung die robuste Antwort. Selbst betreiben lohnt sich erst mit eigenem Know-how, strengen Vorgaben oder grossem Volumen.
:::

## Verwaltet oder selbst betrieben?

| | Verwaltet (Managed, DBaaS) | Selbst betrieben |
|---|---|---|
| Beispiele | Supabase, Neon, Google Cloud SQL, Amazon RDS, MongoDB Atlas, Schweizer Cloud-Anbieter | PostgreSQL auf eigener VM, in Kubernetes oder auf eigenem Server |
| Updates, Backups, Ausfallsicherheit | Anbieter | eigenes Team |
| Kontrolle über Konfiguration | eingeschränkt | vollständig |
| Kostenstruktur | Plan + Nutzung, wenig Personalaufwand | tiefe Infrastrukturkosten, hoher Personalaufwand |
| Risiko | Abhängigkeit vom Anbieter | Know-how-Abhängigkeit von wenigen Personen |

:::bildlich Mietwohnung mit Hauswart oder eigenes Haus
Eine verwaltete Datenbank ist eine **Mietwohnung mit Hauswart**: Heizung, Lift und Dach sind nicht dein Problem, aber du kannst keine Wände versetzen. Selbst betreiben ist das **eigene Haus**: volle Freiheit – und wenn nachts die Heizung ausfällt, stehst du selbst im Keller.
:::

## Datenstandort und revDSG

- Grosse Anbieter haben **Regionen in Zürich**: AWS (`eu-central-2`), Google Cloud (`europe-west6`) und Supabase («Central Europe (Zurich)», auf AWS). Auch Firestore lässt sich in Zürich anlegen.
- Achtung bei **allgemeinen Regionen**: Supabase weist darauf hin, dass die Gruppe «Europe» auch London und Zürich umfasst – wer zwingend EU oder zwingend Schweiz will, wählt eine **bestimmte** Region.
- Eine Schweizer Region beantwortet die Frage nach dem **Speicherort**, nicht automatisch die nach dem **Zugriff**: Bei US-Anbietern bleiben Vertrag, Auftragsbearbeitung und mögliche Behördenzugriffe Thema (Lektion [Datenfrage Schweiz](#/l/ai-security/datenfrage-schweiz)).
- Schweizer Anbieter mit eigenen Rechenzentren sind eine Alternative, wenn Vertrag und Rechtsraum entscheidend sind; Funktionsumfang und Betriebsmodell vorab vergleichen.

## Wiederherstellung: RPO und RTO

| Kennzahl | Frage | Beispiel |
|---|---|---|
| **RPO** (Recovery Point Objective) | Wie viele Minuten Daten dürfen verloren gehen? | 5 Minuten → Point-in-Time-Recovery nötig |
| **RTO** (Recovery Time Objective) | Wie lange darf die Wiederherstellung dauern? | 1 Stunde → geübter Ablauf, Runbook |

Ohne **geübte Wiederherstellung** sind beide Zahlen Wunschdenken (Lektion [Index, Transaktion, Migration](#/l/datenbanken/index-transaktion-migration)).

## Lizenz und Ausstieg

- **PostgreSQL** steht unter einer sehr freien Lizenz – kein Lizenzrisiko, auch im eigenen Produkt.
- Bei anderen Systemen lohnt der Blick: Redis bietet seit Version 8 neben proprietären Lizenzen auch **AGPLv3** an, die Abspaltung **Valkey** steht unter **BSD**. Wer eine Datenbank als Teil eines eigenen Angebots betreibt, lässt die Lizenz prüfen.
- **Ausstieg:** Eine Standard-PostgreSQL-Datenbank lässt sich mit `pg_dump` zu jedem anderen Anbieter umziehen. Proprietäre Dienste (z. B. Firestore, spezielle Serverless-Funktionen eines Anbieters) bedeuten beim Wechsel Umbau. Das ist nicht verboten – aber es gehört bewusst entschieden und dokumentiert.

## Kostentreiber

1. **Rechenleistung** (Instanzgrösse, Laufzeit; Scale-to-Zero senkt Kosten bei wenig Last)
2. **Speicher** und **Backups** (inkl. Aufbewahrungsdauer)
3. **Ausgehender Datenverkehr** (Egress) – oft unterschätzt
4. **Lese-/Schreibvorgänge** bei nutzungsbasierten Diensten wie Firestore
5. **Hochverfügbarkeit** (zweite Instanz, mehrere Zonen) – verdoppelt schnell den Preis

:::falle «Gratis reicht für den Start – und dann bleiben wir einfach»
Gratisstufen sind für Prototypen gemacht. Ihnen fehlen oft Backups, Support oder Verfügbarkeitszusagen, und manche Projekte pausieren bei Inaktivität. Spätestens wenn echte Kundendaten gespeichert werden, gehört die Datenbank auf einen bezahlten Plan mit Backup und vereinbarter Region.
:::

:::gem Die Checkliste für das Erstgespräch
1. Welche Daten (Personendaten? besonders schützenswert? Berufsgeheimnis?)
2. Wer greift zu (App, Mitarbeitende, KI-Agenten)?
3. Welcher Datenstandort ist vorgegeben?
4. RPO und RTO – und wann wurde zuletzt wiederhergestellt?
5. Wer betreibt und überwacht, wer ist nachts erreichbar?
6. Wie sieht der Ausstieg aus?
:::

:::berater Im Kundengespräch
Der häufigste Fehler ist nicht die falsche Datenbank, sondern **fehlender Betrieb**: niemand verantwortlich, Backup nie getestet, Rechte zu breit. Deshalb zuerst die Verantwortung klären, dann die Technik. Typischer Einwand: «Wir wollen keine Daten in der Cloud.» – Dann ist die Frage, ob das eigene Team Backup, Updates und Sicherheit auf dem Niveau eines Anbieters leisten kann. Oft ist eine verwaltete Datenbank in der Region Zürich mit klarem Vertrag der sicherere Weg.
:::

:::spickzettel
- Fünf Fragen: **Betrieb · Standort · RPO/RTO · Lizenz · Ausstieg**
- KMU-Standard: **verwaltetes PostgreSQL** in Region **CH/EU** mit **geübter Wiederherstellung**
- Regionen Zürich: **AWS eu-central-2 · Google europe-west6 · Supabase Zürich**; «Europe» allgemein ≠ EU
- Region CH ≠ automatisch revDSG gelöst (US-Anbieter, Vertrag, Zugriff)
- **RPO** = tragbarer Datenverlust, **RTO** = tragbare Ausfallzeit
- PostgreSQL-Lizenz frei; Redis 8 AGPLv3-Option, Valkey BSD
- Kostentreiber: **Rechenleistung, Speicher/Backup, Egress, Operationen, Hochverfügbarkeit**
- Gratisstufe ≠ Produktion
:::

:::selbstcheck 2
