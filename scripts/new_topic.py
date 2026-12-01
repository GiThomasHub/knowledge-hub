#!/usr/bin/env python3
"""Neues Thema anlegen – Gerüst für Themenordner, Kompetenzen und Reihenfolge.

Beispiel:
    python scripts/new_topic.py observability \\
        --title "Observability" --icon "🔭" --prefix obs --after evals \\
        --prereq evals --volatility hoch \\
        --summary "Tracing, Metriken und Logs für KI-Systeme." \\
        --kompetenz "L1|Erklärt Traces, Metriken und Logs mit einem Beispiel." \\
        --kompetenz "L2|Richtet Tracing mit OpenTelemetry ein." \\
        --kompetenz "L3|Wählt Kennzahlen und Alarme für ein KI-System." \\
        --kompetenz "L4|Berät zu Observability, Datenschutz in Traces und Kosten."

Das Skript
  1. legt content/domains/<domäne>/<thema>/_topic.yaml an (Ziele L1–L4 aus den Kompetenzen),
  2. legt content/questions/<domäne>/<thema>/ an,
  3. hängt die Kompetenzen an competencies.yaml an (IDs <domäne>-<prefix>-NN),
  4. fügt das Thema in _domain.yaml ein (nach --after oder am Ende).

Danach zeigt `python scripts/build.py --check --report` jede neue Kompetenz unter
«ohne Lektion» – das ist die Arbeitsliste. Lektionen und Fragen schreibt man danach
nach CONTRIBUTING.md. Das Skript ändert nichts an bestehenden Einträgen.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def fail(msg: str) -> None:
    print(f"FEHLER: {msg}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    ap = argparse.ArgumentParser(description="Gerüst für ein neues Thema anlegen")
    ap.add_argument("topic", help="Themen-ID, z. B. observability")
    ap.add_argument("--domain", default="ki")
    ap.add_argument("--title", required=True)
    ap.add_argument("--icon", default="📘")
    ap.add_argument("--prefix", required=True, help="Kürzel für Kompetenz-IDs, nur Kleinbuchstaben, z. B. obs")
    ap.add_argument("--after", help="Thema, nach dem das neue in _domain.yaml eingefügt wird")
    ap.add_argument("--prereq", default="", help="Voraussetzungen, kommagetrennt")
    ap.add_argument("--volatility", choices=["hoch", "mittel", "tief"], default="mittel")
    ap.add_argument("--summary", default="")
    ap.add_argument("--kompetenz", action="append", default=[], metavar="Lx|Text",
                    help="Kompetenz als 'L2|Kann …'; mehrfach angeben, mindestens eine pro Stufe L1–L4")
    a = ap.parse_args()

    if not SLUG.match(a.topic):
        fail("Themen-ID nur aus Kleinbuchstaben, Ziffern und Bindestrichen")
    if not re.fullmatch(r"[a-z]+", a.prefix):
        fail("--prefix nur aus Kleinbuchstaben (Schema der Kompetenz-IDs)")

    dom_dir = ROOT / "content" / "domains" / a.domain
    dom_file = dom_dir / "_domain.yaml"
    comp_file = dom_dir / "competencies.yaml"
    topic_dir = dom_dir / a.topic
    if not dom_file.exists():
        fail(f"Domäne {a.domain} nicht gefunden")
    if topic_dir.exists():
        fail(f"Thema {a.topic} existiert bereits")

    domain = yaml.safe_load(dom_file.read_text())
    comps = yaml.safe_load(comp_file.read_text()) or []
    if any(c["id"].startswith(f"{a.domain}-{a.prefix}-") for c in comps):
        fail(f"Präfix {a.prefix} wird schon verwendet")
    prereqs = [p.strip() for p in a.prereq.split(",") if p.strip()]
    for p in prereqs + ([a.after] if a.after else []):
        if p not in domain["topics"]:
            fail(f"Thema {p} gibt es nicht")

    parsed = []
    for k in a.kompetenz:
        level, _, text = k.partition("|")
        if level not in ("L1", "L2", "L3", "L4") or not text.strip():
            fail(f"Kompetenz '{k}' muss die Form 'L2|Text' haben")
        parsed.append((level, text.strip()))
    levels = {lv for lv, _ in parsed}
    if levels != {"L1", "L2", "L3", "L4"}:
        fail("Bitte mindestens eine Kompetenz pro Stufe L1, L2, L3 und L4 angeben")
    parsed.sort(key=lambda x: x[0])

    # 1. _topic.yaml
    goals = {lv: next(t for l2, t in parsed if l2 == lv) for lv in ("L1", "L2", "L3", "L4")}
    topic = {"id": a.topic, "title": a.title, "icon": a.icon, "volatility": a.volatility}
    if prereqs:
        topic["prerequisites"] = prereqs
    topic["summary"] = a.summary or a.title
    topic["goals"] = goals
    topic["sources"] = "Offizielle Dokumentation (Stand bei Erstellung ergänzen)"
    topic_dir.mkdir(parents=True)
    (topic_dir / "_topic.yaml").write_text(yaml.dump(topic, allow_unicode=True, sort_keys=False, width=1000))

    # 2. Fragenordner
    qdir = ROOT / "content" / "questions" / a.domain / a.topic
    qdir.mkdir(parents=True, exist_ok=True)
    (qdir / ".gitkeep").touch()

    # 3. Kompetenzen anhängen (Text anhängen, damit Kommentare und Format erhalten bleiben)
    lines = []
    for i, (lv, text) in enumerate(parsed, start=1):
        cid = f"{a.domain}-{a.prefix}-{i:02d}"
        entry = {"id": cid, "topic": a.topic, "level": lv, "can_do": text,
                 "min_questions": 2 if lv == "L4" else 3}
        lines.append(yaml.dump([entry], allow_unicode=True, sort_keys=False, width=1000))
    with comp_file.open("a") as f:
        f.write("".join(lines))

    # 4. Reihenfolge in _domain.yaml
    text = dom_file.read_text()
    if a.after:
        text = text.replace(f"- {a.after}\n", f"- {a.after}\n- {a.topic}\n", 1)
    else:
        text = text.rstrip("\n") + f"\n- {a.topic}\n"
    dom_file.write_text(text)

    print(f"Thema {a.topic} angelegt mit {len(parsed)} Kompetenzen ({a.domain}-{a.prefix}-01 …).")
    print("Nächster Schritt: python scripts/build.py --check --report  →  Arbeitsliste «ohne Lektion».")
    print(f"Lektionen: {topic_dir.relative_to(ROOT)}/NN-slug.md · Fragen: {qdir.relative_to(ROOT)}/{a.prefix}-0001.yaml")


if __name__ == "__main__":
    main()
