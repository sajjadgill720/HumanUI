# HumanUI

A skill for Claude that designs interfaces from the idea behind the product, so two projects never end up looking like the same template.

![Three examples: a blue and yellow page with one large Urdu word on each side, a phone scorer with a strip of red tape, and a call list drawn as solar curves](docs/examples.png)

The same skill, given three briefs. [See the prompts and the reasoning](examples/README.md).

## What it does

Ask a model for ten interfaces and you tend to get one interface ten times. Style guides swap that look for another, and then everyone gets the new one.

This skill has no house style. It makes Claude:

1. **Read the idea**: what it is, its twist, who uses it and when, and what a mistake costs.
2. **Turn those facts into decisions**, each with a reason that wouldn't fit another product.
3. **Reject its first answer** if a competitor could use it unchanged.
4. **Build to a quality floor**: accessible, responsive, every state covered, no invented reviews or fake urgency.
5. **Look at the result**, then check it.

A vague prompt gets a more specific design, not a safer one. Claude states what it assumed so you can correct it. A small fix stays small: the skill tells Claude to match what's already there.

## Install

**As a Claude Code plugin:**

```
/plugin marketplace add sajjadgill720/HumanUI
/plugin install humanui@humanui
```

**By copying the folder.** Copy `skills/humanui` into:

- `~/.claude/skills/` to use it everywhere, or
- `.claude/skills/` inside one project to share it with your team.

**In the Claude website and apps.** Download [humanui.skill](https://github.com/sajjadgill720/HumanUI/raw/main/humanui.skill) and upload it where you manage skills.

## Use

Just ask for what you need. Claude picks the skill up for interface work:

> build the booking screen for my barber shop, most people book from Instagram on their phone

> this dashboard feels generic, fix it

To call it by name, type `/humanui`, or `/humanui:humanui` if you installed the plugin.

You'll get better results if you mention who it's for, when they use it, and what makes your idea different. If you have a brand or a design system, say so and it will be followed.

If you also use another design skill, such as Anthropic's `frontend-design`, both may load. They mostly agree, but keep one if you want predictable results.

## The checker

A small script finds defects and common generic tells. It needs Python 3.9 or later and nothing else. It's optional.

```
python skills/humanui/scripts/ui_check.py src/
python skills/humanui/scripts/ui_check.py contrast "#5b6470" "#ffffff"
```

`FIX` means wrong in any design, such as an image without alt text. `ASK` means a common default worth questioning. Keep it if you have a reason, and silence it with a comment: `ui-check-ignore: three-equal`.

It reads text and can't see. It misses overlapping elements, weak hierarchy and dull ideas, so look at the page as well.

## What's inside

```
skills/humanui/
  SKILL.md                    the process; loaded when the skill is used
  references/                 loaded only when needed
    reading-the-idea.md       from brief to decisions, with worked examples
    craft.md                  type, colour, layout, motion, imagery
    usability.md              navigation, forms, states, commerce, tools, wording
    slop.md                   generic tells and what to ask instead
    product-lessons.md        what known products solve, and how
  scripts/ui_check.py         the checker
  evals/                      four test prompts with pass criteria
examples/                     three finished pages and their reasoning
humanui.skill                 the skill in one file, for the Claude website and apps
docs/research.md              sources, observations and limits
tests/                        tests for the checker and the package
tools/package.py              rebuilds humanui.skill
.claude-plugin/               plugin and marketplace files
```

## Limits

- The examples were built and reviewed by the same model that wrote the skill. That shows the process works, but it isn't independent proof. The evaluation cases exist so you can test it: with a recent Claude Code, run `claude plugin eval . --allow-tools Write,Edit,Bash` inside `skills/humanui`. These are billed model runs.
- Taste still matters. Treat the result as a strong first draft from a thoughtful designer.
- It doesn't replace testing with real users or a full accessibility audit.

## Contributing

Reports of generic results are the most useful thing you can send. See [CONTRIBUTING.md](CONTRIBUTING.md), including the rule against adding recommended fonts and palettes.

## License

[MIT](LICENSE). Product names belong to their owners and appear only for commentary. No assets or code from them are included.
