#!/usr/bin/env python3
"""Check interface source for defects (FIX) and common generic tells (ASK).

    python ui_check.py <file-or-folder> [...]      check source files
    python ui_check.py contrast "#1a1a1a" "#fff"   check one colour pair

Exit code: 0 no defects, 1 defects found (or any finding with --strict), 2 bad usage.
Silence one rule in one file with a comment containing:  ui-check-ignore: rule-id
Standard library only. It reads files and never changes them.
"""
import argparse
import json
import re
import sys
from pathlib import Path

EXTENSIONS = {".html", ".htm", ".css", ".scss", ".less", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".astro"}
SKIP_DIRS = {"node_modules", "dist", "build", "out", "coverage", "vendor", "venv", "__pycache__"}
MAX_BYTES = 1_000_000
EMOJI = "[\U0001F300-\U0001FAFF\u2728\u26A1\u2705\u2B50]"

# (id, level, minimum matches in a file, pattern, message)
# Keep every repeat bounded, e.g. {0,300}: open-ended ones hang on minified files.
RULES = [
    ("img-alt", "FIX", 1, r"<img\b(?:=>|[^<>]){0,3000}>",
     'Image without alt text. Describe it, or use alt="" if decorative.'),
    ("zoom-disabled", "FIX", 1, r"user-scalable\s*=\s*(?:no|0)|maximum-scale\s*=\s*1(?:\.0)?\b",
     "Zoom is disabled. People with low vision need it."),
    ("transition-all", "FIX", 1, r"transition(?:-property)?\s*:\s*all\b|(?<![\w-])transition-all(?![\w-])",
     "Name the properties to animate instead of 'all'."),
    ("click-on-div", "FIX", 1, r"<(?:div|span|li)\b(?:=>|[^<>]){0,3000}>",
     "Clickable element that keyboards can't reach. Use a button or link."),
    ("lorem", "FIX", 1, r"\blorem ipsum\b", "Placeholder text. Write real content."),
    ("indigo-gradient", "ASK", 1,
     r"gradient\([^;{}]{0,300}#(?:6366f1|8b5cf6|7c3aed|a855f7|667eea|764ba2|4f46e5)|\bfrom-(?:indigo|violet|purple)-\d+",
     "Indigo or purple gradient. What in this subject is that colour?"),
    ("gradient-text", "ASK", 1, r"background-clip\s*:\s*text|\bbg-clip-text\b",
     "Gradient text. Does the colour say something about these words?"),
    ("emoji-ui", "ASK", 1, rf"<(?:h[1-6]|button)\b[^<>]{{0,1000}}>[^<]{{0,300}}{EMOJI}",
     "Emoji in a heading or button. Would a word or a drawn icon do it better?"),
    ("spaced-caps", "ASK", 3,
     r"text-transform\s*:\s*uppercase[^{}]{0,300}letter-spacing|letter-spacing[^{}]{0,300}text-transform\s*:\s*uppercase"
     r"|\buppercase\b[^\"'`\n]{0,300}\btracking-w|\btracking-w[^\"'`\n]{0,300}\buppercase\b",
     "Several small spaced-capital labels. Do the headings fail without them?"),
    ("hover-lift", "ASK", 2, r":hover[^{}]{0,300}\{[^{}]{0,600}translateY\(\s*-|\bhover:-translate-y",
     "Things lift on hover in several places. What does the movement tell people?"),
    ("glass", "ASK", 2, r"(?<!-webkit-)backdrop-filter\s*:\s*blur|\bbackdrop-blur",
     "Repeated glass panels. Is something meaningful behind them?"),
    ("arrow-links", "ASK", 3, r"(?:\u2192|&rarr;)\s*(?:</span>\s*)?</(?:a|button|Link)>",
     "Arrows after most links. Which ones really lead somewhere different?"),
    ("three-equal", "ASK", 1, r"repeat\(\s*3\s*,\s*(?:minmax\(0,\s*)?1fr|\b(?:md|lg):grid-cols-3\b",
     "Three equal columns. Are there three things, and are they equal?"),
    ("social-proof", "ASK", 1,
     r"(?:trusted|loved|used) by (?:over |more than )?(?:<[^>]+>)?[\d,.]+\s*(?:k|m|million|thousand)?\+?",
     "User-count claim. Is it true, and supplied by the user?"),
    ("stock-phrases", "ASK", 1,
     r"\b(?:supercharge|unleash|seamless(?:ly)?|effortless(?:ly)?|elevate your|unlock (?:your|the)"
     r"|next[- ]level|cutting[- ]edge|game[- ]chang\w+|everything you need)\b",
     "Stock phrase that fits any product. Say what it actually does."),
]
COMPILED = [(i, lv, n, re.compile(p, re.I | re.S), m) for i, lv, n, p, m in RULES]


def luminance(colour):
    value = colour.strip().lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", value):
        raise ValueError(f"expected a hex colour like #1a2b3c, got {colour!r}")
    channels = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(first, second):
    high, low = sorted((luminance(first), luminance(second)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def blank_comments(text):
    """Blank out comments but keep line numbers."""
    return re.sub(r"<!--.*?-->|/\*.*?\*/", lambda m: re.sub(r"[^\n]", " ", m.group()), text, flags=re.S)


def check_text(text, name="<text>"):
    ignored = {r for group in re.findall(r"ui-check-ignore:\s*([\w ,-]+)", text) for r in re.findall(r"\w[\w-]*\w", group)}
    source = blank_comments(text)
    found = []

    def add(rule, level, offset, count, message):
        if rule not in ignored:
            line = source.count("\n", 0, offset) + 1
            found.append({"file": name, "line": line, "level": level, "rule": rule, "count": count, "message": message})

    for rule, level, minimum, pattern, message in COMPILED:
        hits = list(pattern.finditer(source))
        if rule == "img-alt":
            hits = [h for h in hits if not re.search(r"(?<![\w-])alt\b|\{\s*\.\.\.", h.group())]
        elif rule == "click-on-div":
            hits = [h for h in hits if re.search(r"\bon:?click\b|@click\b", h.group(), re.I)
                    and not ("role=" in h.group() and re.search("tabindex", h.group(), re.I))]
        if len(hits) >= minimum:
            add(rule, level, hits[0].start(), len(hits), message)

    page = re.search(r"<html\b[^<>]{0,3000}>", source, re.I)
    if page and not re.search(r"\blang\s*=", page.group(), re.I):
        add("html-lang", "FIX", page.start(), 1, "Page has no lang attribute, so screen readers may mispronounce it.")

    radii = re.findall(r"border-radius\s*:\s*([^;}\n]+)", source, re.I)
    if len(radii) >= 8:
        common = max(set(radii), key=radii.count)
        if radii.count(common) / len(radii) >= 0.8:
            add("one-radius", "ASK", source.lower().find("border-radius"), radii.count(common),
                f"Nearly every corner is {common.strip()}. Are these all the same kind of object?")
    return found


def check_project(texts):
    """Rules that can only be judged across all files. texts: {name: text}"""
    clean = {name: blank_comments(text) for name, text in texts.items()}
    everything = "\n".join(clean.values())
    ignores = " ".join(re.findall(r"ui-check-ignore:([^\n]*)", "\n".join(texts.values())))
    checks = [
        ("focus-removed", r"outline\s*:\s*(?:none|0)\b|\b(?:focus:)?outline-none\b", r":focus-visible|focus-visible:|:focus\b|focus:ring",
         "Focus outline removed with no replacement anywhere. Add a :focus-visible style."),
        ("reduced-motion", r"@keyframes\b|(?<![\w-])animation\s*:|\banimate-(?:bounce|pulse|spin|ping)\b|scroll-behavior\s*:\s*smooth",
         r"prefers-reduced-motion|motion-reduce:|motion-safe:|useReducedMotion",
         "Animation with no prefers-reduced-motion handling anywhere."),
    ]
    found = []
    for rule, trouble, remedy, message in checks:
        if rule in ignores or re.search(remedy, everything, re.I):
            continue
        for name, text in clean.items():
            hit = re.search(trouble, text, re.I)
            if hit:
                found.append({"file": name, "line": text.count("\n", 0, hit.start()) + 1, "level": "FIX",
                              "rule": rule, "count": 1, "message": message})
                break
    return found


def collect(paths):
    for raw in paths:
        path = Path(raw)
        if path.is_file():
            yield path
        elif path.is_dir():
            for item in sorted(path.rglob("*")):
                parts = item.relative_to(path).parts
                if any(p in SKIP_DIRS or p.startswith(".") for p in parts):
                    continue
                if item.suffix.lower() in EXTENSIONS and ".min." not in item.name and item.is_file():
                    yield item
        else:
            raise FileNotFoundError(f"no such file or folder: {raw}")


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    argv = list(sys.argv[1:] if argv is None else argv)

    if argv and argv[0] == "contrast":
        if len(argv) != 3:
            print('usage: ui_check.py contrast "#text" "#background"', file=sys.stderr)
            return 2
        try:
            ratio = contrast(argv[1], argv[2])
        except ValueError as error:
            print(error, file=sys.stderr)
            return 2
        verdict = "passes for all text" if ratio >= 4.5 else "large text and control edges only" if ratio >= 3 else "too low"
        print(f"{int(ratio * 100) / 100:.2f}:1  {verdict}")
        return 0 if ratio >= 4.5 else 1

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--json", action="store_true", help="print findings as JSON")
    parser.add_argument("--strict", action="store_true", help="exit 1 on ASK findings too")
    options = parser.parse_args(argv)

    texts, skipped = {}, []
    try:
        for path in collect(options.paths):
            if path.stat().st_size > MAX_BYTES:
                skipped.append(str(path))
            else:
                texts[str(path)] = path.read_text(encoding="utf-8", errors="replace")
    except FileNotFoundError as error:
        print(error, file=sys.stderr)
        return 2

    found = [f for name, text in texts.items() for f in check_text(text, name)] + check_project(texts)
    found.sort(key=lambda f: (f["level"] != "FIX", f["file"], f["line"]))
    defects = sum(f["level"] == "FIX" for f in found)

    if options.json:
        print(json.dumps({"files": len(texts), "skipped": skipped, "findings": found}, indent=2))
    else:
        for f in found:
            times = f" (x{f['count']})" if f["count"] > 1 else ""
            print(f"{f['level']}  {f['file']}:{f['line']}  {f['rule']}{times}  {f['message']}")
        for name in skipped:
            print(f"SKIP {name}  larger than 1 MB")
        print(f"\n{len(texts)} file(s) checked: {defects} to fix, {len(found) - defects} to question.")
    if not texts:
        print("No interface files were checked.", file=sys.stderr)
        return 2
    return 1 if defects or (options.strict and found) else 0


if __name__ == "__main__":
    sys.exit(main())
