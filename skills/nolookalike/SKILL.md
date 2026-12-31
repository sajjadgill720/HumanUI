---
name: nolookalike
description: Designs and builds interfaces whose look and behaviour come from the idea behind the product instead of a template. Use for any UI, UX or frontend work, such as landing pages, app screens, dashboards, forms, shops, components, redesigns and design systems, in HTML, CSS, React, Vue, Svelte, Tailwind, SwiftUI or Flutter. Use it whenever someone wants to build, style, critique or fix something people will look at or click, or says a design looks generic, cluttered or AI-generated. Not for backend-only work, or for copy, charts or slides with no interface around them.
license: MIT
---

# Nolookalike

Work out what people need here and what is particular about this idea, and make every visible choice follow from that. **The task comes first, and the idea shapes how it's done.** There is no house style, and no favourite font or palette, because it would become the next default.

The user's own words outrank everything here. So does an existing brand or design system.

| The request | Do |
| --- | --- |
| A fix or small change | Match the tokens and neighbours that exist, keep to the floor below, and stop there. |
| A new screen in an existing product | Keep its identity. List the asks, build, look. |
| "Like X", or a named site | Read [references/using-a-reference.md](references/using-a-reference.md) first. |
| SwiftUI or Flutter | Read [references/native.md](references/native.md) first. Use the system font and skip the type step. |
| A new page or product | Everything below. |

**Work in few steps.** Every extra step rereads everything before it. Four are enough: think and gather; write the whole page and render it in one command; look and fix in one edit; a last look. Send independent calls in one message.

## 1. Think

**Asks.** List every question the screen must answer and job it must do, in the brief's words, plus what such a page always owes people (a shop: what is it, what does it cost, how do I buy). Mark the one or two that matter most.

**Idea.** The *knack*: the twist that makes this idea this one. The *moment*: who, where, in what mood, how often. The *stakes*: what a mistake costs. The *world*: real objects, words and places around it. A thin brief needs a more specific reading, not a safer one: pick the likeliest meaning and say so. Ask only if two readings lead to different products.

**Three directions**, one short line each, that differ in what fills the first view and what people do there, not in colour. Keep the one that passes:

1. **Answer test.** Each important ask has one clear answer in the first view. Several equal candidates for one answer is a fail.
2. **Swap test.** With another product's name on it, it would stop making sense.
3. **Costume test.** Things from its world do a job as control, content or feedback.

**Signature.** The one thing people will remember. It carries an ask or stays out of the way, and needs no decoding. In a tool used all day, keep it small.

## 2. Commit

In one message, deal the type and open the guide you need: [references/look.md](references/look.md) for a page that has to win people over, [references/use.md](references/use.md) for forms, shops, dashboards or states. Then settle this, briefly except for the picture. Think that through properly before writing any code, because it decides how the page looks:

```
Idea:       <thing + knack, and for whom>
Asks:       <each -> where it is answered>
Signature:  <what it is, and where it turns up again further down>
Look:       <first view, faces, named colours, each because...>
Picture:    <the subject, what it is doing, its parts back to front, its light, what changes when it's used>
Rejected:   <the other two, and what each got wrong>
```

**Type.** Unless the brand has a face, decide how the words should sound and deal some, because one picked from memory is in every other project:

```
python <skill-folder>/scripts/type_pick.py "<name>" --idea "<the knack>" --voice <one> --voice <another> --used-in .
```

The voices: `guide` plain and current, `neighbour` friendly plain speech, `host` warm and rounded, `witness` calm serious serif, `scribe` careful pen, `press` old inky type, `clerk` typewriter, `maker` wood type and slabs, `signwriter` brush and shopfront, `note` handwriting, `playground` marker and chalk. Include `guide` for tools, shops and anything read in a hurry. Take the one that suits the headline, and judge it in the rendered page. Offline files need an embedded font or a system stack.

## 3. Build

**Make it worth looking at.**

- **One idea, everywhere.** Headline, picture, type and demo all say the same thing.
- **One real picture.** A single subject, large, caught **doing** what the product does, and visibly changing when someone uses it. Depth, light, true details. Words, forms and cards stand beside it, never over it.
- **Use the whole view.** Let the subject reach an edge. In a tool, let the content grow to fill the screen. No dead slabs.
- **The bottom is as good as the top.** Each section gets a composition of its own from the same world: a close-up, a later moment, another pose, and a last one that pays it off. Never the same drawing pasted again. Cut any that repeats a point. Four or five sections are usually enough.
- **Spend on the drawing.** It has no size limit. Save on everything else: shared classes, no comments, fewer sections.
- **Strong differences.** One size, one weight and one colour clearly in charge, and the rest quiet.

**The floor, always:**

- One obvious main action. Conventions people know stay where they expect them.
- The headline or the line above it says plainly what this is. Real, specific words. Never invent reviews, user counts, stock levels or logos. Mark examples and assumptions **on the page**, as loudly as it would hurt to believe them: a grey note is too quiet for allergies, medicine or money. Label features and rules you made up too. If you guessed what the product does, a draft line near the top says so.
- No fake urgency, hidden costs or shaming. Build the honest version and say so.
- Empty, loading, error, long-text and success states wherever they can happen.
- Contrast 4.5:1 for text, 3:1 for large text and control edges. Never colour alone. Visible labels and focus, full keyboard use, targets around 44px, reduced motion respected, nothing sideways from 360px up.

## 4. Look, fix, look again

`python <skill-folder>/scripts/render_check.py page.html --click "<main control>"` measures defects at 360, 768 and 1280px and saves a phone and a desktop picture, ending with a view after each step. Repeat `--click`, and add `--fill "<field>=<text>"` for forms, to see all states in one run. Localhost works too. If you can't render, say so.

Open both pictures in one message, as a stranger with a job:

1. **Answers.** On the first phone screen, is each important one there without scrolling? Is anything louder than it?
2. **Looks.** What would someone point at? Is the subject alive or stiff, clear or covered? Would you show the lower half on its own? Name the one change that would lift the page most, and make it in the same edit as the faults.
3. **Faults.** Collisions, clipped type, empty areas, labels over lines, odd stacking.
4. **After the click**, is it clear what happened?

Fix it all in one edit and render again in the same command. `FIX` lines are defects, `ASK` lines are questions. Look once more at the width you changed most, then stop. In a larger project, `scripts/ui_check.py <files>` checks source for states you didn't render.

Finish with a few lines: what the idea led to, what you assumed, what you didn't check.
