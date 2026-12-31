#!/usr/bin/env python3
"""Deal typeface candidates for one project: faces that show a human hand, and a plain voice for when they'd get in the way.

    python type_pick.py "<name>" --idea "<what is particular about it>" --voice <one> --voice <another>
    python type_pick.py "<name>" --voice <one> --script arabic --used-in . --specimen type.html --text "And also tomorrow"
    python type_pick.py --voices

The deal depends on the project's name and idea, so different projects get different faces and the same project
always gets the same ones. That is the point: without it, every project ends up in the first face that comes to mind.
Nothing here goes online. The links it prints load the fonts from Google Fonts.
"""
import argparse
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote_plus

VOICES = {
    "guide": "clear, current sans; says it and gets out of the way",
    "scribe": "a careful pen; learned, ceremonial, literary",
    "press": "ink and metal type; old, bookish, a little uneven",
    "host": "warm and rounded by hand; welcomes you in",
    "neighbour": "plain speech; friendly without trying",
    "note": "someone's handwriting; private, quick, for few words",
    "playground": "marker and chalk; cheerful, for children or silliness",
    "signwriter": "brush and shopfront; proud, loud, local",
    "maker": "wood type and slabs; sturdy, workshop, market",
    "clerk": "typewriter and form; dry, exact, on the record",
    "witness": "calm, serious serif; trusted with hard news and long reading",
}
SCANNED = {".html", ".htm", ".css", ".scss", ".less", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
SKIPPED = {"node_modules", "dist", "build", "vendor", ".git"}


def pool():
    return json.loads((Path(__file__).parent / "fonts.json").read_text(encoding="utf-8"))


def shuffled(rows, seed):
    """An order that depends only on the seed, the same on every computer and Python version."""
    return sorted(rows, key=lambda r: hashlib.sha256(f"{seed.strip().lower()}|{r['name']}".encode()).digest())


def in_use(folder, rows):
    """Families already named in a project's pages."""
    text = []
    for path in Path(folder).rglob("*"):
        if path.suffix.lower() in SCANNED and not SKIPPED & set(path.parts) and path.is_file() and path.stat().st_size < 1_000_000:
            text.append(path.read_text(encoding="utf-8", errors="replace").replace("+", " "))
    text = "\n".join(text)
    return {r["name"] for r in rows if re.search(rf"(?<![\w]){re.escape(r['name'])}(?![\w ]*[A-Z])", text)}


def heaviest(row):
    return int(row["weights"].split("..")[1]) if isinstance(row["weights"], str) else row["weights"][-1]


def link(*rows):
    parts = []
    for row in {r["name"]: r for r in rows}.values():
        weights = row["weights"]
        if isinstance(weights, list):
            wanted = [w for w in weights if w in (400, 600, 700)] or weights[:1]
            weights = ";".join(map(str, wanted)) if wanted != [400] else ""
        parts.append("family=" + quote_plus(row["name"]) + (f":wght@{weights}" if weights else ""))
    return "https://fonts.googleapis.com/css2?" + "&".join(parts) + "&display=swap"


def deal(project, voices, script=None, avoid=(), count=3):
    """Candidates as (headline, reading) pairs. Voices take turns, so asking for two really compares two."""
    rows = [r for r in pool() if r["name"] not in avoid and (not script or script in r["scripts"])]
    decks = [shuffled([r for r in rows if r["voice"] == v], project) for v in voices]
    heads = []
    while len(heads) < count and any(decks):
        for deck in decks:
            if deck and len(heads) < count:
                heads.append(deck.pop(0))
    readers = [r for r in shuffled(rows, project + "|reading") if r.get("reading")]
    pairs, taken = [], {h["name"] for h in heads}
    for head in heads:
        if head.get("reading"):
            pairs.append((head, head))
            continue
        # A partner from another voice that isn't a near miss: two similar serifs look like a mistake.
        partner = next((r for r in readers if r["name"] not in taken and r["voice"] != head["voice"] and r["kind"] != head["kind"]), None)
        partner = partner or next((r for r in readers if r["name"] not in taken), None)
        if partner:
            taken.add(partner["name"])
        pairs.append((head, partner))
    return pairs


def specimen(pairs, text, script):
    rows = [r for pair in pairs for r in pair if r]
    blocks = ""
    for head, body in pairs:
        bold = 700 if heaviest(head) >= 700 else 400
        reading = f"font-family:'{body['name']}',sans-serif" if body else "font-family:system-ui"
        blocks += (f"<section><p class='n'>{head['name']}{' with ' + body['name'] if body and body is not head else ''}</p>"
                   f"<h2 style=\"font-family:'{head['name']}',monospace;font-weight:{bold}\">{html.escape(text)}</h2>"
                   f"<p style=\"{reading}\">{html.escape(text)} The quick answers people need are here: open 9 to 5, from £27.50, and closed on 16 August. <b>Call before you come.</b></p></section>")
    direction = ' dir="rtl"' if script in ("arabic", "hebrew") else ""
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Type candidates</title>'
            f'<link rel="stylesheet" href="{html.escape(link(*rows))}"><style>body{{margin:24px;display:grid;gap:40px}}h1{{font:600 16px system-ui;margin:0}}'
            f'h2{{font-size:clamp(34px,7vw,76px);line-height:1.15;margin:0 0 12px;text-wrap:balance}}p{{font-size:18px;line-height:1.55;max-width:38rem;margin:0}}'
            f'.n{{font:14px system-ui;color:#555}}</style></head><body{direction}><h1>Type candidates</h1>{blocks}</body></html>')


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("project", nargs="?", help="the product's name, or a few words of the brief")
    parser.add_argument("--voice", action="append", choices=VOICES, help="how the words should sound; give two or three")
    parser.add_argument("--idea", default="", help="what is particular about it, in a few words; changes the deal")
    parser.add_argument("--voices", action="store_true", help="list the voices")
    parser.add_argument("--script", choices=sorted({s for r in pool() for s in r["scripts"]}), help="writing system the face must cover, besides Latin")
    parser.add_argument("--used-in", help="project folder: skip faces its pages already use")
    parser.add_argument("--avoid", action="append", default=[], help="a family to skip")
    parser.add_argument("--count", type=int, default=3)
    parser.add_argument("--specimen", help="write a page showing the candidates, to look at")
    parser.add_argument("--text", help="words for the specimen: use the real headline")
    options = parser.parse_args(argv)

    if options.voices:
        for voice, meaning in VOICES.items():
            print(f"{voice:<11} {meaning}")
        return 0
    if not options.project or not options.voice:
        print("Give the project's name and at least one --voice. See --voices.", file=sys.stderr)
        return 2
    if options.used_in and not Path(options.used_in).is_dir():
        print(f"no such folder: {options.used_in}", file=sys.stderr)
        return 2
    used = in_use(options.used_in, pool()) if options.used_in else set()
    seed = f"{options.project}|{options.idea.strip()}" if options.idea.strip() else options.project
    pairs = deal(seed, list(dict.fromkeys(options.voice)), options.script, used | set(options.avoid), max(1, options.count))
    if not pairs:
        print("Nothing fits. Try another voice, or drop --script and add a companion face.", file=sys.stderr)
        return 1
    if used:
        print("Skipped, already in use here: " + ", ".join(sorted(used)) + "\n")
    for number, (head, body) in enumerate(pairs, 1):
        print(f"{number}. {head['name']}  ({head['voice']}: {VOICES[head['voice']]})")
        print(f"   reading  {'the same family' if body is head else body['name'] if body else 'a system stack'}")
        if heaviest(head) < 600:
            print("   note     one weight only: set font-weight: 400, or the browser smears a fake bold")
        if head.get("old_figures") or (body and body.get("old_figures")):
            print("   note     figures rise and fall like letters: try font-variant-numeric: lining-nums for prices and tables, and look")
        print(f"   load     {link(head, *([body] if body else []))}")
    if options.specimen:
        Path(options.specimen).write_text(specimen(pairs, options.text or options.project, options.script), encoding="utf-8")
        print(f"\nWrote {options.specimen}. Render it and choose by looking, not by name.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
