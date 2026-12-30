---
name: humanui
description: Designs and builds interfaces whose look and behaviour come from the specific idea behind the product, so no two projects end up looking alike. Use for any UI, UX or frontend work, including landing pages, web and mobile app screens, dashboards, components, onboarding, forms, checkout, design systems, redesigns, and styling in HTML, CSS, React, Vue, Svelte, Tailwind, SwiftUI or Flutter. Use it whenever the user asks to build, design, style, polish, critique or fix something people will look at or click, even if they never say "design", and when they complain that something looks generic, templated, cluttered, confusing or AI-generated. Not for backend-only work, or for writing copy, charts or slides with no interface around them.
license: MIT
---

# HumanUI

Given ten different briefs, a model tends to draw one design ten times. It goes straight from the request to styling, and styling with no reason behind it falls back on the average of everything it has seen. Swapping that average for a tasteful one only moves the problem.

So put a step in between. Work out what is particular about this idea, then make each visible decision follow from it. This skill has no house style and no list of recommended fonts or palettes, on purpose: any such list becomes the next default.

## Size the job first

| The request | What to do |
| --- | --- |
| A fix or small change in an existing interface | Read the tokens and neighbouring components, match them, and apply the quality floor (step 5). Skip the rest. |
| A new screen in an existing product | Inherit its identity. Do step 1 for this screen's job, then steps 5 and 6. |
| A new product, page or redesign | Do every step. |

The user's own words outrank everything here. If they ask for a purple gradient, build a good one. If a brand or design system exists, express the idea through it.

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

Then choose **one signature**: the single thing that makes the knack visible. The best ones do a job, such as a control, a way of arranging content, or a way of showing data. Decoration is the weakest kind. Put it where people first meet the product and keep everything around it quiet.

If a sentence like "warm, because it should feel friendly" would fit any product, it isn't a reason yet.

## 3. Reject the first answer

Write your first direction in one line. It is probably the category average. Test it:

- **Swap test.** Put a different product's name on it. If it still works, the design isn't about this idea.
- **Category test.** Is this what everyone in the category does (teal for health, dark for developers, cream and serif for anything "considered")? Keep it only if you can say why it serves these people.
- **Costume test.** Swap the theme: space for ocean, workshop for garden. If only the pictures change, the theme is a costume. Its objects should be the controls, the content or the feedback.
- **Reuse test.** Have you used this palette, type pairing or page structure for other briefs, or earlier in this conversation? Change it.

Revise whatever failed. Aim the difference at expression: subject, composition, type, colour, voice. Keep navigation, forms and controls familiar, because novelty there costs people time.

## 4. Commit to a direction

Before coding, show the user this note, filled in:

```
Idea:       <thing + knack, one sentence>
For:        <person and moment>
Signature:  <the one memorable thing, and the job it does>
Layout:     <structure, because...>
Type:       <faces and roles, because...>
Colour:     <named values and roles, because...>
Shape/motion: <because...>
Conventional: <what is deliberately ordinary>
Rejected:   <the first idea, and which test it failed>
```

Keep it short and carry on building unless they asked to approve it first. If the project will have several screens and has no design notes, save it as `DESIGN.md` and tell them, so later screens stay consistent with this one.

## 5. Build

Work in this order, because each stage exposes problems the next would hide: real content, then hierarchy in plain greyscale, then type, colour, states, and motion last.

**The quality floor holds for every direction:**

- One obvious primary action per screen. The most important thing is the most visible.
- Real, specific content. Never invent testimonials, user counts, ratings, awards or client logos. Mark placeholders as placeholders.
- Empty, loading, error, long-content and success states, wherever they can occur.
- Body text contrast of 4.5:1 or more, 3:1 for large text and control edges. Never colour alone for meaning.
- Everything works by keyboard with visible focus. Touch targets around 44px. Labels stay visible when a field is filled.
- Works from 360px wide up with no sideways scrolling. `prefers-reduced-motion` is respected.
- Nothing that tricks people: no fake urgency, hidden costs, guilt-trip declines, or exits harder than entrances.

Read as needed:

- [references/craft.md](references/craft.md) for type, colour, spacing, layout, motion and imagery
- [references/usability.md](references/usability.md) for navigation, forms, states, commerce, dashboards, mobile and interface wording
- [references/product-lessons.md](references/product-lessons.md) for how well-known products solved specific problems. Borrow the reasoning, never the look.

## 6. Look at it, then check it

1. Render it and look, at about 375px, 1024px and 1280px wide. Check that nothing overlaps or is cut off (large display type and non-Latin scripts often are), and that the order still makes sense once columns stack. Use the main interaction once, then look at what it left behind: messages covering headings, and text in changed states that can't be read. If you can't render here, say so.
2. Cover the logo. Could a stranger guess what this is and who it is for? If not, the signature is too quiet or the content too vague.
3. Remove one decoration. If nothing is lost, leave it out.
4. Compare it with [references/slop.md](references/slop.md), which covers the usual generic tells, the "tasteful" second generation of them, and what to ask instead.
5. If Python 3 is available, run the checker that ships in this skill's folder:

   ```
   python <skill-folder>/scripts/ui_check.py <files or folders>
   ```

   `FIX` lines are defects. `ASK` lines are common tells: keep one if the direction note justifies it, otherwise change it. A clean run doesn't mean the design is good, only that these particular mistakes are absent.

Finish by telling the user, briefly, what the idea led you to do, what you assumed, and anything you didn't verify.
