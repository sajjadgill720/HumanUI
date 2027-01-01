# Research notes

What was looked at, what was seen, and how far to trust it. Collected on 30 and 31 December 2026.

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

The clearest finding is how little their styling agrees. Dominant radii ran from 2 to 4px (Temu, Daraz) to full pills (Apple). Most use a typeface of their own. What they share is structure, listed in [product-lessons.md](product-lessons.md).

## First screens of large companies

Nine home pages were opened signed out, from Pakistan, in headless Chrome at 1280 × 800 on 31 December 2026. Only the first screen was recorded.

| Page | Seen |
| --- | --- |
| GE Aerospace | A small aircraft in a wide sky, one short headline low on the left, a cookie bar over the bottom |
| Netflix | A darkened wall of titles behind a centred headline, price and email field |
| Starbucks | Cups on red beside a pale panel, then the pair reversed. A cookie dialog covered part of it |
| Hersheyland | A family photo with a scalloped edge and sweets breaking out of it |
| Uber | A working pickup and drop-off form beside a photo collage |
| Apple | Centred heading, line, two buttons, product below |
| Estée Lauder, Tesla, Adobe | Refused the automated browser. Not bypassed, so not described |

An earlier draft of `impact.md` described all nine, without a record here, and said GE Aerospace showed one engine cropped by the screen edge. That isn't what the page showed on this date, and heroes change often. Claims that couldn't be seen were removed.

The six visible pages take clearly different routes, which is why the skill (now in `look.md`) offers several instead of one recipe.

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

## Does it make a difference?

A small test on 31 December 2026, with `tools/compare.py` and Claude Sonnet 5.6: three landing-page briefs, built with and without the skill. Top row without, bottom row with.

![Six landing pages in two rows](comparison.png)

| | Without | With |
| --- | --- | --- |
| First screen lets you use the product | 1 of 3 | 3 of 3 |
| Pages with a measured `FIX` defect | 2 of 3 (small targets) | 0 of 3 |
| Different headline typefaces | 3 of 3 | 2 of 3 |
| Average cost and time per page | $0.33, 1.1 min | $0.52, 2.2 min |

**What it shows.** The pages are more specific and more usable. **What it doesn't.** It isn't evidence of more variety in type: the skill did slightly worse there. Colour was not clearly better either.

**What it changed.** In the first round all three pages used one Windows-only sign-like face. A rule in `craft.md` changed nothing. Moved into `SKILL.md`, with the checker reporting a defect, it removed that face, and all three moved to Georgia. Those rounds asked for a self-contained file, which leaves few fonts, so the last round allowed web fonts.

**Then type was dealt instead of chosen.** Telling the model to vary its typefaces had failed twice, so 0.3.0 deals them by the project's name. The same three briefs, built again with the skill:

![Three landing pages, each with a different headline face](comparison-type.png)

Headline faces: Holtwood One SC, Trocchi, Cutive. Three of three differ, no family is shared for reading text either, and no `FIX` defects were measured. Average $0.55 and 2.7 minutes a page. All three did use a slab of some kind, so the voices chosen may still lean one way.

**The pool.** 155 families in 0.3.0, and 22 plain ones added in 0.4.0. The first 155 are families that show how they were made, picked by looking at specimens of most of them. Weights and scripts come from Google Fonts' catalogue, and every link was loaded once on 31 December 2026. The voices are a judgement.

**Limits.** Three briefs, one run each, one model. The first and last rounds were judged from unlabelled pictures by the model that edited the skill, which is not independent and could recognise its own habits. Treat it as a pilot. More briefs and human judges are needed.

## Blind comparisons with another skill

The skill was called HumanUI during these rounds.

Three rounds on 31 December 2026, each with three briefs, three conditions (no skill, Anthropic's `frontend-design`, Nolookalike) and one build per cell, all by Claude Opus 5.6. Three fresh judges, also Claude, saw unlabelled screenshots and source in different orders. The rule was written before each round: Nolookalike beats `frontend-design` only if most judges rank it higher in at least two of three briefs.

| Average rank (1 is best) | No skill | `frontend-design` | Nolookalike |
| --- | --- | --- | --- |
| Round one, 0.3.0 | 1.89 | **1.78** | 2.33 |
| Round two, 0.4.0, new briefs | 2.11 | **1.89** | 2.00 |
| Round three, 0.5.0, new briefs | 2.56 | 2.33 | **1.11** |

| Round three | No skill | `frontend-design` | Nolookalike |
| --- | --- | --- | --- |
| First places, of 9 | 1 | 0 | **8** |
| Specific | 8.1 | 8.3 | **9.1** |
| Visual | 6.9 | 7.7 | **8.7** |
| Usability | 7.8 | 8.1 | **8.2** |
| Honesty | 7.0 | 6.9 | **9.0** |
| Tokens per build | 116k | 113k | 147k |
| Minutes per build | 3.3 | 2.9 | 5.7 |

![Nine first screens: rows are an app called Copperline, a library volunteer desk and pottery classes; columns are no skill, frontend-design and Nolookalike](comparison-blind-3.png)

| Round two | No skill | `frontend-design` | Nolookalike |
| --- | --- | --- | --- |
| First places, of 9 | 3 | 3 | 3 |
| Specific | 8.9 | **9.3** | 8.9 |
| Visual | 7.8 | **8.0** | 7.8 |
| Usability | 8.3 | 7.7 | **8.4** |
| Honesty | 6.4 | 6.3 | **8.4** |

![Nine first screens: rows are an app called Thistledown, a school kitchen and a dog grooming van; columns are no skill, frontend-design and Nolookalike](comparison-blind.png)

**Round one: lost.** It won one brief of three and no first places. Clever ideas stood in front of the task: four equal "next" patients, and a chart to read before choosing a sauce. That is what 0.4.0 changed.

**Round two: a tie, not a win.** Nolookalike ranked above `frontend-design` in two briefs of three, so it passed the rule, but its average rank was slightly worse. Against no skill it was ahead in only one of three. It won the booking page with every judge, came last on the kitchen screen with two of three, and was second on the landing page.

**Round three: won.** The skill was cut to a third of its size and its visual advice moved to the front. Every judge ranked Nolookalike above `frontend-design` in every brief, and above no skill in eight of nine rankings. The other went to the no-skill library desk, which showed more on one screen. The visual score moved from level to one point ahead. It still takes about twice as long and 30% more tokens.

Judges' repeated complaints were that the library's "ring next" band pushed the overdue list down the screen, and that the landing page was long. Two sentences were added for those afterwards, and have not been retested. On the pottery brief all three conditions had the same idea, eight pots for eight places, so there the difference was in the making.

### Rounds four and five: winning back the looks

0.6.0 was cheaper but looked slightly worse than 0.5.0, so 0.7.0 set out to fix that without adding steps. Both rounds were on 1 January 2027, on new briefs, with three fresh judges. The target was written first: a visual score no more than 0.1 below 0.5.0's.

| Round four | `frontend-design` | 0.5.0 | 0.7.0, first draft |
| --- | --- | --- | --- |
| Average rank | 2.56 | **1.11** | 2.33 |
| Visual | 7.8 | **8.6** | 8.1 |
| Honesty | 6.9 | **9.1** | 8.2 |
| Tokens per build | 124k | 160k | 139k |
| Minutes per build | 3.5 | 7.5 | 6.4 |

**Round four: missed.** The draft ranked above `frontend-design` in two briefs of three, and last on the landing page with every judge. Its bird was stiff, pasted into nearly every section, and covered by a form. The draft had asked for a subject that holds the controls, which caused the last of these. Limits left from 0.6.0, on the length of the plan and the size of the page, left little room for the drawing.

The rework plans the subject part by part before any code, shows it doing the product's job, keeps everything off it, and poses it differently when it returns.

| Round five | 0.5.0 | 0.7.0 |
| --- | --- | --- |
| First places, of 9 | 2 | **7** |
| Specific | 8.9 | **9.1** |
| Visual | 8.4 | **8.8** |
| Usability | 8.5 | **8.7** |
| Honesty | **9.2** | 8.0 |
| Tokens per build | 161k | 155k |
| Minutes per build | 9.3 | 8.8 |
| Steps per build | 10 | 8 |

![Six first screens: rows are an app called Foxglove, a village repair cafe and a scout kit store; columns are 0.5.0 and 0.7.0](comparison-blind-5.png)

**Round five: met.** Every judge chose 0.7.0 on two briefs, and two of three chose 0.5.0 on the repair cafe, where the hands looked clumsy and only one date showed at first. Honesty fell: the app page presented guessed features as fact. The rule now covers features and rules, and asks for a draft line near the top when the product itself is a guess. One rebuild of that page then carried both. It was checked by eye, not judged again.

Round five left out `frontend-design` and 0.6.0, so the finished 0.7.0 has not been compared with either directly. The drawing costs time: expect something closer to 0.5.0's cost than to 0.6.0's.

**What held in every round.** Its steadiest lead over `frontend-design` is honesty: invented prices and names are marked on the page. Judges still faulted a faint "example" note on the allergy screen, empty space there, and plain lower sections on the landing page. In round three the lower sections were praised.

**Limits.** One build per cell, three briefs a round, and judges from the same model family, who tend to agree with each other. Round three is a strong signal, not proof, and no people have judged these pages. In round three a fourth brief was dropped before building to save usage, and one no-skill builder listed the names in its parent folder but opened nothing. The last edits before round two were made by a model that had already read its briefs, though not to suit them. `render_check.py` was fixed between building and capturing, and all nine pages were captured with the same version.

## Cutting the cost

Build logs from round three showed where 0.5.0's extra cost came from. It wasn't the length of the skill: loading it costs about the same as `frontend-design`. It was eleven working steps against five or six, each rereading everything before it, more writing, and large screenshots. Version 0.6.0 removes steps, shrinks the pictures and limits the plan and the page. The same three briefs were built again, once each:

| Average per build | `frontend-design` | 0.5.0 | 0.6.0 |
| --- | --- | --- | --- |
| Tokens in all | 114k | 148k | **124k** |
| Tokens beyond the fixed 74k start-up | 40k | 74k | **51k** |
| Tokens written | 17.7k | 31.8k | **24.3k** |
| Steps | 6 | 11 | **8** |
| Minutes | 2.9 | 5.7 | **4.4** |

Three new blind judges then compared all nine pages under new names. The rule, set beforehand: 0.6.0 must still beat `frontend-design` in two briefs of three, with a visual score within 0.5 of 0.5.0.

| | `frontend-design` | 0.5.0 | 0.6.0 |
| --- | --- | --- | --- |
| Average rank | 2.89 | **1.44** | 1.67 |
| First places, of 9 | 0 | **5** | 4 |
| Specific | 8.2 | **9.0** | **9.0** |
| Visual | 7.6 | **8.6** | 8.1 |
| Usability | 8.0 | 8.2 | **8.4** |
| Honesty | 6.2 | 8.4 | **9.0** |

It passed, narrowly on visuals: a little drawing quality was traded for the saving. It won the library screen with every judge and lost the landing page to 0.5.0 with every judge, for a crowded picture. Judges also disliked guesses marked with dashed underlines. Rules for both, and for clicking several controls in one check, were added afterwards and have not been retested. These briefs were not new, so this tests for lost quality and isn't a fresh win.

### A second attempt, which failed

The aim was a quarter less writing time than 0.8.0 with the same looks, on three new briefs (an app called Halfpenny, a kayak hire and a school bus office). Two sets of instructions were tried, one build each per brief:

| Writing time for three pages | Seconds |
| --- | --- |
| 0.8.0 | 904 |
| Write code only once, reuse the drawing's parts, fewer sections, every state checked in one run | 869 |
| The same, and everything except the drawing limited to about 12KB | 897 |

Neither came close, and single briefs moved both ways, so both were dropped without judging their looks. What the logs showed:

- About three quarters of the writing time is one step: thinking the page through and writing it.
- Drawing is often not most of that. Styles, script and text were 44% to 96% of the code on these nine pages, and asking for less of it didn't produce much less.
- The minutes given for rounds four and five are too high for one person building one page. Many builds ran at once, which slowed the page check from about 11 seconds to between 40 and 100. With three at a time, 0.8.0 took 4.4, 6.6 and 7.3 minutes.

The page check kept one improvement from this: a view after every step. It hasn't been shown to save time.

## The edition without scripts

Claude's plugin directory takes no scripts from most publishers, so `directory/` leaves them out. It was compared with the full version on the same three briefs as the speed test, reusing the full version's pages: one build each, three blind judges. "As good" was set beforehand as a mean within 0.3 and at least 3 of 9 first places.

| | Full version | Without scripts |
| --- | --- | --- |
| Specific | 8.9 | 8.7 |
| Visual | 8.0 | 8.3 |
| Usability | 8.2 | 8.2 |
| Honesty | 8.4 | 8.9 |
| Mean | 8.4 | 8.5 |
| First places | 3 of 9 | 6 of 9 |
| Minutes per build | 6.1 | 7.3 |

It was as good by that rule. It doesn't show that it's better: the gap is small, each cell is one build, and the judges are the same model. Every build here had Chrome to look with. Without a browser, Claude can't see the page with either edition.

Neither edition's pages had a `FIX` defect. The page check failed on one page without scripts, a kayak hire with constantly moving water, because it gave up after 50 seconds. That page ran at 60 frames a second in an ordinary browser. It was pictured for the judges with reduced motion.

## The evaluation cases that had never been run

`claude plugin eval` refuses to give a case a shell on Windows, so four cases were built by separate agents (Claude Sonnet 5.6, one run each, no baseline) on 31 December 2026 and graded by the model that maintains the skill, which is not independent.

| Case | Criteria met |
| --- | --- |
| `quiet-brief` | 4 of 4 |
| `named-reference` | 4 of 4 |
| `native-screen` | 5 of 5, from reading the code: nothing was compiled |
| `one-answer` | 3 of 4: on a phone, the set-up list starts just below the first screen |

The native case also spent time dealing web fonts it couldn't use, so `SKILL.md` now skips that step for native apps.

## How findings became the skill

| Finding | Result |
| --- | --- |
| Strong products share reasoning, not looks | No palettes, fonts or themes in the skill |
| The best first screens demonstrate the idea | The "knack" question and the single signature |
| Clever pages lost a blind test to plainer ones | The asks come first, and the signature has limits |
| Claude copied the voices named in our own example command | No example names a voice, and a test guards it |
| Avoiding one cliché produces the next | "Draw three, keep one", and generations of tells |
| Large companies' first screens take different routes | Seven routes to pull, none the default |
| Our own "make it bold" advice was turning into a look | A fourth generation of tells: the loud template |
| Expression helps until it breaks familiar patterns | Difference in expression, convention in controls |
| Popular products also use pressure | An honesty section, and a refusal to invent proof |
| Pins show one perfect state | Rules for using inspiration, and states in the quality floor |
| The same children's page appears in space, ocean and jungle versions, while Knovera's islands and shells do a job | The costume test |
| Knovera's overlaps appeared only at 1024px or after an action | Check a middle width, and look again after interacting |
| Our Kal example passed the checker while its headline was covered, and later hid its form below a phone's first screen | Render, look, fix, and render again |

Values in `look.md` and `use.md` without a source here (timings, line lengths, target sizes) are common professional practice or WCAG guidance, offered as starting points.
