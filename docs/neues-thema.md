# Neue Themen prüfen und einbauen

Der einfachste Weg hat drei Schritte: **Vorschlag als Issue → eine Claude-Sitzung baut das Thema als Draft-PR → separates Review der Fragen**. Alles andere – Validierung, Abdeckung, Arbeitsliste – erledigt `scripts/build.py`.

```
Idee ──► Issue «Themenvorschlag» ──► Claude-Sitzung: Lücken prüfen, Thema bauen ──► Draft-PR (Fragen draft)
                                                                                    │
                                                Review der Fragen (eigene Sitzung) ◄─┘──► Merge durch Mensch
```

## 1. Vorschlag festhalten

- Auf GitHub **New issue → Themenvorschlag** wählen. Ein Stichwort und ein Satz «Warum» genügen.
- Der Wochen-Task am Montag (Inhalts-Review) legt seine Vorschläge ebenfalls dort ab, statt sie nur in die PR-Beschreibung zu schreiben.

## 2. Prüfen: neues Thema oder Ergänzung?

Bevor etwas Neues entsteht, prüft die Sitzung den Bestand:

1. `content/domains/ki/competencies.yaml` und `content/glossary.yaml` nach den Stichworten durchsuchen (`grep -i`).
2. `python scripts/build.py --check --report` ausführen: Gibt es schon Lektionen mit ähnlichem Inhalt?
3. Entscheid:
   - **Ergänzung**, wenn das Stichwort in ein bestehendes Thema passt → neue Kompetenz am Ende von `competencies.yaml` (ID fortlaufend im bestehenden Präfix), Lektion im bestehenden Ordner.
   - **Neues Thema**, wenn mindestens vier Kompetenzen (L1–L4) entstehen und kein bestehendes Thema sie sinnvoll trägt.

## 3. Thema bauen

Gerüst mit einem Befehl:

```bash
python scripts/new_topic.py <thema-id> --title "…" --icon "…" --prefix <kürzel> --after <thema> \
  --prereq <thema,…> --volatility hoch|mittel|tief --summary "…" \
  --kompetenz "L1|…" --kompetenz "L2|…" --kompetenz "L3|…" --kompetenz "L4|…"
python scripts/build.py --check --report     # zeigt jede neue Kompetenz unter «ohne Lektion»
```

Danach pro Kompetenz eine Lektion nach `CONTRIBUTING.md` (volatile Fakten mit Stand-Datum und Quelle), Glossarbegriffe ergänzen, mindestens `min_questions` Fragen mit `status: draft`, Changelog-Eintrag, bei Bedarf ein Lernpfad in `content/paths/`.

## 4. Review getrennt

Fragen werden in einer **eigenen** Sitzung reviewt (siehe README, «Offene Fragen reviewen»). Erst dann zählen sie in der Abdeckung.

## Prompt für die Claude-Sitzung

```
Arbeite im Repo GiThomasHub/knowledge-hub. Lies CLAUDE.md, CONTRIBUTING.md und docs/neues-thema.md.
Nimm Issue #<NR> (Themenvorschlag). Prüfe zuerst gegen Kompetenzmatrix und Glossar, ob es ein neues Thema
oder eine Ergänzung ist, und begründe den Entscheid kurz. Recherchiere aktuelle Fakten in offiziellen Quellen.
Lege das Thema mit scripts/new_topic.py an (oder ergänze das bestehende), schreibe Lektionen, Glossar,
Fragen (draft), Changelog und optional einen Lernpfad. build.py --check muss fehlerfrei sein.
Eigener Branch, ein Draft-PR, der das Issue referenziert. Nicht mergen.
```

## Lücken systematisch finden

Ein- bis zweimal im Jahr lohnt ein Abgleich mit einer externen Referenz (z. B. einem Kompetenzprofil «AI-Profi», Kursplänen, Stellenausschreibungen): Liste der Themen dort gegen `competencies.yaml` halten, Lücken als Issues «Themenvorschlag» anlegen. So wurden am 01.12.2026 die Themen **Datenbanken** und **Cloud und Hosting** ergänzt.
