# Look

For pages that have to win attention, and for anything that came out plain or generic. None of it outranks the asks.

## What fills the first view

Consider two of these before choosing. Don't take the first by habit.

| Route | Right when | How it fails |
| --- | --- | --- |
| **Tool** | Trying it is the best argument | A bare form with nothing coming back |
| **Subject** | The thing itself is striking | A stock picture of the category |
| **Quantity** | Range is the argument | Repeated or invented filler |
| **Data** | It shows what people couldn't see before | Needs a key; no plain answer beside it |
| **Words** | The idea is a voice or an argument | A slogan set large |
| **Change** | It turns one thing into another | A slider over two similar pictures |
| **Quiet** | Trust, grief, health, money | Emptiness with an excuse |

Strong pages often join two: a drawn subject that is also the control people use.

## With no photos

Draw it in code, and spend real effort: this is usually what decides whether a page looks made or generated.

- Start from the outline. Filled in black, would you know what it is?
- Give it a verb. A thing at rest is an icon; a thing in the middle of its job is a picture. Tilt, reach, gaze, weight and an open or shut part do more than extra detail.
- Build it from separate parts in code, so parts can move and the same subject can be posed, cropped and lit differently further down.
- Two or three large shapes first, then detail inside them. Whatever stands behind is paler, simpler and doesn't touch the subject's outline.
- Work in three depths: something near and cropped, the subject, and a quieter distance.
- Pick one light direction and give every shape a lighter and a darker side.
- Repeat with variation. Draw anything that comes in numbers with a loop over a few different outlines, changing size, angle and colour. A row of identical copies looks like clip art.
- Add the few details only this subject has, the ones someone who knows it would look for.
- Join it to the page. It stands on an edge, passes behind a panel or answers a control. It doesn't float in a box.
- Look at it at full size. Fix things that float, gaps between joints and lines through text.

If the user has pictures, open every one first. The best is often there already, shown too small. If a real photo is essential, leave a marked space of the right size and say which photo.

## Composition

- Decide the first thing seen, then two or three second things. Everything else is third.
- Set headline lines by meaning, so the break helps. Big type is tighter and closer-spaced than small type.
- Give the page a rhythm: a full section, a quiet one, a dense one. The same padding, heading and background each time makes a list.
- Use space, alignment and lines before boxes. A card is for a thing you can open, move or compare.
- Put a few strong edges in line, and break one on purpose.
- Vary corner radius by role. Shadow is for things that sit above others.
- Design the phone separately: choose what comes first instead of stacking the desktop.

## Colour

- Take it from the subject, brand or setting, and be able to say which.
- Give each a job. The action colour is only for actions.
- Decide proportion: one colour flooding the view is a different idea from that colour on one button. A large area needs something happening in it.
- Light or dark follows from where it's used. Dark is a second design, with contrast checked again.

## Type

- The characterful face speaks once or twice, at 24px or more. A plain one does the reading, forms, tables and buttons.
- Load the weights you use. A face with one weight needs `font-weight: 400` on headings, or the browser fakes a bold.
- Handwriting is for words a person would write by hand.
- Numbers that line up need `tabular-nums` and lining figures.
- Urdu readers expect Nastaliq (Noto Nastaliq Urdu, Gulzar) for anything with feeling, with a line height near 2, and Naskh for small interface text. Whatever the script, set a real sentence and look for missing letters.

## Motion

It answers "what just happened?" or "where did that go?". Presses respond within 100ms, most changes take 120 to 350ms.

**When they ask for animation**, give them plenty, in few places:

- Let scrolling drive the subject: it opens, turns, assembles or travels over one to three scenes, which count as sections. The rest stays quiet.
- Simple moves in CSS: `animation-timeline: view()` inside `@supports`. Jointed or timed parts in one `requestAnimationFrame` loop, started by `IntersectionObserver`. A library only for several pinned scenes.
- Hide things for an entrance only once the script runs, or a failed script leaves a blank page.
- Smooth scrolling: `scroll-behavior: smooth` for links within the page, with `scroll-margin-top`. If they ask for smooth scrolling by name, ease the mouse wheel too. Never take over touch, the keyboard or the scrollbar.
- On phones: move only `transform` and `opacity`. Don't animate blur, filters, shadows or size. Draw canvas at 2x at most and 30 frames a second, and stop loops off screen or in a hidden tab.
- Aim for 60 frames a second, and at least 30 with the processor slowed four times. Below that, drop particles, then blur, then parallax.
- With reduced motion, show the finished state.

## Signs a choice was skipped

Nothing here is banned. If you have a real reason, keep it.

- **Template.** Indigo gradient; centred headline with two buttons; three equal icon cards; one radius and shadow on everything; emoji icons; the same fade-up on every section; four stat cards.
- **Tasteful template.** Cream, serif and terracotta; near-black with one neon; hairline newspaper; small capitals over every heading; 01 / 02 / 03 with no order; one word in italics or colour; monospace labels.
- **Polite and empty.** One flat colour, a heading and a form. The best artwork sits small, further down.
- **Loud.** A giant cropped object with heavy type over it, and every section a new saturated slab.
- **Clever.** A chart to decode before choosing, or ordinary things renamed to fit the theme.
- **Words.** Seamless, elevate, unlock, effortless; "not just X, it's Y"; a headline that fits any product.

To cure it, fix the content first, then the structure, then the signature, and only then type and colour. When a user says it's generic, flat or ugly, they mean the composition, even if they name a colour: change what fills the screen too.
