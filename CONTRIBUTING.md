# Contributing

Thanks for helping. The best contributions start with a real result: a prompt, what came out, and what was wrong with it.

## The one unusual rule

**Don't recommend a favourite font, palette, theme or layout.** Models copy examples. A list of ten lovely typefaces turns into the same three in every project, which is the problem this skill exists to fix. That's why typefaces come from a large pool and are dealt by the project's name: a face joins the pool in `tools/build_fonts.py`, and is never praised in the text. Teach a way to choose, not a choice. A test rejects hex colours in the skill's text.

**Keep it light.** The skill was cut from about 9,900 words to 3,400 in 0.5.0, because builds weren't opening most of it. A test stops it growing past 4,000. To add a rule, remove a weaker one.

## What goes where

| You want to | Edit |
| --- | --- |
| Change the process | `skills/nolookalike/SKILL.md` (loaded every time) |
| Add know-how for one area | The matching file in `references/` (loaded only when needed) |
| Name a new tell | `references/look.md`, under "Signs a choice was skipped" |
| Add a product lesson | `docs/product-lessons.md`, with the source and date in `docs/research.md` |
| Detect something automatically | `scripts/ui_check.py`, plus one failing and one passing case in `tests/test_ui_check.py` |
| Add or move a typeface | `tools/build_fonts.py`, then run it (needs the internet) |
| Add a reference file | Link it from `SKILL.md` and say when to read it |
| Measure something in the drawn page | `scripts/page_check.js`, plus a case in `tests/test_render_check.py` |

A checker rule is `FIX` only when it's wrong in every design. Matters of taste are `ASK`.

## Before a pull request

```
python tools/package.py
python tools/directory.py
python -m unittest discover tests
python skills/nolookalike/scripts/ui_check.py examples
python tools/install.py
```

These need only Python 3.9 or later. The first two rebuild `nolookalike.skill` and `directory/`, and a test fails if either is out of date. The last copies the skill into your own `~/.claude/skills`, so what you use is what you tested. Edit here, never there. If you changed the skill's instructions, also run at least two very different prompts with and without your change, and attach screenshots. `python tools/compare.py results/` does this for three briefs and makes a blind sheet (billed model runs). The question is whether the results differ *from each other*, as well as whether each one looks good.

Update `CHANGELOG.md`. For a release, change the version in `.claude-plugin/plugin.json` to match.

Be kind, criticise the work and not the person. By contributing you agree that your work is released under the [MIT License](LICENSE).
