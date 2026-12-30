# Research notes

What was looked at, what was seen, and how far to trust it. Collected on 30 December 2026.

## Method

- Opened public home pages in a browser at 1280 × 800, signed out, from Pakistan.
- Counted fonts, colours, corner radii and type sizes in the public HTML and CSS of 18 sites. Counts show what a stylesheet contains, not what is on screen.
- Read design write-ups published by the companies and by independent researchers.

## Requested products

| Product | Seen | Notable |
| --- | --- | --- |
| Deepstash | Home page, CSS | Headline strikes out "doomscrolling". Lexend throughout, a coral accent, soft off-white, large radii, book covers as imagery |
| FitCheck AI (fitcheckai.app) | Home page, CSS | Three phones joined by lines around one garment. Also gradient headline words, a "Trusted by 10K+" pill and a ticker |
| Knovera (story games about money, for children) | Running home page at 375, 1024 and 1280px, source and design notes | Three islands are the three games. A playable shopping choice with visible cost and a guide that asks instead of telling. Page lanterns respond to exploring. Separate section for adults, calm-motion switch |
| Daraz | Home page, CSS | Orange header with dominant search, Urdu switch, rotating hero plus sale banner plus app panel plus chat |
| Temu | Home page, CSS | Dense tiles with price, sold count and rating. 12 to 14px type, 2 to 4px corners. Countdown on every deal tile, "Only 15 left" |
| Foodpanda | CSS only | A bot check blocked the page and was not bypassed. Tokens named by role, strong pink, PP Agrandir headings |
| Instagram | Signed-out page, CSS, articles | Neutral frame around colourful photos. The feed itself was not seen |
| Pinterest | 106 public pins from six searches | See below |

**Which Knovera and FitCheck AI?** Several unrelated products share each name. Knovera here is the requester's own project, not knovera.org, which an earlier draft studied by mistake. FitCheck AI is a best guess.

**Pinterest.** Six searches (mobile apps, unusual websites, dashboards, shopping apps, illustrated learning sites for children, editorial type) returned 107 results, 106 of them different. All were viewed as thumbnails and 14 were enlarged.

- **Sameness.** Four enlarged children's sites (library, space, ocean, jungle) share one page: big scene, icon row, card rows, reassurance for adults, sign-up or app badges. Two hoodie shops are the same four screens in navy and green.
- **Weak evidence.** One dashboard's chart skips months and has a label that isn't a word. Shots show one ideal state.
- **Worth learning from.** A coffee journal with origins on folder tabs, saved items spilling out of folders, a kindergarten site laid out along a winding path, an age picker made of teeth.

Search results depend on region and time, and no pin was tested in use. No pin images are stored in this repository.

## Leading companies

Pages viewed: Linear, Airbnb, Duolingo. CSS only: Stripe, Apple, Notion, Figma, Spotify, Nike, Vercel. "Forbes 500" was read as large, design-led companies in general; no ranking was used to choose them.

The clearest finding is how little their styling agrees. Dominant radii ran from 2 to 4px (Temu, Daraz) to full pills (Apple). Most use a typeface of their own. What they share is structure, listed in [product-lessons.md](../skills/humanui/references/product-lessons.md).

## Published sources

- [Linear, How we redesigned the Linear UI](https://linear.app/now/how-we-redesigned-the-linear-ui): less visual noise, better alignment, more density in navigation.
- [Duolingo, How we refreshed our core tabs](https://blog.duolingo.com/core-tabs-redesign/): consistency balanced with purpose, simplicity with clarity.
- [Google Design, Expressive Material research](https://design.google/library/expressive-material-design-google-research): 46 studies, over 18,000 participants. Key elements were spotted up to four times faster. Breaking familiar patterns or removing labels hurt usability. Google is reporting on its own system.
- [Stripe, Designing accessible color systems](https://stripe.com/blog/accessible-color-systems): perceptual ramps with contrast built in.
- [Apple, Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles): "simplicity isn't minimalism".
- [Vercel, Web Interface Guidelines](https://vercel.com/design/guidelines): detailed interaction rules.
- [Nielsen Norman Group, 10 usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/).
- [Baymard, Checkout UX](https://baymard.com/blog/current-state-of-checkout-ux): 59% of desktop and mobile sites rated mediocre or worse.
- [McKinsey, The business value of design](https://www.mckinsey.com/capabilities/tech-and-ai/our-insights/the-business-value-of-design): of 300 companies, the top design quartile grew revenue 32 percentage points more over five years. This is a correlation, not proof of cause.
- [Growth.Design, Temu's shopping psychology](https://growth.design/case-studies/temu-onboarding-psychology): timers and a prize wheel everyone wins (2023).
- [Adam Mosseri on Instagram's tabs](https://www.instagram.com/reel/DP9ENRskVMy/): organised around what people use most.
- [LLM UI smells](https://github.com/ifinkelstein/llm-ui-smells): earlier work on generic AI interfaces, including the "tasteful" second generation. The slop reference covers some of the same ground in its own words.

## How findings became the skill

| Finding | Result |
| --- | --- |
| Strong products share reasoning, not looks | No palettes, fonts or themes in the skill |
| The best first screens demonstrate the idea | The "knack" question and the single signature |
| Avoiding one cliché produces the next | "Reject the first answer", and two generations of tells |
| Expression helps until it breaks familiar patterns | Difference in expression, convention in controls |
| Popular products also use pressure | An honesty section, and a refusal to invent proof |
| Pins show one perfect state | Rules for using inspiration, and states in the quality floor |
| The same children's page appears in space, ocean and jungle versions, while Knovera's islands and shells do a job | The costume test |
| Knovera's overlaps appeared only at 1024px or after an action | Check a middle width, and look again after interacting |
| Our Kal example passed the checker while its headline was covered | Looking comes before the script |

Values in `craft.md` and `usability.md` without a source here (timings, line lengths, target sizes) are common professional practice or WCAG guidance, offered as starting points.
