# Nolookalike

A skill for Claude that designs interfaces from the idea behind the product, instead of from a template.

![Three examples: a blue and yellow page with one large Urdu word on each side, a phone scorer with a strip of red tape, and a call list drawn as solar curves](docs/examples.png)

The same skill, given three briefs. [See the prompts and the reasoning](examples/README.md).

## What it does

Ask a model for ten interfaces and you tend to get one interface ten times. Style guides swap that look for another, and then everyone gets the new one.

This skill has no house style. It makes Claude:

1. **List what people need from the screen**, then read the idea: its twist, who uses it and when, and what a mistake costs.
2. **Draw three different structures and keep one.** It has to answer those needs clearly first, and only then be one a competitor couldn't use unchanged.
3. **Commit out loud**: a short note with a reason for each choice, so you can correct it early.
4. **Build to a quality floor**: accessible, responsive, every state covered, no invented reviews or fake urgency.
5. **Look at the result in a real browser**, fix what's wrong, and look again.

A vague prompt gets a more specific design, not a safer one. Claude states what it assumed so you can correct it. A small fix stays small: the skill tells Claude to match what's already there.

## Install

**As a Claude Code plugin:**

```
/plugin marketplace add sajjadgill720/Nolookalike
/plugin install nolookalike@nolookalike
```

**By copying the folder.** Copy `skills/nolookalike` into:

- `~/.claude/skills/` to use it everywhere, or
- `.claude/skills/` inside one project to share it with your team.

**In the Claude website and apps.** Download [nolookalike.skill](https://github.com/sajjadgill720/Nolookalike/raw/main/nolookalike.skill) and upload it where you manage skills.

## Use

Just ask for what you need. Claude picks the skill up for interface work:

> build the booking screen for my barber shop, most people book from Instagram on their phone

> this dashboard feels generic, fix it

To call it by name, type `/nolookalike`, or `/nolookalike:nolookalike` if you installed the plugin.

You'll get better results if you mention who it's for, when they use it, and what makes your idea different. If you have a brand or a design system, say so and it will be followed.

If you also use another design skill, such as Anthropic's `frontend-design`, both may load. They mostly agree, but keep one if you want predictable results.

## Typefaces with a human hand

Pens, brushes, ink and wood type, in voices from *scribe* to *playground*, plus *guide*, a plain one for tools and shops. The project's name and idea decide which are dealt, so your next project doesn't look like your last one:

```
python skills/nolookalike/scripts/type_pick.py --voices
python skills/nolookalike/scripts/type_pick.py "<name>" --idea "<what is particular about it>" --voice <one> --voice <another> --specimen type.html
```

All are free on Google Fonts. Pages that use them load from Google unless you ask for the fonts to be embedded.

## The checkers

Both are optional and useful without Claude. They need Python 3.9 or later and no packages.

**See and measure the page.** Uses the Chrome, Edge or Chromium you already have:

```
python skills/nolookalike/scripts/render_check.py page.html
python skills/nolookalike/scripts/render_check.py http://localhost:3000/pricing
```

It saves screenshots at 360, 768 and 1280px and measures what was drawn: contrast, sideways scrolling, cut-off or covered text, fields and buttons with no name, small targets, broken images. You can also paste `scripts/page_check.js` into any browser console.

**Read the source.** Finds defects and common generic tells:

```
python skills/nolookalike/scripts/ui_check.py src/
python skills/nolookalike/scripts/ui_check.py contrast "#5b6470" "#ffffff"
```

`FIX` means wrong in any design, such as an image without alt text. `ASK` means a common default worth questioning. Keep it if you have a reason, and silence it with a comment: `ui-check-ignore: three-equal`.

Neither can judge hierarchy or a dull idea, and text on pictures has to be checked by eye. Neither reads Swift or Dart.

## What's inside

```
skills/nolookalike/
  SKILL.md                    the process; loaded when the skill is used
  references/                 loaded only when needed
    look.md                   what fills the view, drawing without photos, colour, type, generic tells
    use.md                    forms, states, buying, tools, phones, wording, accessibility
    using-a-reference.md      learning from a site the user names
    native.md                 SwiftUI and Flutter
  scripts/render_check.py     screenshots and measurements in a real browser
  scripts/type_pick.py        deals typefaces from a pool of 177
  scripts/page_check.js       the measurements, for any browser
  scripts/ui_check.py         the source checker
  evals/                      test prompts with pass criteria
examples/                     three finished pages and their reasoning
nolookalike.skill                 the skill in one file, for the Claude website and apps
docs/research.md              sources, observations and limits
tests/                        tests for the checker and the package
tools/                        package, install, and compare with and without the skill
.claude-plugin/               plugin and marketplace files
```

## Limits

- The examples were built and reviewed by the same model that wrote the skill. That shows the process works, but it isn't independent proof. The evaluation cases exist so you can test it: with a recent Claude Code, run `claude plugin eval . --allow-tools Write,Edit,Bash` inside `skills/nolookalike`. These are billed model runs, and need macOS or Linux: on Windows the runner (checked in 2.1.358) refuses to give a case a shell.
- In a [small test](docs/research.md#does-it-make-a-difference) of three briefs, pages built with the skill were more specific and more usable, and took about twice as long. Typefaces repeated until version 0.3.0 began dealing them from a pool; in a rerun all three differed.
- In [three blind rounds](docs/research.md#blind-comparisons-with-another-skill) against no skill and Anthropic's `frontend-design`, version 0.3.0 came last, 0.4.0 roughly tied, and 0.5.0 came first in 8 of 9 rankings. Each round was three briefs, one build each, with AI judges, so it's a good sign and not proof. Builds with 0.5.0 took about twice as long as `frontend-design`. [0.6.0 cut that](docs/research.md#cutting-the-cost) but looked slightly worse. 0.7.0 [won the looks back](docs/research.md#rounds-four-and-five-winning-back-the-looks), ahead of 0.5.0 in 7 of 9 rankings, at close to 0.5.0's cost. The finished 0.7.0 hasn't been compared with `frontend-design` directly.
- Taste still matters. Treat the result as a strong first draft from a thoughtful designer.
- It doesn't replace testing with real users or a full accessibility audit.

## Contributing

Reports of generic results are the most useful thing you can send. See [CONTRIBUTING.md](CONTRIBUTING.md), including the rule against adding recommended fonts and palettes.

## License

[MIT](LICENSE). Product names belong to their owners and appear only for commentary. No assets or code from them are included.
