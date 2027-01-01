"""Rebuild directory/, the edition for Claude's plugin directory.

The directory takes scripts only from Verified organizations, so this edition has none: the typefaces become a list
to read, and the page is checked with whatever browser Claude has. Everything else is copied from skills/nolookalike.
Run it after changing the skill, the version, the license or the icon.
"""
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "nolookalike"
OUT = ROOT / "directory"
sys.path.insert(0, str(SKILL / "scripts"))

import type_pick  # noqa: E402

README = """# Nolookalike

Ask a model for ten interfaces and you tend to get one interface ten times. This skill makes Claude design each page from the idea behind the product, so it doesn't look like every other page.

## What it does

1. Lists what people need from the screen, then works out what is particular about the idea.
2. Compares three different structures and keeps the one that answers those needs best.
3. States its choices, with a reason for each, so you can correct them early.
4. Builds to a quality floor: accessible, responsive, every state covered, no invented reviews or fake urgency.
5. Looks at the result in a browser when Claude has one, and fixes what's wrong.

It has no house style, and no favourite font or palette.

## Use

Ask for what you need, and mention who it's for and what makes it different. For example: "build the booking screen for my barber shop, most people book from Instagram on their phone", or "this dashboard feels generic, fix it". If you have a brand or a design system, say so and it will be followed.

It works for landing pages, app screens, dashboards, forms, shops and components, in HTML, CSS, React, Vue, Svelte, Tailwind, SwiftUI and Flutter.

## What it runs and sends

This edition is written instructions only. It contains no scripts, connects to no service, and collects nothing. Pages it makes usually load fonts from Google Fonts, unless you ask for them to be embedded.

The [full version on GitHub](https://github.com/sajjadgill720/Nolookalike) adds tools that choose typefaces and measure the finished page, along with example pages and test results. The results published there were measured with the full version, not this one. Use one or the other, not both.

## License

MIT
"""

SWAPS = {
    "SKILL.md": [
        ("render it in one command", "render it in one step"),
        (re.compile(r"\n\n```\npython <skill-folder>/scripts/type_pick\.py.*?\n```\n", re.S),
         " use the dealing rule in [references/typefaces.md](references/typefaces.md).\n"),
        (re.compile(r"`python <skill-folder>/scripts/render_check\.py.*?(?=If you can't render, say so\.)", re.S),
         "Render the page with the browser you have, at 360, 768 and 1280px wide. Picture the phone and the desktop from top to bottom, then after each main control is used and each form is filled in. "
         "Measure what a picture can't show: text contrast, sideways scrolling, target sizes, fields and buttons without a name. "),
        ("Open both pictures in one message", "Look at the pictures together"),
        ("Fix it all in one edit and render again in the same command. `FIX` lines are defects, `ASK` lines are questions. ", "Fix it all in one edit and render again. "),
        (re.compile(r" In a larger project, `scripts/ui_check\.py <files>` checks source for states you didn't render\."), ""),
    ],
    "references/native.md": [("`ui_check.py` and `render_check.py` don't read Swift or Dart. Look at", "Look at")],
}


def swapped(name, text):
    for old, new in SWAPS.get(name, []):
        text, times = old.subn(lambda _: new, text) if isinstance(old, re.Pattern) else (text.replace(old, new), text.count(old))
        if times != 1:
            raise SystemExit(f"{name} has changed: update SWAPS in tools/directory.py ({times} matches for {old!r})")
    return text


def typefaces():
    """The pool as a page to read. Each voice is in a fixed mixed order, so neighbours in the list aren't lookalikes."""
    voices, scripts = defaultdict(list), defaultdict(list)
    for row in type_pick.shuffled(type_pick.pool(), "directory"):
        weights = row["weights"] if isinstance(row["weights"], str) else ",".join(map(str, row["weights"]))
        voices[row["voice"]].append(f"{row['name']}{'*' if row.get('reading') else ''} {weights}")
        for script in row["scripts"]:
            scripts[script].append(row["name"])
    lines = ["# Typefaces", "",
             "All are free on Google Fonts. The numbers are the weights that exist: ask for no others, or the fonts won't load. A star means it also reads well small.", "",
             "**Dealing.** Don't choose by taste from the whole list, because the same few would win every time. For each voice, count the letters in the product's name and in your one-line knack as you first wrote it, add them, "
             "divide by the number of faces in that voice, and start at the remainder plus one. Take that face and the next one. Skip any the project already uses. Do this for two voices, then keep the face that suits the headline.", "",
             "A starred face can do the whole page alone. If it has no star, pair it with a starred face from another voice and of a different kind, dealt the same way. Two similar serifs look like a mistake.", ""]
    for voice, about in type_pick.VOICES.items():
        lines += [f"## {voice} ({len(voices[voice])})", "", f"{about[0].upper()}{about[1:]}.", "", *(f"{i}. {face}" for i, face in enumerate(voices[voice], 1)), ""]
    lines += ["## Other scripts", "", *(f"- {script}: {', '.join(names)}" for script, names in sorted(scripts.items())), ""]
    return "\n".join(lines)


def contents():
    """Map each path in directory/ to its bytes."""
    text = {f"skills/nolookalike/{p.relative_to(SKILL).as_posix()}": swapped(p.relative_to(SKILL).as_posix(), p.read_text(encoding="utf-8"))
            for p in [SKILL / "SKILL.md", *sorted((SKILL / "references").glob("*.md"))]}
    text["skills/nolookalike/references/typefaces.md"] = typefaces()
    text["README.md"] = README
    text["LICENSE"] = (ROOT / "LICENSE").read_text(encoding="utf-8")
    text[".claude-plugin/plugin.json"] = json.dumps(json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8")), indent=2, ensure_ascii=False) + "\n"
    return {**{name: body.encode() for name, body in text.items()}, ".claude-plugin/icon.png": (ROOT / ".claude-plugin" / "icon.png").read_bytes()}


if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    for name, body in contents().items():
        (OUT / name).parent.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_bytes(body)
    print("Wrote directory/")
