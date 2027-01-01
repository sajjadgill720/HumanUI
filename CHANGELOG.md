# Changelog

Versions follow [Semantic Versioning](https://semver.org).

## 0.9.4

- The edition for Claude's directory has no @ names, because the directory reads them as mentions of files and refuses them.

## 0.9.3

- The edition for Claude's directory is plain prose, with no code blocks, code marks, commands or web addresses, because the directory refuses an update to a plugin that has them. The advice is the same.

## 0.9.2

- The edition for Claude's directory keeps the author it was first listed with, because the directory refuses an update that changes it.

## 0.9.1

- The plugin names its author and points to its icon.

## 0.9.0

- **Animation.** What to do when someone asks for plenty of it: where to spend it, how to do smooth scrolling without taking over touch or the keyboard, and limits for phones.
- **Catalogues that grow.** Products are kept as data, with rules for filters, long names, missing images and more than 100 items.
- **Short of time.** What to cut first, and what never to cut.
- The four working steps now say that choosing type and opening a guide belong to the first one, and when to open both guides.
- Removed the rule against invented reviews and fake urgency, with the source check and the evaluation case that went with it. Examples and assumptions are still marked on the page.
- `render_check.py` tries again with motion reduced when a page moves too much to be drawn in time. Before, it gave up.
- Added `directory/`, an edition with no scripts, because Claude's plugin directory takes scripts only from Verified organizations. Claude checks the page in its own browser, and chooses typefaces the way a developer would: mood, job, shape, a shortlist of three, then a comparison in the page's own words. It adds 30 technical faces. In a blind test, before the new way of choosing typefaces, its pages did as well as the full version's. See `docs/research.md`.

## 0.8.1

- The README shows more finished pages and installs with one command.
- `render_check.py` shows the page after every `--click`, not only the last, and `--fill "#email=a@b.co"` types into a field first. One run now covers every state.
- Two attempts to make builds faster by changing the instructions didn't work, and were dropped. See `docs/research.md`.
- Added an icon: the two o's in "look", as eyes that don't match.

## 0.8.0

- Renamed from HumanUI to Nolookalike, because other design skills already use the old name. How it works hasn't changed.
- If you installed it as HumanUI, remove that copy first, or Claude will see both. For the plugin: `/plugin uninstall humanui@humanui`, `/plugin marketplace remove humanui`, then follow the install steps in the README. If you copied the folder, delete `skills/humanui`.

## 0.7.0

- Better pictures in the same four steps. The main subject is planned part by part before any code, shown doing the product's job, never covered, and posed differently each time it returns. The single fixing step also makes the one change that lifts the page most.
- The limits on planning and page size from 0.6.0 no longer apply to the drawing. They had made pictures stiff and turned rows of different objects into identical copies.
- The headline, or the line above it, says plainly what the page is.
- Made-up features and rules are labelled, not only prices and dates, and a guessed product says so near the top. Judges found this missing.
- A first draft of this version missed its target and was reworked. The rework beat 0.5.0 in 7 of 9 blind rankings, 8.8 against 8.4 for looks. See `docs/research.md`.

## 0.6.0

- Faster and cheaper builds: four working steps instead of about ten, with the plan and the page size kept in check.
- `type_pick.py` no longer needs a picture before choosing. Candidates are judged in the page itself.
- `render_check.py` saves two reduced pictures instead of three full-size ones, and measures the tablet width without picturing it. `--full` brings back the old behaviour.
- `render_check.py --click "<selector>"` also shows the page after its main control is used, so builds don't write their own scripts for it. Repeat it for several steps.
- Measured on three briefs against 0.5.0: 16% fewer tokens in all (about a third fewer beyond the fixed start-up) and 23% less time. Blind judges still ranked it above `frontend-design` in 8 of 9 comparisons, and slightly below 0.5.0. See `docs/research.md`.

## 0.5.0

- About a third of the size: 3,400 words instead of 9,900, in five files instead of ten. A new landing page needs about 2,000 of them. Test builds never opened some of the old guides.
- The visual advice now sits in `SKILL.md`: one idea carried everywhere, something really drawn, the whole view used, and a bottom half as good as the top. `look.md` explains how to draw a subject when there are no photos.
- `render_check.py` questions large dead areas on wide screens.
- Fixed: the page check left boxes with hidden overflow scrolled, so later measurements could be wrong.
- Third blind round, on new briefs: first in 8 of 9 rankings. Results and limits are in `docs/research.md`.
- `product-lessons.md` moved to `docs/`. A test keeps the skill under 4,000 words.

## 0.4.0

In a blind comparison, pages made with 0.3.0 ranked below both `frontend-design` and no skill at all: clever ideas were getting in the way of the task.

- The brief's questions are listed first, and each direction must answer them before it is judged for originality.
- The signature has limits: it can't hide the main action, need decoding, or replace the thing being sold.
- `type_pick.py` has a plain voice, `guide` (22 faces), and `--idea`, so the deal no longer depends on the name alone.
- A blind retest on new briefs came out as a rough tie with `frontend-design`. See `docs/research.md`.
- `SKILL.md` is shorter, with fewer tests and a limit on polishing rounds.
- New evaluation case: `one-answer`.
- Examples no longer name a voice. Claude was copying the one in the command, which is why 0.3.0 leaned towards slabs. A test now guards this.
- `slop.md` has a fifth generation, the clever page. `impact.md`, `reading-the-idea.md` and `slop.md` no longer tell Claude to put the idea ahead of the answer.
- `render_check.py` no longer times out on pages that never stop animating, and one failed screenshot no longer hides the other results.
- Native apps skip the web-font step.
- Example data must be marked as loudly as it would hurt to believe it.
- `ui_check.py` reads `rgb()`, `hsl()` and `oklch()` as well as hex, finds purple gradients by hue, and sees `1fr 1fr 1fr`.

## 0.3.0

- 155 typefaces that show a human hand, sorted into ten voices, and `type_pick.py`, which deals three to each project by its name.
- `references/type.md`: choosing by voice, and using handmade faces without turning them into a costume. Includes notes for Urdu.

## 0.2.0

- Three different structures are drawn and tested before one is built.
- `impact.md` offers seven routes to a page with pull, not one recipe. Claims without a recorded source were removed or checked again.
- `render_check.py` and `page_check.js`: screenshots and measurements from a real browser.
- `ui_check.py`: catches unlabelled fields, unnamed icon buttons, low contrast, missing viewport, false-scarcity wording and two "tasteful" palettes. No longer fooled by `class="alt"` or `:focus{outline:none}`, or upset by `//` comments.
- New references: using a site the user names, and SwiftUI and Flutter.
- `tools/compare.py` puts pages built with and without the skill side by side. `tools/install.py` keeps your installed copy the same as the tested one.
- Knovera is disclosed as the author's own project.

## 0.1.0

First version: the skill, five references, the `ui_check.py` checker, three worked examples and four evaluation cases.
