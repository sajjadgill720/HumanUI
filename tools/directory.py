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
4. Builds to a quality floor: accessible, responsive, every state covered.
5. Looks at the result in a browser when Claude has one, and fixes what's wrong.

It has no house style, and no favourite font or palette.

## Use

Ask for what you need, and mention who it's for and what makes it different. For example: "build the booking screen for my barber shop, most people book from Instagram on their phone", or "this dashboard feels generic, fix it". If you have a brand or a design system, say so and it will be followed.

It works for landing pages, app screens, dashboards, forms, shops and components, in HTML, CSS, React, Vue, Svelte, Tailwind, SwiftUI and Flutter.

## What it runs and sends

This edition is written instructions only. It contains no scripts, connects to no service, and collects nothing. Pages it makes usually load fonts from Google Fonts, unless you ask for them to be embedded.

The full version, in the GitHub repository this plugin comes from, adds tools that choose typefaces and measure the finished page, along with example pages and test results. The results published there were measured with the full version, not this one. Use one or the other, not both.

## License

MIT
"""

SWAPS = {
    "SKILL.md": [
        ("render every width in one command", "render every width in one go"),
        ("deal the type and open your guide", "shortlist the typefaces and open your guide"),
        (re.compile(r"\*\*Type\.\*\*.*?(?=Offline files need)", re.S),
         "**Type.** Unless the brand has a face, choose as an experienced developer would: the mood first, then what the text has to do, then three real candidates compared in the page's own words. "
         "A face picked from memory is in every other project. Follow [references/typefaces.md](references/typefaces.md). "),
        (re.compile(r"`python <skill-folder>/scripts/render_check\.py.*?(?=If you can't render, say so\.)", re.S),
         "Render the page with the browser you have, at 360, 768 and 1280px wide. Picture the phone and the desktop from top to bottom, then after each main control is used and each form is filled in. "
         "Measure what a picture can't show: text contrast, sideways scrolling, target sizes, fields and buttons without a name. "),
        ("Open both pictures in one message", "Look at the pictures together"),
        ("Fix it all in one edit and render again in the same command. `FIX` lines are defects, `ASK` lines are questions. ", "Fix it all in one edit and render again. "),
        (re.compile(r" In a larger project, `scripts/ui_check\.py <files>` checks source for states you didn't render\."), ""),
    ],
    "references/look.md": [("inside `@supports`", "inside a supports query")],
    "references/native.md": [("`@ScaledMetric`", "The ScaledMetric property wrapper"),
                             (r"`@Environment(\.accessibilityReduceMotion)`", "The accessibilityReduceMotion environment value"),
                             ("`ui_check.py` and `render_check.py` don't read Swift or Dart. Look at", "Look at"),
                             ("Run `flutter analyze` and look at", "Run Flutter's own analyzer and look at"),
                             ("`MediaQuery.textScalerOf(context)`", "text scaler, from MediaQuery"),
                             ("`MediaQuery.disableAnimationsOf(context)`", "Whether MediaQuery says to disable animations")],
}


def swapped(name, text):
    for old, new in SWAPS.get(name, []):
        text, times = old.subn(lambda _: new, text) if isinstance(old, re.Pattern) else (text.replace(old, new), text.count(old))
        if times != 1:
            raise SystemExit(f"{name} has changed: update SWAPS in tools/directory.py ({times} matches for {old!r})")
    return text


def plain(text):
    """Say it without code. The directory refuses an update to a plugin whose text has code blocks, commands or web addresses.
    Without code marks an @ name reads as a mention of a file, which it also refuses, so SWAPS rewords those."""
    def points(block):
        lines = re.findall(r"^(\w+): +<(.+)>$", block[1], re.M)
        if len(lines) != len(block[1].strip().splitlines()):
            raise SystemExit("A code block in the skill isn't a list of 'Name: <what goes here>': update plain() in tools/directory.py")
        return "\n".join(f"- **{name}:** {what.replace(' -> ', ', and ')}" for name, what in lines) + "\n"
    return re.sub(r"^```\n(.*?)^```\n", points, text, flags=re.S | re.M).replace("`", "")


MOODS = """| The mood | Look in |
| --- | --- |
| Plain, quick to read, busy tools | guide, neighbour |
| Futuristic, technical, precise | engineer, guide |
| Calm, trusted, serious | witness, guide |
| Warm, welcoming | host, neighbour |
| Elegant, literary, ceremonial | scribe, witness |
| Old, historic, bookish | press, clerk |
| Official, dry, on the record | clerk, guide |
| Loud, proud, local | signwriter, maker |
| Sturdy, made by hand | maker, host |
| Playful, for children | playground, signwriter |
| Private, personal | note, neighbour |"""

STEPS = """# Choosing typefaces

1. **Mood.** Use the mood the user asked for. If they gave none, take it from the moment and the stakes. Stay in that row of the table.
2. **The job.** How small will it be read, and how much of it? Are there prices or tables? Which languages? Interfaces and paragraphs need a starred face with a regular and a bold. Most products are well served by one starred face from *guide* or *neighbour* for everything small, with character only in the headline.
3. **The shape.** Narrow suits long headlines and phones. Wide suits a few words.
4. **Shortlist three**, from both voices in the row. Leave out the first one you thought of, any already in this project, and any without the weights or language you need.
5. **Pair.** A starred face can do the whole page alone. Give any other a starred partner of a different kind, because two similar faces look like a mistake. Two families at most.
6. **Compare in real words.** Put the real headline, a price and a sentence in all three on a small page, and render it together with the page's first render. Which shows the mood at a glance? How do the lines break on a phone? Can you tell l, I and 1 apart, and 0 from O? Keep the best, and change the page in the same edit as its other fixes.
7. **Load it well.** Only the weights you use, `display=swap`, and a fallback of the same kind. Never bold a face that has one weight. Line up prices with `tabular-nums`.

"""


def typefaces():
    """A way to choose, then every face by voice and width. The order within a group is mixed but fixed, so no favourite comes first."""
    extra = json.loads((ROOT / "tools" / "directory_fonts.json").read_text(encoding="utf-8"))
    about = {"guide": type_pick.VOICES["guide"], "engineer": "square, measured letters; instruments, machines, the future", **type_pick.VOICES}
    voices, scripts = defaultdict(lambda: defaultdict(list)), defaultdict(list)
    for row in type_pick.shuffled(type_pick.pool() + extra["engineer"], "directory"):
        weights = row["weights"] if isinstance(row["weights"], str) else ", ".join(map(str, row["weights"]))
        width = extra["widths"][row["name"]]
        voices[row["voice"]]["Narrow" if width < 1150 else "Wide" if width > 1350 else "Even"].append(f"{row['name']}{'*' if row.get('reading') else ''} ({weights})")
        for script in row["scripts"]:
            scripts[script].append(row["name"])
    lines = [STEPS + MOODS, "", "## The faces", "", "All are free on Google Fonts. A star means it reads well small. The numbers are the weights that exist: ask for no others, or the fonts won't load.", ""]
    for voice, meaning in about.items():
        lines += [f"### {voice}", "", f"{meaning[0].upper()}{meaning[1:]}.", "", *(f"- {width}: {', '.join(voices[voice][width])}" for width in ("Narrow", "Even", "Wide") if voices[voice][width]), ""]
    lines += ["## Other scripts", "", *(f"- {script}: {', '.join(names)}" for script, names in sorted(scripts.items())), ""]
    return "\n".join(lines)


def contents():
    """Map each path in directory/ to its bytes."""
    text = {f"skills/nolookalike/{p.relative_to(SKILL).as_posix()}": swapped(p.relative_to(SKILL).as_posix(), p.read_text(encoding="utf-8"))
            for p in [SKILL / "SKILL.md", *sorted((SKILL / "references").glob("*.md"))]}
    text["skills/nolookalike/references/typefaces.md"] = typefaces()
    text["README.md"] = README
    text = {name: plain(body) for name, body in text.items()}
    text["LICENSE"] = (ROOT / "LICENSE").read_text(encoding="utf-8")
    manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
    # The directory refuses an update whose name, displayName or author differs from the live version's.
    manifest["author"] = {"name": "Nolookalike contributors"}
    text[".claude-plugin/plugin.json"] = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    return {**{name: body.encode() for name, body in text.items()}, ".claude-plugin/icon.png": (ROOT / ".claude-plugin" / "icon.png").read_bytes()}


if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    for name, body in contents().items():
        (OUT / name).parent.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_bytes(body)
    print("Wrote directory/")
