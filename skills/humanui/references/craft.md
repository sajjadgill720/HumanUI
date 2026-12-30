# Craft

How to carry out a direction well. Numbers here are starting points that usually work. Leave them when the idea gives you a reason.

Contents: [Hierarchy](#hierarchy) · [Type](#type) · [Colour](#colour) · [Space and layout](#space-and-layout) · [Shape and depth](#shape-and-depth) · [Motion](#motion) · [Images and icons](#images-and-icons) · [Tokens](#tokens)

## Hierarchy

- Rank everything on the screen before styling it: one first thing, two or three second things, the rest third. If everything is emphasised, nothing is.
- Change one property strongly before changing three weakly. Size, weight, colour and space each work alone.
- Quieten the surroundings before making the main thing louder.
- Squint, or blur a screenshot. What survives should be what matters.
- Navigation and other frame elements should recede behind the content people came for.

## Type

Type carries most of a product's character, so choose it from the idea, not from habit.

- Start from how the words should sound (a coach, a ledger, a label, a letter), then look for a face that speaks that way. Consider width, weight and x-height, as well as serif or sans.
- One family used with conviction beats two that nearly match. If you use two, make the contrast obvious and give each a job.
- Name three candidates of different kinds before choosing, such as a slab, a humanist sans and a wide grotesque. The face that comes to mind first is the one every other page got.
- Decide how the face reaches the visitor: loaded from a font service, embedded in the file, or already on every device. A face that only Windows or only Apple devices have is no choice at all, because everyone else sees the fallback. Look at the fallback once.
- If you can't load a font, make the difference with size, weight, case, spacing, setting and lettering drawn as SVG. Don't reach for the one unusual face installed on this machine.
- System fonts are a respectable choice for tools, for slow connections and for native feel. Choose them on purpose.
- Check that the face covers the languages needed. Urdu, Arabic, Hindi or Vietnamese text needs a real companion face, extra line height, and right-to-left layout where relevant.
- Use a few clearly separate sizes. Dense tools need small steps (about 1.125 to 1.2). Expressive pages can take large ones (1.333 and up).
- Body text is usually 16px or more. Below 12px is for rare incidental labels, never for things people need.
- Line length 45 to 75 characters. Line height about 1.5 for body, tighter as size grows.
- Large type often wants slightly tighter tracking, small capitals slightly looser. Leave body text alone.
- Tabular figures wherever numbers line up or change in place.
- Load only the weights you use, with a fallback of similar proportions so text doesn't jump.

## Colour

- Give each colour a job before giving it a value: surface, text, quiet text, line, action, plus status colours if needed.
- Source the hue from the subject's world, the brand or the content. When photos or covers are colourful, let the interface go quiet.
- Neutrals carry most of the screen, so choose them too. A slight tint toward the main hue ties a palette together. Pure grey is also a choice.
- A large area of colour needs something happening in it: light falling across it, a second depth of the same hue, texture, or an object standing on it.
- Decide the proportion. One colour flooding the screen is a different idea from the same colour on one button.
- Keep the action colour for actions. If it also decorates headings and icons, people stop reading it as "press this".
- Build ramps in a perceptual space such as OKLCH, so equal steps look equal. Check pairs with `ui_check.py contrast "#text" "#background"`.
- Dark mode is a second design, not an inversion. Raise surfaces with lightness, reduce saturation, recheck contrast.
- Choose light or dark from where the thing is used. Sunlight outdoors needs light and strong contrast. A bedside or cinema needs dark.

## Space and layout

- Put related things closer to each other than to anything else. This does more than boxes do.
- Before adding a card, try space, then alignment, then a line. Use a card when the thing is a separate object: something you can open, move, compare or dismiss.
- Vary the rhythm. Equal padding on every section makes a page read as a list of sections. Let important ones breathe and let supporting ones pack.
- Pick the structure from the content: a table for comparing, a map for place, a timeline for sequence, a feed for browsing, a split view for list and detail, a single column for reading.
- Three equal columns claim that three things matter equally. Check that it's true.
- Align to few edges. A deliberate break from the grid works only when the rest holds.
- Design narrow and wide separately. On a phone, decide what comes first; don't just stack the desktop.
- Test with the longest name, the shortest list, and text 30% longer in translation.

## Shape and depth

- Corner radius says something: tight reads precise, full reads friendly and tappable, none reads flat and printed. Choose for the idea.
- Vary it by role. A control, a panel and an image rarely want the same radius. Inside a rounded container, the inner radius is the outer radius minus the padding.
- Use shadow for things that really sit above others, such as menus, dialogs and dragged items. Keep one light direction.
- Depth can also come from overlap, scale, tone or an edge. A button with a visible thickness invites pressing in a way a blur doesn't.

## Motion

- Motion should answer "what just happened?" or "where did that go?". If it answers neither, leave it out.
- Feedback on a press within about 100ms. Small changes 120 to 200ms, larger ones 200 to 350ms. Leaving is faster than arriving.
- Animate `transform` and `opacity`. Name the properties; avoid `transition: all`.
- Let people interrupt it. Never make them wait for an animation to finish.
- One planned moment is worth more than a fade-up on every section.
- Match the movement to the idea: a ledger snaps, a tide eases, a toy bounces.
- Under `prefers-reduced-motion`, replace movement with a fade or an instant change. Keep the information.

## Images and icons

- Show the real thing: the product, the place, the result, the actual interface with believable content. This beats any abstract illustration.
- If there are no images, make something worth looking at: a running demo, a drawing in code, data, or type at architectural size ([impact.md](impact.md)). An empty coloured field isn't an answer, and neither are grey boxes or gradient blobs.
- Before designing, open every image the project already has. The best one should usually be far larger than it is.
- One icon family, one stroke weight, sized to match the text beside it. Pair icons with words unless the meaning is universal.
- Emoji are content, not an icon set. They change by platform and are read aloud by screen readers.
- Use inline SVG for simple custom marks. Describe meaningful images with `alt`; use `alt=""` for decoration.
- Set width and height so the page doesn't jump.

## Tokens

Name tokens by role (`--surface`, `--action`, `--text-quiet`), not by appearance (`--blue-500`). A component should never need a raw value. If the project already has tokens, use those names. A small page needs perhaps ten, not a design system.
