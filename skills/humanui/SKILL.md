---
name: humanui
description: Designs and builds interfaces whose look and behaviour come from the idea behind the product instead of a template. Use for any UI, UX or frontend work, such as landing pages, app screens, dashboards, forms, shops, components, redesigns and design systems, in HTML, CSS, React, Vue, Svelte, Tailwind, SwiftUI or Flutter. Use it whenever someone wants to build, style, critique or fix something people will look at or click, or says a design looks generic, cluttered or AI-generated. Not for backend-only work, or for copy, charts or slides with no interface around them.
license: MIT
---

# HumanUI

Styling with no reason behind it falls back on the average of everything. So work out what people need here and what is particular about this idea, and make every visible choice follow from that. **The task comes first, and the idea shapes how it's done.** There is no house style, and no favourite font or palette is named, because it would become the next default.

The user's own words outrank everything here. So does an existing brand or design system.

| The request | Do |
| --- | --- |
| A fix or small change | Match the tokens and neighbours that exist, keep to the floor below, and stop there. |
| A new screen in an existing product | Keep its identity. List the asks, build, look. |
| "Like X", or a named site | Read [references/using-a-reference.md](references/using-a-reference.md) first. |
| SwiftUI or Flutter | Read [references/native.md](references/native.md) first. Use the system font and skip the type step. |
| A new page or product | Everything below. |

## 1. Think

**Asks.** List every question the screen must answer and job it must do, in the brief's words, plus what such a page always owes people (a shop: what is it, what does it cost, how do I buy). Mark the one or two that matter most.

**Idea.** The *knack*: the twist that makes this idea this one. The *moment*: who, where, in what mood, how often. The *stakes*: what a mistake costs. The *world*: real objects, words and places around it. A thin brief needs a more specific reading, not a safer one: use every part of the name, pick the likeliest meaning and say so. Ask only if two readings lead to different products.

**Three directions**, a line each, that differ in what fills the first view and what people do there, not in colour. Keep the one that passes:

1. **Answer test.** Each important ask has one clear answer in the first view. Several equal candidates for one answer is a fail.
2. **Swap test.** With another product's name on it, it would stop making sense.
3. **Costume test.** Things from its world do a job as control, content or feedback. They aren't dressing on the usual page.

**Signature.** The one thing people will remember. It carries an ask or stays out of the way, needs no decoding, and never replaces the thing being sold. In a tool used all day, keep it small.

## 2. Commit

Show this, then carry on building:

```
Idea:       <thing + knack, and for whom>
Asks:       <each -> where it is answered>
Signature:  <what it is, and where it turns up again further down>
Look:       <first view, faces, named colours, each because...>
Rejected:   <the other two, and what each got wrong>
```

**Type.** Don't pick from memory: that face is in every other project. Unless the brand has one, decide how the words should sound and deal some candidates:

```
python <skill-folder>/scripts/type_pick.py "<name>" --idea "<the knack>" --voice <one> --voice <another> --used-in . --specimen type.html --text "<the real headline>"
```

`--voices` describes all eleven. `guide` is the plain one: include it for tools, shops and anything read in a hurry. Look at the specimen, choose what reads easily and sounds right, and deal again if nothing does. Offline files need an embedded font or a system stack.

## 3. Build

For a page that has to win people over, read [references/look.md](references/look.md). For forms, shops, dashboards or states, see [references/use.md](references/use.md).

**Make it worth looking at.** Pages usually fail here by being correct and plain:

- **One idea, everywhere.** Headline, picture, type and demo all say the same thing. Someone who only looked, and didn't read, would get it.
- **Something is really drawn.** A subject with a clear outline, overlap, depth and small true details, big enough to matter. Three circles and a gradient isn't a picture.
- **Use the whole view.** Let the subject reach an edge or sit behind the words, without crossing them. In a tool, let the content grow to fill the screen. No dead slabs.
- **The bottom is as good as the top.** Each section gets a composition of its own from the same world: the signature continued, a detail up close, a real result. If it has nothing to show or repeats a point, cut it. A page can be rich and still too long.
- **Strong differences.** One size, one weight and one colour clearly in charge, and the rest quiet.

**The floor, always:**

- One obvious main action. Conventions people know stay where they expect them.
- Real, specific words. Never invent reviews, user counts, stock levels or logos. Mark examples and assumptions **on the page**, as loudly as it would hurt to believe them: a grey note is too quiet for allergies, medicine or money.
- No fake urgency, hidden costs or shaming. Build the honest version and say so.
- Empty, loading, error, long-text and success states wherever they can happen.
- Contrast 4.5:1 for text, 3:1 for large text and control edges. Never colour alone. Visible labels and focus, full keyboard use, targets around 44px, reduced motion respected, nothing sideways from 360px up.

## 4. Look, fix, look again

`python <skill-folder>/scripts/render_check.py page.html` saves screenshots at 360, 768 and 1280px and measures defects. It takes a localhost address too. If you can't render, say so.

Open every screenshot as a stranger with a job:

1. **Answers.** On the first phone screen, is each important one there without scrolling? Is anything louder than it?
2. **Looks.** What would someone point at? Then the lower half: would you be proud to show it on its own?
3. **Faults.** Collisions, clipped type, empty areas, labels over lines, odd stacking.
4. **Use** the main control once and look at what it left behind.

Fix it all in one pass and render again. `FIX` lines are defects, `ASK` lines are questions. Two rounds is normal; a third is only for a defect. `scripts/ui_check.py <files>` checks source for states you didn't render.

Finish with a few lines: what the idea led to, what you assumed, what you didn't check.
