"""Run with:  python -m unittest discover tests"""
import contextlib
import io
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "nolookalike" / "scripts"))
import ui_check  # noqa: E402


def rules(text):
    return {f["rule"] for f in ui_check.check_text(text)}


def project_rules(*texts):
    return {f["rule"] for f in ui_check.check_project({str(i): t for i, t in enumerate(texts)})}


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = ui_check.main(list(args))
    return code, out.getvalue() + err.getvalue()


class Rules(unittest.TestCase):
    # rule: (text that should trigger it, similar text that should not)
    CASES = {
        "img-alt": ('<img src="a.png">', '<img src="a.png" alt="">'),
        "zoom-disabled": ("width=device-width, user-scalable=no", "width=device-width, initial-scale=1"),
        "transition-all": ("a{transition: all .2s}", "a{transition: opacity .2s}"),
        "click-on-div": ("<div onClick={() => go()}>Go</div>", "<button onClick={() => go()}>Go</button>"),
        "lorem": ("<p>Lorem ipsum dolor</p>", "<p>Fresh bread at seven</p>"),
        "indigo-gradient": ("a{background:linear-gradient(135deg,#667eea,#764ba2)}", "a{background:linear-gradient(#fff,#eee)}"),
        "gradient-text": ("h1{-webkit-background-clip:text}", "h1{background-clip:padding-box}"),
        "emoji-ui": ("<h2>\U0001F680 Fast</h2>", "<p>\U0001F680 a message from a friend</p>"),
        "spaced-caps": ("a{text-transform:uppercase;letter-spacing:.1em}" * 3, "a{text-transform:uppercase;letter-spacing:.1em}"),
        "hover-lift": (".a:hover{transform:translateY(-4px)}" * 2, ".a:hover{transform:translateY(-4px)}"),
        "glass": ("a{backdrop-filter:blur(9px)}" * 2, "a{-webkit-backdrop-filter:blur(9px);backdrop-filter:blur(9px)}"),
        "arrow-links": ("<a href=x>More \u2192</a>" * 3, "<a href=x>More \u2192</a>"),
        "three-equal": ("a{grid-template-columns:repeat(3, 1fr)}", "a{grid-template-columns:2fr 1fr}"),
        "social-proof": ("Trusted by 10,000+ teams", "Trusted by the people who built it"),
        "stock-phrases": ("Supercharge your workflow", "Send invoices from your phone"),
        "one-system-font": ("h1{font-family:Bahnschrift,sans-serif}", "@font-face{font-family:Futura;src:url(f.woff2)}h1{font-family:Futura}i{font-family:system-ui}"),
        "pressure": ("<p>Only 2 left! 7 people are viewing this</p>", "<p>Two left turns after the bridge. 7 people came</p>"),
        "tiny-text": ("a{font-size:9px}", "a{font-size:14px}"),
        "fixed-width": ("main{width:1200px}", "main{max-width:1200px}"),
        "low-contrast": ("body{color:#ccc;background:#fff}", "a:disabled{color:#ccc;background:#fff}b{color:#222;background:#fff}"),
        "field-label": ('<input placeholder="Email">', '<label>Email <input></label><label for="n">Name</label><input id="n">'),
        "icon-button": ("<button><svg></svg></button>", '<button aria-label="Close"><svg></svg></button><button><svg></svg> Close</button>'),
        "cream-serif": ("body{background:#f5efe6;font-family:X,serif}a{color:#c4622d}", "body{background:#f5efe6;font-family:X,sans-serif}a{color:#c4622d}"),
        "black-neon": ("body{background:#0a0a0a}a{color:#c6ff00}", "body{background:#0a0a0a}a{color:#d8d0c0}"),
        "viewport": ('<html lang="en">', '<html lang="en"><meta name="viewport" content="width=device-width">'),
        "html-lang": ("<html><body>", '<html lang="ur" dir="rtl"><body>'),
        "one-radius": ("a{border-radius:12px}" * 8, "a{border-radius:12px}b{border-radius:4px}" * 4),
    }

    def test_each_rule_fires_and_stays_quiet(self):
        for rule, (bad, good) in self.CASES.items():
            with self.subTest(rule=rule):
                self.assertIn(rule, rules(bad))
                self.assertNotIn(rule, rules(good))

    def test_every_rule_has_a_case(self):
        self.assertEqual({r[0] for r in ui_check.RULES} | {
            "html-lang", "one-radius", "low-contrast", "field-label", "icon-button", "cream-serif", "black-neon", "viewport"}, set(self.CASES))

    def test_jsx_arrow_does_not_end_the_tag(self):
        self.assertNotIn("img-alt", rules('<img onLoad={() => done()} alt="Cat" />'))
        self.assertNotIn("img-alt", rules("<img {...props} />"))
        self.assertIn("img-alt", rules('<img data-alt="x" src="a.png">'))

    def test_accessible_custom_control_is_allowed(self):
        self.assertNotIn("click-on-div", rules('<div role="button" tabIndex={0} onClick={go}>'))

    def test_vue_and_svelte_clicks(self):
        self.assertIn("click-on-div", rules('<div @click="go">Go</div>'))
        self.assertIn("click-on-div", rules('<li on:click={go}>Go</li>'))

    def test_comments_are_skipped_and_lines_kept(self):
        self.assertEqual(rules("/* transition: all */"), set())
        found = ui_check.check_text("<!-- a\nb -->\n<img src=a>")
        self.assertEqual(found[0]["line"], 3)

    def test_the_word_alt_in_a_value_is_not_alt_text(self):
        self.assertIn("img-alt", rules('<img src="x.png" class="alt">'))
        self.assertNotIn("img-alt", rules('<img :src="x" :alt="name">'))

    def test_line_comments_are_skipped_in_code_but_addresses_stay(self):
        def names(text, file):
            return {f["rule"] for f in ui_check.check_text(text, file)}
        self.assertEqual(names("// never use transition: all here", "a.js"), set())
        self.assertIn("img-alt", names('const a = <img src="https://x.test/a.png" />', "a.jsx"))

    def test_wrapper_that_only_stops_bubbling_is_allowed(self):
        self.assertNotIn("click-on-div", rules("<div onClick={e => e.stopPropagation()}>"))
        self.assertIn("click-on-div", rules("<div onClick={e => { e.stopPropagation(); close() }}>"))

    def test_shorthand_transition_and_gradient_from_variables(self):
        self.assertIn("transition-all", rules("a{transition:.3s ease}"))
        self.assertNotIn("transition-all", rules("a{transition:opacity .3s}"))
        self.assertIn("indigo-gradient", rules(":root{--a:#6366f1}h1{background:linear-gradient(90deg,var(--a),#fff)}"))

    def test_every_way_of_writing_a_colour_is_read(self):
        for stop in ("hsl(262 83% 58%)", "hsl(262, 83%, 58%)", "oklch(55% .25 290)", "oklch(0.55 0.25 290)", "rgb(124, 58, 237)", "#7c3aed"):
            self.assertIn("indigo-gradient", rules(f"a{{background:linear-gradient({stop}, #fff)}}"), stop)
        for stop in ("hsl(20 83% 58%)", "oklch(70% .15 60)", "#1d4ed8", "#14143c"):
            self.assertNotIn("indigo-gradient", rules(f"a{{background:linear-gradient({stop}, #fff)}}"), stop)
        self.assertIn("low-contrast", rules("p{color:oklch(85% 0 0);background:hsl(0 0% 100%)}"))
        self.assertNotIn("low-contrast", rules("p{color:oklch(30% 0 0);background:hsl(0 0% 100%)}"))

    def test_three_equal_columns_written_out(self):
        self.assertIn("three-equal", rules(".g{grid-template-columns: 1fr 1fr 1fr}"))
        for other in ("1fr 1fr", "1fr 1fr 1fr 1fr", "2fr 1fr 1fr", "1fr 1fr 1fr 80px"):
            self.assertNotIn("three-equal", rules(f".g{{grid-template-columns: {other}}}"), other)

    def test_component_field_with_an_id_gets_the_benefit_of_the_doubt(self):
        self.assertEqual(ui_check.check_text('<input id={id} />', "Field.tsx"), [])

    def test_ignore_comment_silences_only_that_rule(self):
        text = "/* ui-check-ignore: three-equal */ a{grid-template-columns:repeat(3,1fr);transition:all 1s}"
        self.assertEqual(rules(text), {"transition-all"})
        self.assertNotIn("lorem", rules("<!-- ui-check-ignore: lorem --><p>Lorem ipsum</p>"))


class Speed(unittest.TestCase):
    def test_large_repetitive_files_finish_quickly(self):
        for piece in ("<div ", "<img ", "text-transform:uppercase;", "letter-spacing:1px;", "gradient(", ":hover{",
                      "uppercase ", "<h2>", "<html ", "border-radius:4px;", "<button>", "<label>", "<input ", "a:focus ", "{color:#fff;", "// "):
            with self.subTest(piece=piece):
                start = time.perf_counter()
                ui_check.check_text(piece * (200_000 // len(piece)), "a.jsx")
                ui_check.check_project({"a.css": "a{outline:none}" + piece * (200_000 // len(piece))})
                self.assertLess(time.perf_counter() - start, 5)


class ProjectRules(unittest.TestCase):
    def test_remedy_in_another_file_counts(self):
        self.assertIn("focus-removed", project_rules("a{outline:none}"))
        self.assertNotIn("focus-removed", project_rules("a{outline:none}", "a:focus-visible{outline:2px solid}"))
        self.assertIn("reduced-motion", project_rules("@keyframes x{}"))
        self.assertNotIn("reduced-motion", project_rules("@keyframes x{}", "@media (prefers-reduced-motion:reduce){}"))

    def test_a_focus_style_that_draws_nothing_is_not_a_remedy(self):
        self.assertIn("focus-removed", project_rules(".a:focus{outline:none}"))
        self.assertNotIn("focus-removed", project_rules(".a:focus{outline:none;box-shadow:0 0 0 3px red}"))
        self.assertNotIn("focus-removed", project_rules('<a class="outline-none focus-visible:ring-2">'))

    def test_remedy_only_in_a_comment_does_not_count(self):
        self.assertIn("reduced-motion", project_rules("@keyframes x{} /* todo prefers-reduced-motion */"))


class Contrast(unittest.TestCase):
    def test_known_values(self):
        self.assertAlmostEqual(ui_check.contrast("#000", "#fff"), 21, places=2)
        self.assertAlmostEqual(ui_check.contrast("#777777", "#ffffff"), 4.48, places=2)

    def test_just_below_threshold_is_not_rounded_up(self):
        code, out = run("contrast", "#777", "#fff")
        self.assertEqual(code, 1)
        self.assertNotIn("4.5", out)

    def test_bad_colour(self):
        self.assertEqual(run("contrast", "red", "#fff")[0], 2)
        self.assertEqual(run("contrast", "rgb(0, 0, 300)", "#fff")[0], 2)

    def test_oklch_and_hsl_match_known_values(self):
        for colour, expected in (("oklch(62.8% 0.2577 29.23)", "#ff0000"), ("oklch(100% 0 0)", "#ffffff"), ("hsl(120 100% 25%)", "#008000")):
            self.assertAlmostEqual(ui_check.luminance(colour), ui_check.luminance(expected), delta=0.004)

    def test_rgb_colour(self):
        self.assertEqual(run("contrast", "rgb(0,0,0)", "#fff")[0], 0)


class CommandLine(unittest.TestCase):
    def test_exit_codes(self):
        with tempfile.TemporaryDirectory() as folder:
            page = Path(folder) / "a.html"
            page.write_text("<p>Trusted by 10k+ teams</p>", encoding="utf-8")
            self.assertEqual(run(folder)[0], 0)
            self.assertEqual(run(folder, "--strict")[0], 1)
            page.write_text("<img src=a>", encoding="utf-8")
            self.assertEqual(run(folder)[0], 1)

    def test_missing_and_empty_paths_are_not_a_pass(self):
        self.assertEqual(run("no-such-folder")[0], 2)
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(run(folder)[0], 2)

    def test_dependencies_are_skipped(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "node_modules").mkdir()
            (Path(folder) / "node_modules" / "x.html").write_text("<img src=a>", encoding="utf-8")
            (Path(folder) / "a.css").write_text("a{color:red}", encoding="utf-8")
            self.assertEqual(run(folder)[0], 0)


if __name__ == "__main__":
    unittest.main()
