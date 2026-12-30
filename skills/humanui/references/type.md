# Type with a human hand

How to choose faces that sound like someone. Read it for any new product or page that doesn't already have a typeface.

A face feels human when you can sense how it was made: a pen that thickens on the turn, ink that spread, a brush that lifted, a letter cut by eye. Geometric faces hide the hand, which suits some products and makes most of them sound alike.

## Choose by voice, then let the dealer deal

1. **Say who is talking.** One person, in one situation: "the beekeeper, handing you a jar", not "friendly".
2. **Pick two or three voices** that person could have. Make them really different.

   | Voice | Sounds like | Wrong for |
   | --- | --- | --- |
   | scribe | A careful pen: learned, ceremonial, literary | Quick tools |
   | press | Ink and metal: old, bookish, uneven | Anything that must feel new |
   | host | Warm, rounded by hand: come in | Bad news, legal matters |
   | neighbour | Plain speech | A product that needs a spectacle |
   | note | Someone's own handwriting | More than a line or two |
   | playground | Marker and chalk | Money, health, grief |
   | signwriter | Brush and shopfront: proud, local | Long headlines |
   | maker | Wood type and slabs: sturdy | Delicate subjects |
   | clerk | Typewriter and form: exact, on the record | Warmth |
   | witness | Calm, serious serif | Jokes |

3. **Deal three candidates:**

   ```
   python <skill-folder>/scripts/type_pick.py "<product name>" --voice host --voice maker --used-in . --specimen type.html --text "<the real headline>"
   ```

   It chooses from about 150 faces by the product's name, so different projects get different faces, and it skips ones this project already uses. Add `--script arabic` (or devanagari, cyrillic and others) when the face must cover it.
4. **Look at the specimen** with `render_check.py type.html`, then choose. Delete it afterwards.

Reject all three only for a reason you can point at in the picture, then deal again with another voice. "I know a better one" isn't a reason: the one you know is the one every other project got. If the user names a face, or the brand has one, use that and skip all this.

Without Python, open `scripts/fonts.json`, list the faces in your voice, and take the one at the position given by the number of letters in the product's name, counting round. It's arbitrary on purpose.

## Use it so it stays human

- **One voice speaks, the rest listens.** The characterful face is for the headline and perhaps one other place. Reading text, forms, tables and buttons use the reading face.
- **Handwriting is for words a person would write by hand**: a signature, a margin note, a label on a jar. A handwritten menu or paragraph is tiring, and it reads as a costume.
- **Give it room.** Handmade faces need size. Below about 24px the character turns into noise.
- **Real weights only.** Many have one weight. Set `font-weight: 400` on headings, or the browser smears a fake bold. The same goes for italics: load one or don't use it.
- **Leave the wobble alone.** Don't track out scripts, don't set them in capitals, and don't add a rough texture or tilt on top. The hand is already there.
- **Check the numerals.** Old-style figures look lovely in a sentence and untidy in a price list. Use `font-variant-numeric: lining-nums tabular-nums` where they line up. If the face has none, set numbers in the reading face.
- **Check the awkward letters** in your real headline: a joined script can turn "in" into "m".

The small things do as much as the face: curly quotes and real apostrophes, a proper ×, ° and £, `text-wrap: balance` on headings, a line length people can read, and a sentence that a person would say aloud.

## Other scripts

- Urdu readers expect Nastaliq for anything with feeling. Noto Nastaliq Urdu and Gulzar are Nastaliq. They need a line height near 2. Naskh faces such as Markazi Text or Vazirmatn suit small interface text.
- Being listed for a script doesn't prove a face has every letter a language needs. Set a real sentence and look, for example ٹ ڈ ڑ ں ے for Urdu.
- Match the voices, not the shapes. A brush Latin goes with a brush Arabic, even if nothing lines up.
