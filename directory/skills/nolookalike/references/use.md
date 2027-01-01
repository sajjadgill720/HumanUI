# Use

What people need whatever the style. Jump to your part.

## Forms

- Ask for less. One column, labels above and always visible.
- Right keyboard and autofill (`type`, `inputmode`, `autocomplete`). Input text of 16px or more stops iOS zooming.
- Check a field when they leave it, say how to fix it beside the field, and keep what they typed. Accept spaces and any phone format.
- Keep the submit button working and say what's missing. Don't preselect anything they could send by mistake.
- Prefer undo to "Are you sure?".

## States

| State | What it does |
| --- | --- |
| Empty | Shows what will be here and how to start |
| No results | Repeats the search and offers a way out |
| Loading | Nothing under 300ms, then a skeleton or real progress |
| Error | What happened, what is safe, what to do next |
| Offline or old | Shows what you have and how old it is |
| Success | Same verb as the button, then the next step |
| Too much | Decide what wraps, shortens or pages |

## Buying and booking

- Show the thing, the price and what's included before asking for a time or details. Full cost early, guest checkout.
- Put what people decide on in the list itself: picture, price, time, fees.
- One promotion at a time. Afterwards, answer "where is it?" or "when are they coming?".
- True deadlines and stock are useful: say them once, calmly.

## Dashboards and tools

- Lead with the decision made here and what needs attention.
- One question, one answer: "who's next" is one name, larger than the rest. Keep it under about a quarter of the screen, so the lists people work through still fit below, and put what each row needs to be acted on in the row.
- Size the main figure for the distance it's read from, and make sure it fits.
- Group by how the work is done, such as by dish and not by child, if that's how it's cooked.
- A number needs something to compare with. Colour is for exceptions.
- Tables: numbers right-aligned, headers in view. Frequent users want shortcuts and bulk actions.
- Check that sample data agrees with itself.

## Learning and habits

Small units with a visible end. Brief celebration. A way back after a missed day, and no shame.

## Phones

Frequent actions near the thumb, dangerous ones away from it. Every gesture has a visible alternative. The keyboard mustn't cover the field. Plan for sunlight, one hand and slow data.

## Words

Buttons say what happens: "Send invoice", not "Submit". Plain verbs, sentence case, no blame, no build details. "That card was declined. Try another." and not "Oops!". Local formats for dates and money.

## Accessibility

- Native elements first: `button`, `a`, `label`, `select`, `dialog`, `table`.
- One `h1`, headings in order, `lang`, landmarks. Tab order follows reading order; dialogs hold focus and give it back.
- Name icon-only buttons. Describe pictures with `alt`, or `alt=""` for decoration.
- Announce changes elsewhere with `aria-live="polite"`. Text survives 200% zoom.
- Anything moving for over five seconds can be paused.
