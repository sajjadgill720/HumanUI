# Usability

What people need whatever the style. Jump to the part you're working on.

Contents: [Every screen](#every-screen) · [Navigation](#navigation) · [Forms](#forms) · [States](#states) · [Browsing and buying](#browsing-and-buying) · [Dashboards and tools](#dashboards-and-tools) · [Learning and habit products](#learning-and-habit-products) · [Mobile](#mobile) · [Words](#words) · [Honesty](#honesty) · [Accessibility](#accessibility)

## Every screen

A person should be able to answer, within a few seconds: Where am I? What can I do here? What happened after I did it? How do I go back?

- Get people to the value before asking for anything. Let them look, try or search before they sign up.
- Prefer undo to "Are you sure?". Save confirmation for what can't be undone, and name the consequence.
- Remember what people already told you. Restore filters, drafts and scroll position.
- Hide complexity until it's needed, but show that it exists.

## Navigation

- Order destinations by what people use most, not by the org chart.
- Label with the words users say. Use icon and word together in main navigation.
- Phones: up to five destinations in a bottom bar, with the current one unmistakable.
- If people arrive knowing what they want, make search the biggest thing. If they don't, make browsing the biggest thing.
- Keep views linkable and the back button working. Links are `<a>`, actions are `<button>`.

## Forms

- Ask for less. Every field needs a reason the person would accept.
- One column. Labels above fields and always visible. Placeholder text is an example, not a label.
- Use the right keyboard and autofill (`type`, `inputmode`, `autocomplete`). Input text of 16px or more stops iOS zooming in.
- Validate when someone leaves a field, not on every keystroke. Put the message beside the field, say how to fix it, and keep what they typed.
- Accept what people naturally type: spaces in card numbers, any phone format.
- Mark the optional fields if most are required.
- Keep the submit button enabled and explain what's missing when pressed, or say clearly why it's disabled.

## States

| State | What it should do |
| --- | --- |
| Empty, first time | Show what will be here and how to start, in one action |
| Empty, no results | Repeat the search, suggest a way out, offer to clear filters |
| Loading | Under about 300ms show nothing. After that, a skeleton shaped like the content, or real progress for long jobs |
| Error | What happened, what is safe, what to do next. Keep their input |
| Partial or offline | Show what you have and how old it is |
| Success | Confirm in the same words as the action, then offer the likely next step |
| Too much | Long names, 1,000 rows, huge numbers. Decide what wraps, truncates or pages |

## Browsing and buying

- Show what people decide on in the list itself: picture, price, rating with its count, delivery time, fees. Don't make them open ten items to compare.
- Show the full price early. Surprise costs at checkout lose trust and sales.
- Let people check out as guests. Offer an account afterwards.
- Dense is fine for bargain hunting, where scanning is the pleasure. It's wrong for costly or worrying decisions, which need room and evidence.
- Keep one accent for price or offer. When everything is a deal, nothing is.
- After ordering, "where is it?" is the main question. Answer it with a time, a stage and a person to contact.
- One promotion at a time in the hero. Rotating banners are mostly skipped.

## Dashboards and tools

- Begin with the decision people make here. Lead with what needs attention, then allow digging.
- A number needs a comparison: against yesterday, a target or its neighbours.
- Tables are good. Align numbers right, keep headers in view, let rows breathe just enough.
- Don't open with four equal stat cards unless those four really are the four questions.
- Frequent users want speed: keyboard shortcuts, bulk actions, saved views, no ceremony.
- Colour is for exceptions. If healthy rows are green, the red ones stand out less.

## Learning and habit products

- Small units with a visible end. Show progress the person can feel.
- Celebrate real achievement and keep it brief. Constant confetti means nothing.
- Streaks motivate and also punish. Offer a way to recover, and never shame.
- Let the content be the interface: the idea, the word or the exercise should be the largest thing.

## Mobile

- Put frequent actions within reach of a thumb, and destructive ones out of its path.
- Every gesture needs a visible alternative.
- Respect safe areas, and make sure the keyboard doesn't cover the field or button in use.
- Plan for sunlight, one hand, interruptions, cheap phones and slow data. Compress images and avoid heavy scripts.

## Words

- Buttons say what will happen: "Send invoice", not "Submit". Use the same verb from button to confirmation.
- Say what it does before why it's wonderful. Cut any sentence a competitor could also use.
- Sentence case. Plain verbs. No blaming.
- Error: "That card was declined. Try another card or contact your bank." Not "Oops! Something went wrong."
- Don't leak how it was built. Users don't need the framework, the prompt or the database field names.
- Use local formats for dates, money and names.

## Honesty

Some popular products grow through pressure. Don't copy these, even when copying the genre:

- Timers or stock counts that aren't true
- "Random" prizes that everyone wins, or rewards with conditions revealed later
- Costs shown at the last step, or add-ons already ticked
- Declines written to shame ("No, I like paying more")
- Cancelling that takes more steps than joining
- Invented reviews, counts, logos or "someone just bought"

A true deadline or real stock level is useful information. State it once, calmly. If the user asks for one of the above, build the honest version and say what you changed.

## Accessibility

- Use native elements first: `button`, `a`, `label`, `select`, `dialog`, `table`. Add ARIA only where they fall short.
- One `h1`, headings in order, landmarks, `lang` on the page, a skip link on pages with long navigation.
- Tab order follows reading order. Dialogs hold focus and return it on close.
- Focus must be visible on every background. Don't remove outlines without a replacement.
- Announce changes that happen away from focus with `aria-live="polite"`.
- Icon-only buttons need a name. Text must survive 200% zoom, and zoom must not be disabled.
- Captions for speech, and a way to pause anything that moves for more than five seconds.
