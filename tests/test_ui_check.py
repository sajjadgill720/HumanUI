"""Run with:  python -m unittest discover tests"""
import contextlib
import io
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "humanui" / "scripts"))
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
        "html-lang": ("<html><body>", '<html lang="ur" dir="rtl"><body>'),
        "one-radius": ("a{border-radius:12px}" * 8, "a{border-radius:12px}b{border-radius:4px}" * 4),
    }

    def test_each_rule_fires_and_stays_quiet(self):
        for rule, (bad, good) in self.CASES.items():
            with self.subTest(rule=rule):
                self.assertIn(rule, rules(bad))
                self.assertNotIn(rule, rules(good))

    def test_every_rule_has_a_case(self):
        self.assertEqual({r[0] for r in ui_check.RULES} | {"html-lang", "one-radius"}, set(self.CASES))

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

    def test_ignore_comment_silences_only_that_rule(self):
        text = "/* ui-check-ignore: three-equal */ a{grid-template-columns:repeat(3,1fr);transition:all 1s}"
        self.assertEqual(rules(text), {"transition-all"})
        self.assertNotIn("lorem", rules("<!-- ui-check-ignore: lorem --><p>Lorem ipsum</p>"))


class Speed(unittest.TestCase):
    def test_large_repetitive_files_finish_quickly(self):
        for piece in ("<div ", "<img ", "text-transform:uppercase;", "letter-spacing:1px;", "gradient(", ":hover{",
                      "uppercase ", "<h2>", "<html ", "border-radius:4px;"):
            with self.subTest(piece=piece):
                start = time.perf_counter()
                ui_check.check_text(piece * (200_000 // len(piece)))
                self.assertLess(time.perf_counter() - start, 5)


class ProjectRules(unittest.TestCase):
    def test_remedy_in_another_file_counts(self):
        self.assertIn("focus-removed", project_rules("a{outline:none}"))
        self.assertNotIn("focus-removed", project_rules("a{outline:none}", "a:focus-visible{outline:2px solid}"))
        self.assertIn("reduced-motion", project_rules("@keyframes x{}"))
        self.assertNotIn("reduced-motion", project_rules("@keyframes x{}", "@media (prefers-reduced-motion:reduce){}"))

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
