---
name: humanui
description: Designs and builds interfaces whose look and behaviour come from the specific idea behind the product instead of a default template. Use for any UI, UX or frontend work, including landing pages, web and mobile app screens, dashboards, components, onboarding, forms, checkout, design systems, redesigns, and styling in HTML, CSS, React, Vue, Svelte, Tailwind, SwiftUI or Flutter. Use it whenever the user asks to build, design, style, polish, critique or fix something people will look at or click, even if they never say "design", and when they complain that something looks generic, templated, cluttered, confusing or AI-generated. Not for backend-only work, or for writing copy, charts or slides with no interface around them.
license: MIT
---

# HumanUI

Given ten different briefs, a model tends to draw one design ten times. It goes straight from the request to styling, and styling with no reason behind it falls back on the average of everything it has seen. Swapping that average for a tasteful one only moves the problem.

So put a step in between. Work out what is particular about this idea, then make each visible decision follow from it. This skill has no house style and recommends no palette or favourite font, on purpose: any favourite becomes the next default. Typefaces are dealt from a large pool instead.

## Size the job first

| The request | What to do |
| --- | --- |
| A fix or small change in an existing interface | Read the tokens and neighbouring components, match them, and apply the quality floor (step 5). Skip the rest. |
| A new screen in an existing product | Inherit its identity. Do step 1 for this screen's job, then steps 5 and 6. |
| "Like X", "align with X", or any site the user names | Read [references/using-a-reference.md](references/using-a-reference.md) first. It says whether they want its knack or its look. |
| A new product, page or redesign | Do every step. |

The user's own words outrank everything here. If they ask for a purple gradient, build a good one. If a brand or design system exists, express the idea through it. If they name a site they like, learn from it openly; the tests in step 3 don't overrule their choice.

## 1. Read the idea

Answer these in a line each before thinking about appearance:

- **Thing.** What it does, in words a friend would use. "Tells you which of your clothes go together", not "AI style platform".
- **Knack.** The twist that makes this idea this idea. What would be lost if a competitor's screens were used instead?
- **Moment.** Who is using it, where, in what mood, how often, for how long, with which hand.
- **Stakes.** What it costs the person when they misread something or tap the wrong thing.
- **World.** The real objects, words, materials, places and rituals around the subject. Be concrete: "a chalk tally on a wall", not "sporty".
- **Expected.** The conventions these people already know and would be annoyed to lose.

**When the brief is thin, get more specific, not more neutral.** Take clues from the name, copy, repo and audience, choose the most plausible specific reading, say it in one sentence, and build that. A wrong but specific guess is easy for the user to correct. A generic one gives them nothing to react to. Ask only when two readings would lead to different products.

[references/reading-the-idea.md](references/reading-the-idea.md) has worked examples, including one category taken three ways. Read it for any new product or page.

## 2. Let the facts decide

Turn those answers into decisions, each with a "because":

| Fact | What it decides |
| --- | --- |
| Frequency and session length | Density, and how much the interface explains itself |
| Stakes | How much confirmation, how plain the language, how restrained the surprise |
| Mood and setting | Energy, contrast, target size, light or dark |
| What people compare or scan | Layout: table, feed, map, timeline, canvas, single focus |
| World | Vocabulary, colour, type character, shape, imagery |
| Expected | Which patterns stay completely conventional |

Then choose **one signature**: the single thing that makes the knack visible. The best ones do a job, such as a control, a way of arranging content, or a way of showing data. Decoration is the weakest kind. Put it where people first meet the product, at full scale, and keep the controls around it quiet. Quiet controls don't mean an empty page.

If a sentence like "warm, because it should feel friendly" would fit any product, it isn't a reason yet.

### Give it pull

Specific isn't enough if nobody would stop to look. For a page that has to win attention (landing page, shop, portfolio, launch), read [references/impact.md](references/impact.md) and choose a **route**: tool, subject, quantity, data, words, change or quiet. The route decides what fills the first view. Then:

- Open the project's images, data and working features and look at them. Use the most striking real thing it has.
- Say where the colour comes from. A flat page of one polite colour is the commonest way this skill's output fails, whether that colour is pink, gold, cream or sage.
- The opposite habit is a failure too. A giant cropped object on a saturated slab is one technique, not the answer to every brief.

Tools and screens used every day skip this. There, calm and speed are the attraction.

## 3. Draw three, keep one

The first direction is probably the category average, so don't start building it. Write three, one line each. They must differ in **structure**: what fills the first view, how the content is arranged, and what the person does first. The same page in three colours counts as one.

```
A: <what fills the view> / <arrangement> / <first action>
B: ...
C: ...
```

Then try to break each one:

- **Swap test.** Put a different product's name on it. If it still works, the design isn't about this idea.
- **Category test.** Is this what everyone in the category does (teal for health, dark for developers, pink or gold for gifts, cream and serif for anything "considered")? Keep it only if you can say why it serves these people.
- **Costume test.** Swap the theme: space for ocean, workshop for garden. If only the pictures change, the theme is a costume. Its objects should be the controls, the content or the feedback.
- **Mute test.** Hide the words. If what's left is a tint and some boxes, there is no design yet.
- **Sibling test.** You can't remember other conversations, so check what you can see: other pages in this folder, a `DESIGN.md`, earlier work in this chat. If this shares their skeleton without sharing their brand, change it. With nothing to compare, treat whatever came most easily (the palette, the typeface, headline on the left with a panel on the right, the section order) as the habit, and give it a reason or change it.

Keep the direction that best serves the person's moment, not the oddest one. If all three fail the same test, go back to step 1: the reading of the idea is too vague.

These tests are for directions you chose. Don't use them to talk the user out of a reference they chose. Aim the difference at expression: subject, composition, type, colour, voice. Keep navigation, forms and controls familiar, because novelty there costs people time.

## 4. Commit to a direction

Before coding, show the user this note, filled in:

```
Idea:       <thing + knack, one sentence>
For:        <person and moment>
Signature:  <the one memorable thing, and the job it does>
First view: <route, and what fills the screen>
Layout:     <structure, because...>
Type:       <who is talking; the three dealt; the one kept, because...>
Colour:     <named values and roles, because...>
Shape/motion: <because...>
Conventional: <what is deliberately ordinary>
Rejected:   <the other two, and what each got wrong>
```

**Type is where sameness hides.** In tests of this skill, pages with quite different ideas kept coming out in the same face, each with a reason written beside it. So don't pick from memory. Say who is talking, choose two or three voices they could have, and let the project's name deal the candidates from about 150 faces that show a human hand:

```
python <skill-folder>/scripts/type_pick.py "<product name>" --voice host --voice maker --used-in . --specimen type.html --text "<the real headline>"
```

Look at the specimen and choose from what was dealt. Read [references/type.md](references/type.md) for the voices, how to use a characterful face well, and other scripts. Skip this when the user or the brand already has a face. Fonts must reach everyone: "one HTML file" still allows a font link, unless it has to work offline or keep visitors' data from third parties. Then embed the font, or use a plain system stack and make the character with size, weight and spacing.

Keep it short and carry on building unless they asked to approve it first. If the project will have several screens and has no design notes, save it as `DESIGN.md` and tell them, so later screens stay consistent with this one.

## 5. Build

For SwiftUI or Flutter, read [references/native.md](references/native.md) first.

Work in this order, because each stage exposes problems the next would hide: real content, then hierarchy in plain greyscale, then type, colour, states, and motion last.

**The quality floor holds for every direction:**

- One obvious primary action per screen. The most important thing is the most visible.
- Real, specific content. Never invent testimonials, user counts, ratings, awards or client logos. Mark placeholders as placeholders.
- Empty, loading, error, long-content and success states, wherever they can occur.
- Body text contrast of 4.5:1 or more, 3:1 for large text and control edges. Never colour alone for meaning.
- Everything works by keyboard with visible focus. Touch targets around 44px. Labels stay visible when a field is filled.
- Fonts that every visitor gets: loaded, embedded, or a standard system stack.
- Works from 360px wide up with no sideways scrolling. `prefers-reduced-motion` is respected.
- Nothing that tricks people: no fake urgency, hidden costs, guilt-trip declines, or exits harder than entrances.

Read as needed:

- [references/craft.md](references/craft.md) for type, colour, spacing, layout, motion and imagery
- [references/usability.md](references/usability.md) for navigation, forms, states, commerce, dashboards, mobile and interface wording
- [references/product-lessons.md](references/product-lessons.md) for how real products solved specific problems. Borrow the reasoning and leave the look, unless the user asks for the look.

## 6. Look, fix, look again

1. **Render it.** `<skill-folder>/scripts/render_check.py page.html` needs Python 3 and Chrome, Edge or Chromium. It saves screenshots at 360, 768 and 1280px and measures what the browser really drew: contrast, sideways scrolling, unlabelled controls, small targets, text cut off. For a page on a dev server, open it in a browser you control and run `scripts/page_check.js` in the page. If you can't render, say so.
2. **Look at every screenshot yourself.** The script can't tell whether type collides, whether the order makes sense once columns stack, or whether the page is dull. Large display type and non-Latin scripts are often cut off.
3. **Use the main interaction once**, then look at what it left behind: messages covering headings, and changed states that can't be read.
4. **Cover the logo.** Could a stranger guess what this is and who it's for? If not, the signature is too quiet or the content too vague. For a page that needs pull, run the tests in [references/impact.md](references/impact.md).
5. **Compare it with [references/slop.md](references/slop.md)**: the usual tells, the "tasteful" second generation, and what to ask instead. Remove one decoration and see whether anything is lost.
6. **Check the source**: `<skill-folder>/scripts/ui_check.py <files or folders>`. It covers states and files the render didn't show.

In both scripts `FIX` lines are defects and `ASK` lines are questions: keep one if the direction note justifies it.

**Then fix what you found and render again.** Finish only when the last render came after the last change. A clean run doesn't mean the design is good, only that these particular mistakes are absent.

If the user says it looks generic, flat or ugly, don't answer with a new colour. Change what fills the screen and how it's arranged first.

Finish by telling the user, briefly, what the idea led you to do, what you assumed, and anything you didn't verify.
