"""Rebuild skills/nolookalike/scripts/fonts.json from the families below and Google Fonts' own catalogue.

    python tools/build_fonts.py

Needs the internet. Weights and scripts come from the catalogue, so they stay true. The voices are a
judgement made by looking at each face, and are the part worth arguing about.
"""
import json
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "skills" / "nolookalike" / "scripts" / "fonts.json"
VOICES = {
    "guide": "Hanken Grotesk|Instrument Sans|Schibsted Grotesk|Onest|Figtree|Public Sans|Red Hat Text|Libre Franklin|Albert Sans|Be Vietnam Pro|Golos Text|Commissioner|Atkinson Hyperlegible Next|Bricolage Grotesque|Familjen Grotesk|Wix Madefor Text|Radio Canada|Reddit Sans|Sofia Sans|IBM Plex Sans Arabic|Hind|Mukta",
    "scribe": "Alegreya|Vollkorn|Almendra|Kurale|Grenze|Texturina|Fondamento|Philosopher|Inknut Antiqua|Simonetta|Aref Ruqaa|Eczar|Piazzolla|El Messiri|Amiri|Gulzar",
    "press": "IM Fell English|IM Fell DW Pica|Goudy Bookletter 1911|Sorts Mill Goudy|Linden Hill|Averia Serif Libre|Buenard|Caudex|Libre Caslon Condensed|Radley|Neuton|Zen Antique|Scheherazade New",
    "host": "Overlock|Laila|Capriola|Cantora One|Merienda|Amarante|Artifika|Quando|Sansita|Averia Sans Libre|Kreon|Lemonada|Paprika|Salsa|Marhey|Kotta One",
    "neighbour": "Alegreya Sans|Molengo|Proza Libre|Rosario|Ysabeau|Gowun Dodum|Fresca|Ruluko|Voltaire|Afacad Flux|Kiwi Maru|Zen Maru Gothic|Winky Sans|Cabin|Andika|Harmattan|Vazirmatn",
    "note": "Patrick Hand|Kalam|Handlee|Architects Daughter|Gaegu|Nanum Pen Script|Mansalva|Neucha|Delius|Klee One|Homemade Apple|Cedarville Cursive|Reenie Beanie|Hi Melody|Gamja Flower|Edu SA Beginner",
    "playground": "Shantell Sans|Caveat Brush|Gochi Hand|Schoolbell|Short Stack|Playpen Sans|Playpen Sans Arabic|Grandstander|Gluten|Itim|Mali|Yusei Magic|Darumadrop One|Sour Gummy|Boogaloo|Chelsea Market|Margarine|Potta One|Baloo Bhaijaan 2",
    "signwriter": "Courgette|Oleo Script|Galada|Sansita Swashed|Berkshire Swash|Londrina Solid|Chicle|Lalezar|Rakkas|Ribeye|Yatra One|Ga Maamli|Oregano|Akaya Kanadaka",
    "maker": "Bevan|Arbutus|Arbutus Slab|Trocchi|Podkova|Kameron|Aleo|Solway|BioRhyme|Coustard|Holtwood One SC|Sancreek|Wellfleet|Inika|Ultra",
    "clerk": "Cutive|Cutive Mono|Special Elite|Courier Prime|Josefin Slab|Stick No Bills|Snippet|Zilla Slab|Truculenta",
    "witness": "Brygada 1918|Petrona|Manuale|Rasa|Noticia Text|Labrada|Wittgenstein|Fjord One|Literata|Hedvig Letters Serif|Gowun Batang|Hahmlet|Kaisei Tokumin|Maitree|Trirong|Pridi|Gentium Book Plus|Rosarivo|Markazi Text|Noto Nastaliq Urdu",
}
# Comfortable for paragraphs. Must also have a real bold.
READING = set("Alegreya|Vollkorn|Eczar|Piazzolla|Buenard|Neuton|Laila|Overlock|Averia Sans Libre|Kreon|Alegreya Sans|Proza Libre|Rosario|Ysabeau|Afacad Flux|"
              "Cabin|Andika|Zen Maru Gothic|Podkova|Aleo|Solway|Zilla Slab|Brygada 1918|Petrona|Manuale|Rasa|Noticia Text|Labrada|Wittgenstein|Literata|"
              "Hahmlet|Maitree|Trirong|Pridi|Gentium Book Plus|Harmattan|Vazirmatn|Amiri|Scheherazade New|Markazi Text|Noto Nastaliq Urdu|Playpen Sans Arabic|Marhey".split("|"))
# Figures that rise and fall like letters. Charming in a sentence, untidy in a price list.
OLD_FIGURES = set("Alegreya|Alegreya Sans|Vollkorn|Inknut Antiqua|Almendra|IM Fell English|IM Fell DW Pica|Goudy Bookletter 1911|Sorts Mill Goudy|Berkshire Swash|"
                  "Buenard|Rosarivo|Fondamento|Radley|Grenze|Rosario|Ysabeau|Inika|Fjord One|Capriola|Linden Hill|Molengo|Texturina|Rasa".split("|"))
SCRIPTS = ("arabic", "bengali", "cyrillic", "devanagari", "greek", "hebrew", "japanese", "kannada", "korean", "tamil", "thai", "vietnamese")


def main():
    with urllib.request.urlopen("https://fonts.google.com/metadata/fonts", timeout=60) as answer:
        text = answer.read().decode("utf-8")
    catalogue = {f["family"]: f for f in json.loads(text[text.index("{"):])["familyMetadataList"]}
    rows = []
    for voice, names in VOICES.items():
        for name in names.split("|"):
            entry = catalogue[name]  # a KeyError here means the family was renamed or withdrawn
            axis = next((a for a in entry["axes"] if a["tag"] == "wght"), None)
            weights = sorted({int(w.rstrip("i")) for w in entry["fonts"]})
            row = {"name": name, "voice": voice, "kind": entry["category"],
                   "weights": f"{axis['min']:g}..{axis['max']:g}" if axis else weights,
                   "scripts": [s for s in SCRIPTS if s in entry["subsets"]]}
            if (name in READING or voice == "guide") and (axis["max"] if axis else weights[-1]) >= 600:
                row["reading"] = True
            if name in OLD_FIGURES:
                row["old_figures"] = True
            rows.append(row)
    OUT.write_text("[\n" + ",\n".join(json.dumps(r) for r in rows) + "\n]\n", encoding="utf-8", newline="\n")
    print(f"{len(rows)} families, {sum('reading' in r for r in rows)} for reading")


if __name__ == "__main__":
    main()
