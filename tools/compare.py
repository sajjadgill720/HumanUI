"""Does the skill make different ideas look different? Build the same briefs with and without it.

    python tools/compare.py results/            build, photograph, and write a blind sheet
    python tools/compare.py results/ --model opus --briefs my-briefs.json

`claude plugin eval` scores one page at a time. This puts pages side by side, because sameness
only shows between pages. Every brief is the same kind of page, so any difference has to come from the idea.

THESE ARE BILLED MODEL RUNS: two per brief. Finished pages are kept, so running again only fills gaps.
Open results/blind.html, or send it to someone who doesn't know the skill, before opening key.json.
"""
import argparse
import html
import json
import os
import random
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "skills" / "nolookalike" / "scripts"
BRIEFS = {
    "lantern": "make a landing page for my app, it's called Lantern Row",
    "honey": "landing page for our honey. 40 hives on city rooftops, each jar comes from one roof and you can see which",
    "invoice": "landing page for my invoicing app for plumbers and electricians who agree the price on the doorstep",
}
# "Self-contained" would push every page onto the few fonts all computers share, and hide differences in type.
ENDING = ". One file called index.html in the current folder. It will be online, so web fonts are fine. Don't ask me anything, just build it."


def build(claude, model, out, name, brief, arm):
    folder = out / arm / name
    if (folder / "index.html").exists():
        return f"{arm}/{name}: kept"
    folder.mkdir(parents=True, exist_ok=True)
    # Leaving out user settings keeps the tester's own skills out of both arms.
    command = [claude, "-p", brief + ENDING, "--model", model, "--setting-sources", "project", "--permission-mode", "acceptEdits",
               "--output-format", "json", "--allowedTools", "Read", "Write", "Edit", "Glob", "Grep", "Skill",
               "Bash(python *render_check.py*)", "Bash(python *ui_check.py*)", "Bash(python *type_pick.py*)"]
    if arm == "with":
        command += ["--plugin-dir", str(ROOT)]
    try:
        done = subprocess.run(command, cwd=folder, capture_output=True, timeout=1500, stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return f"{arm}/{name}: timed out"
    (folder / "run.json").write_bytes(done.stdout or done.stderr)
    return f"{arm}/{name}: {'built' if (folder / 'index.html').exists() else 'NO PAGE, see run.json'}"


def photograph(out, name, arm):
    page = out / arm / name / "index.html"
    if page.exists():
        done = subprocess.run([sys.executable, str(SCRIPTS / "render_check.py"), str(page), "--out", str(page.parent / "shots"), "--json"],
                              capture_output=True, encoding="utf-8")
        if done.stdout:
            (page.parent / "measured.json").write_text(done.stdout, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("out")
    parser.add_argument("--model", default="sonnet")
    parser.add_argument("--claude", default=os.environ.get("CLAUDE_CODE_EXECPATH") or shutil.which("claude"))
    parser.add_argument("--briefs", help="JSON file: {name: brief}")
    parser.add_argument("--jobs", type=int, default=3)
    options = parser.parse_args()
    if not options.claude:
        sys.exit("Claude Code not found. Pass --claude.")
    briefs = json.loads(Path(options.briefs).read_text(encoding="utf-8")) if options.briefs else BRIEFS
    out = Path(options.out).resolve()
    pairs = [(name, arm) for name in briefs for arm in ("with", "without")]
    with ThreadPoolExecutor(options.jobs) as pool:
        for line in pool.map(lambda p: build(options.claude, options.model, out, p[0], briefs[p[0]], p[1]), pairs):
            print(line, flush=True)
    with ThreadPoolExecutor(2) as pool:  # each one already runs three browsers
        list(pool.map(lambda p: photograph(out, *p), pairs))

    ready = [n for n in briefs if all((out / arm / n / "shots" / f"{n}-1280.png").exists() for arm in ("with", "without"))]
    arms = ["with", "without"]
    random.shuffle(arms)
    rows = ""
    for letter, arm in zip("AB", arms):
        rows += f"<h2>Set {letter}</h2><div>"
        for name in ready:
            copy = out / "blind" / f"{letter}-{name}.png"
            copy.parent.mkdir(exist_ok=True)
            shutil.copyfile(out / arm / name / "shots" / f"{name}-1280.png", copy)
            rows += f'<figure><img src="blind/{copy.name}" alt="Set {letter}: {html.escape(name)}"><figcaption>{html.escape(briefs[name])}</figcaption></figure>'
        rows += "</div>"
    (out / "blind.html").write_text(f"""<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Blind comparison</title><style>body{{font:16px/1.5 system-ui;margin:24px}}div{{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:16px}}
figure{{margin:0}}img{{width:100%;border:1px solid #767676}}</style><h1>Which set looks like one designer repeating themselves?</h1>
<ol><li>In which set could you swap the pictures' names and not notice?</li><li>In which set does each page fit its brief better?</li>
<li>Which page would you stop at?</li></ol>{rows}</html>""", encoding="utf-8")
    (out / "key.json").write_text(json.dumps(dict(zip("AB", arms))), encoding="utf-8")
    print(f"\nCompared {len(ready)} of {len(briefs)} briefs. Open {out / 'blind.html'} before key.json.")


if __name__ == "__main__":
    main()
