#!/usr/bin/env python3
"""Check interface source for defects (FIX) and common generic tells (ASK).

    python ui_check.py <file-or-folder> [...]      check source files
    python ui_check.py contrast "#1a1a1a" "#fff"   check one colour pair

Exit code: 0 no defects, 1 defects found (or any finding with --strict), 2 bad usage.
Silence one rule in one file with a comment containing:  ui-check-ignore: rule-id
Standard library only. It reads files and never changes them.
It reads source text and can't see the page: use render_check.py for that.
"""
import argparse
import colorsys
import json
import math
import re
import sys
from pathlib import Path

EXTENSIONS = {".html", ".htm", ".css", ".scss", ".less", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".astro"}
SKIP_DIRS = {"node_modules", "dist", "build", "out", "coverage", "vendor", "venv", "__pycache__"}
MAX_BYTES = 1_000_000
COMPONENTS = {".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".astro"}
LINE_COMMENTS = {".jsx", ".tsx", ".js", ".ts", ".scss", ".less"}
EMOJI = "[\U0001F300-\U0001FAFF\u2728\u26A1\u2705\u2B50]"

# (id, level, minimum matches in a file, pattern, message)
# Keep every repeat bounded, e.g. {0,300}: open-ended ones hang on minified files.
RULES = [
    ("img-alt", "FIX", 1, r"<img\b(?:=>|[^<>]){0,3000}>",
     'Image without alt text. Describe it, or use alt="" if decorative.'),
    ("zoom-disabled", "FIX", 1, r"user-scalable\s*=\s*(?:no|0)|maximum-scale\s*=\s*1(?:\.0)?\b",
     "Zoom is disabled. People with low vision need it."),
    ("transition-all", "FIX", 1, r"transition(?:-property)?\s*:\s*(?:all\b|[\d.]+m?s\b)|(?<![\w-])transition-all(?![\w-])",
     "This animates every property. Name the ones you mean."),
    ("click-on-div", "FIX", 1, r"<(?:div|span|li)\b(?:=>|[^<>]){0,3000}>",
     "Clickable element that keyboards can't reach. Use a button or link."),
    ("lorem", "FIX", 1, r"\blorem ipsum\b", "Placeholder text. Write real content."),
    ("indigo-gradient", "ASK", 1,
     r"gradient\([^;{}]{0,300}|\bfrom-(?:indigo|violet|purple)-\d+",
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
    ("three-equal", "ASK", 1, r"repeat\(\s*3\s*,\s*(?:minmax\(0,\s*)?1fr|grid-template-columns\s*:\s*1fr\s+1fr\s+1fr\s*(?:[;}\"'!]|$)|\b(?:md|lg):grid-cols-3\b",
     "Three equal columns. Are there three things, and are they equal?"),
    ("social-proof", "ASK", 1,
     r"(?:trusted|loved|used) by (?:over |more than )?(?:<[^>]+>)?[\d,.]+\s*(?:k|m|million|thousand)?\+?",
     "User-count claim. Is it true, and supplied by the user?"),
    ("one-system-font", "FIX", 1,
     r"(?:font-family\s*:\s*|--[\w-]+\s*:\s*|\bfont\s*:[^;{},\"']{0,60}\s)[\"']?(Bahnschrift|DIN Alternate|DIN Condensed|Avenir(?: Next)?|Futura|Didot|Optima|Gill Sans|Iowan Old Style|Hoefler Text|Sitka|Copperplate|Rockwell)\b",
     "This face is only on some devices, and nothing loads it, so most visitors see something else. Load it, or choose another."),
    ("pressure", "ASK", 1,
     r"\bonly \d+ (?:left|remaining)\b|\b\d+ (?:people|others|shoppers) (?:are )?(?:viewing|looking|watching)|\b(?:offer|sale|deal) ends in\b",
     "Scarcity or urgency claim. Is it true right now, from real data?"),
    ("tiny-text", "ASK", 1, r"font-size\s*:\s*(?:\d|1[01])(?:\.\d+)?px|font-size\s*:\s*0?\.[1-6]\d*rem|\btext-\[(?:\d|1[01])px\]",
     "Text under 12px. Does anyone need to read it?"),
    ("fixed-width", "ASK", 1, r"(?<![\w-])width\s*:\s*(?:[4-9]\d\d|\d{4,5})px",
     "Fixed width wider than a phone. Would max-width do?"),
    ("stock-phrases", "ASK", 1,
     r"\b(?:supercharge|unleash|seamless(?:ly)?|effortless(?:ly)?|elevate your|unlock (?:your|the)"
     r"|next[- ]level|cutting[- ]edge|game[- ]chang\w+|everything you need)\b",
     "Stock phrase that fits any product. Say what it actually does."),
]
COMPILED = [(i, lv, n, re.compile(p, re.I | re.S), m) for i, lv, n, p, m in RULES]


NUMBER = r"(-?\d{0,4}(?:\.\d{1,9})?)"
COLOUR = re.compile(rf"\b(rgb|hsl|oklch)a?\(\s*{NUMBER}(%?)[\s,]+{NUMBER}(%?)(?:deg)?[\s,]+{NUMBER}(%?)(?:deg)?\s*\)", re.I)


def to_hex(match):
    """Turn one opaque rgb(), hsl() or oklch() into #rrggbb, or leave it alone if it isn't valid."""
    kind = match.group(1).lower()
    try:
        a, b, c = (float(match.group(i)) for i in (2, 4, 6))
    except ValueError:
        return match.group()
    per_a, per_b = match.group(3), match.group(5)
    if kind == "rgb":
        if per_a or not all(0 <= v <= 255 for v in (a, b, c)):
            return match.group()
        channels = [v / 255 for v in (a, b, c)]
    elif kind == "hsl":
        channels = colorsys.hls_to_rgb(a / 360 % 1, min(max(c / 100, 0), 1), min(max(b / 100, 0), 1))
    else:
        light, chroma = a / 100 if per_a else a, b * .004 if per_b else b
        x, y = chroma * math.cos(math.radians(c)), chroma * math.sin(math.radians(c))
        l = (light + .3963377774 * x + .2158037573 * y) ** 3
        m = (light - .1055613458 * x - .0638541728 * y) ** 3
        s = (light - .0894841775 * x - 1.2914855480 * y) ** 3
        linear = (4.0767416621 * l - 3.3077115913 * m + .2309699292 * s,
                  -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s,
                  -.0041960863 * l - .7034186147 * m + 1.7076147010 * s)
        channels = [12.92 * v if v <= .0031308 else 1.055 * v ** (1 / 2.4) - .055 for v in (min(max(v, 0), 1) for v in linear)]
    return "#" + "".join(f"{round(v * 255):02x}" for v in channels)


def is_indigo(colour):
    hue, light, strength = hls(colour)
    return .63 <= hue <= .8 and .38 <= light <= .78 and strength >= .35


def luminance(colour):
    value = COLOUR.sub(to_hex, colour).strip().lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", value):
        raise ValueError(f"expected a colour like #1a2b3c, rgb(), hsl() or oklch(), got {colour!r}")
    channels = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(first, second):
    high, low = sorted((luminance(first), luminance(second)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def blank_comments(text, name=""):
    """Blank out comments but keep line numbers."""
    def blank(match):
        return re.sub(r"[^\n]", " ", match.group())
    text = re.sub(r"<!--.*?-->|/\*.*?\*/", blank, text, flags=re.S)
    if Path(name).suffix.lower() in LINE_COMMENTS:
        # Only after a space or punctuation, so the // in https:// stays.
        text = re.sub(r"(?:(?<=[\s;{}(),])|^)//[^\n]*", blank, text, flags=re.M)
    return text


def has_attribute(tag, pattern):
    """Look for an attribute name, not the same word inside a value such as class="alt"."""
    bare = re.sub(r"\"[^\"]*\"|'[^']*'", '""', tag)
    return re.search(rf"(?<![\w-])(?:{pattern})(?=[\s=>/]|$)|\{{\s*\.\.\.", bare, re.I)


def only_stops_bubbling(tag):
    """A wrapper that just keeps clicks from reaching its parent isn't a control."""
    return re.search(r"onclick=\{\s*\(?\s*\w+\s*\)?\s*=>\s*\{?\s*\w+\.stopPropagation\(\)\s*;?\s*\}?\s*\}|@click\.stop(?=[\s>])", tag, re.I)


def hls(colour):
    value = colour.lstrip("#")
    value = "".join(c * 2 for c in value) if len(value) == 3 else value
    return colorsys.rgb_to_hls(*(int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)))


def palette_tells(source):
    """The two commonest 'tasteful' palettes. Yields (rule, offset, message)."""
    ground = accent = neon = black = None
    for match in re.finditer(r"(?:background(?:-color)?|(?<![\w-])color|--[\w-]+)\s*:\s*(#(?:[0-9a-f]{6}|[0-9a-f]{3}))\b", source, re.I):
        hue, light, strength = hls(match.group(1))
        is_text = match.group().lower().startswith("color")
        if not is_text and light >= .9 and 0.05 <= hue <= 0.17 and strength >= .2:
            ground = ground or match
        if 0.01 <= hue <= 0.09 and .3 <= light <= .62 and strength >= .4:
            accent = accent or match
        if not is_text and light <= .08:
            black = black or match
        if 0.14 <= hue <= 0.5 and .42 <= light <= .7 and strength >= .9:
            neon = neon or match
    serif = re.search(r"(?<!sans-)(?<!ui-)\bserif\b", source, re.I)
    if ground and accent and serif:
        yield "cream-serif", ground.start(), "Cream, serif and terracotta: the usual 'tasteful' default. Is this about paper, craft or literature?"
    if black and neon:
        yield "black-neon", black.start(), "Near-black with a neon accent. Is it used in the dark? By whom?"


def form_problems(source, is_page):
    """Controls with no name. Yields (rule, offset, message)."""
    labels = [m.span() for m in re.finditer(r"<label\b.{0,3000}?</label>", source, re.I | re.S)]
    for field in re.finditer(r"<(?:input|select|textarea)\b(?:=>|[^<>]){0,3000}>", source):
        tag = field.group()
        if re.search(r"type\s*=\s*[\"']?(?:hidden|submit|button|reset|image)\b", tag, re.I) or has_attribute(tag, r"aria-label|aria-labelledby|:?title"):
            continue
        if any(start < field.start() < end for start, end in labels):
            continue
        found = re.search(r"(?<![\w-])id\s*=\s*[\"']?([\w-]+)", tag)
        if found and re.search(rf"\b(?:for|htmlFor)\s*=\s*[\"']?{re.escape(found.group(1))}(?![\w-])", source):
            continue
        # In components the label can live in another file, so an id gets the benefit of the doubt.
        if is_page or not has_attribute(tag, ":?id"):
            yield "field-label", field.start(), "Field without a label. A placeholder disappears when people type."
    for button in re.finditer(r"(<button\b(?:=>|[^<>]){0,3000}>)\s*<(svg|i)\b[^<>]{0,1000}>(.{0,4000}?)</\2>\s*</button>", source, re.I | re.S):
        if not has_attribute(button.group(1), r"aria-label|aria-labelledby|:?title") and "<title" not in button.group(3).lower():
            yield "icon-button", button.start(), "Icon-only button without a name. Add aria-label."


def low_contrast(source):
    """Text and background set in the same rule. Offsets of pairs that fail at every size."""
    for rule in re.finditer(r"\{([^{}]{0,3000})\}", source):
        selector = source[max(0, rule.start() - 200):rule.start()].rpartition("}")[2]
        text = re.search(r"(?<![\w-])color\s*:\s*(#(?:[0-9a-f]{6}|[0-9a-f]{3}))\b", rule.group(1), re.I)
        ground = re.search(r"background(?:-color)?\s*:\s*(#(?:[0-9a-f]{6}|[0-9a-f]{3}))\s*(?:;|!|$)", rule.group(1), re.I)
        if text and ground and "disabled" not in selector and contrast(text.group(1), ground.group(1)) < 3:
            yield rule.start(1) + text.start()


def check_text(text, name="<text>"):
    ignored = {r for group in re.findall(r"ui-check-ignore:\s*([\w ,-]+)", text) for r in re.findall(r"\w[\w-]*\w", group)}
    source = COLOUR.sub(to_hex, blank_comments(text, name))
    is_page = Path(name).suffix.lower() not in COMPONENTS
    found = []

    def add(rule, level, offset, count, message):
        if rule not in ignored:
            line = source.count("\n", 0, offset) + 1
            found.append({"file": name, "line": line, "level": level, "rule": rule, "count": count, "message": message})

    def add_group(level, problems):
        groups = {}
        for rule, offset, message in problems:
            groups.setdefault((rule, message), []).append(offset)
        for (rule, message), offsets in groups.items():
            add(rule, level, offsets[0], len(offsets), message)

    for rule, level, minimum, pattern, message in COMPILED:
        hits = list(pattern.finditer(source))
        if rule == "img-alt":
            hits = [h for h in hits if not has_attribute(h.group(), r"[:\[]?alt\]?")]
        elif rule == "click-on-div":
            hits = [h for h in hits if re.search(r"\bon:?click\b|@click\b", h.group(), re.I) and not only_stops_bubbling(h.group())
                    and not ("role=" in h.group() and re.search("tabindex", h.group(), re.I))]
        elif rule == "indigo-gradient" and hits:
            named = re.findall(r"(--[\w-]+)\s*:\s*(#[0-9a-f]{6}|#[0-9a-f]{3})\b", source, re.I)
            indigo = {n for n, colour in named if is_indigo(colour)}
            hits = [h for h in hits if not h.group().lower().startswith("gradient")
                    or any(map(is_indigo, re.findall(r"#[0-9a-f]{6}\b|#[0-9a-f]{3}\b", h.group(), re.I)))
                    or indigo & set(re.findall(r"var\(\s*(--[\w-]+)", h.group()))]
        elif rule == "one-system-font":
            loaded = " ".join(re.findall(r"@font-face\s*\{[^{}]{0,2000}|(?:fonts\.googleapis|typekit|fonts\.bunny)[^\"'\s]{0,1000}", source, re.I)).lower().replace("+", " ")
            hits = [h for h in hits if h.group(1).lower() not in loaded]
        if len(hits) >= minimum:
            add(rule, level, hits[0].start(), len(hits), message)

    add_group("FIX", form_problems(source, is_page))
    add_group("FIX", (("low-contrast", at, "Text and background in this rule are under 3:1, too low at any size.") for at in low_contrast(source)))
    add_group("ASK", palette_tells(source))

    page = re.search(r"<html\b[^<>]{0,3000}>", source, re.I)
    if page and not re.search(r"\blang\s*=", page.group(), re.I):
        add("html-lang", "FIX", page.start(), 1, "Page has no lang attribute, so screen readers may mispronounce it.")

    if page and is_page and not re.search(r"<meta\b[^<>]{0,500}\bviewport\b", source, re.I):
        add("viewport", "FIX", page.start(), 1, "No viewport meta tag, so phones show a shrunken desktop page.")

    radii = re.findall(r"border-radius\s*:\s*([^;}\n]+)", source, re.I)
    if len(radii) >= 8:
        common = max(set(radii), key=radii.count)
        if radii.count(common) / len(radii) >= 0.8:
            add("one-radius", "ASK", source.lower().find("border-radius"), radii.count(common),
                f"Nearly every corner is {common.strip()}. Are these all the same kind of object?")
    return found


def shows_focus(source):
    """True if some focus style draws something. ':focus { outline: none }' doesn't."""
    if re.search(r"\bfocus(?:-visible|-within)?:(?:ring|border|bg|shadow|underline|outline(?!-none))", source):
        return True
    for body in re.findall(r":focus[\w-]*[^{};]{0,300}\{([^{}]{0,2000})", source):
        body = re.sub(r"[\w-]+\s*:\s*(?:none|0)\s*(?:!important\s*)?(?:;|$)", "", body)
        if re.search(r"outline|box-shadow|border|background|text-decoration", body):
            return True
    return False


def check_project(texts):
    """Rules that can only be judged across all files. texts: {name: text}"""
    clean = {name: blank_comments(text, name) for name, text in texts.items()}
    everything = "\n".join(clean.values())
    ignores = " ".join(re.findall(r"ui-check-ignore:([^\n]*)", "\n".join(texts.values())))
    checks = [
        ("focus-removed", r"outline\s*:\s*(?:none|0)\b|\b(?:focus:)?outline-none\b", shows_focus,
         "Focus outline removed with no replacement anywhere. Add a :focus-visible style."),
        ("reduced-motion", r"@keyframes\b|(?<![\w-])animation\s*:|\banimate-(?:bounce|pulse|spin|ping)\b|scroll-behavior\s*:\s*smooth",
         re.compile(r"prefers-reduced-motion|motion-reduce:|motion-safe:|useReducedMotion", re.I).search,
         "Animation with no prefers-reduced-motion handling anywhere."),
    ]
    found = []
    for rule, trouble, remedy, message in checks:
        if rule in ignores or remedy(everything):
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
