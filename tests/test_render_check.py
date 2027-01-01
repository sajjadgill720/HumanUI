"""Runs the rendered check in a real browser. Skipped when none is installed."""
import contextlib
import io
import json
import sys
import tempfile
import threading
import unittest
import unittest.mock
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills" / "nolookalike" / "scripts"))
import render_check  # noqa: E402

HEAD = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>T</title><style>body{margin:0;font:16px/1.5 sans-serif}'
BAD = """<!DOCTYPE html><html><head><style>body{font:16px sans-serif}.dim{color:oklch(0.85 0 0)}.cut{width:60px;height:20px;overflow:hidden;white-space:nowrap}
.lid{position:absolute;left:0;top:300px;width:300px;height:80px;background:#fff}.under{position:absolute;left:10px;top:320px}</style></head><body>
<h1>Bad page</h1><h3>Skipped a level</h3><p class="dim">Pale grey words</p><p class="cut">This sentence is far too long</p>
<p style="font-size:9px">Tiny words</p><div style="width:900px;background:#eee">Wide block</div><p class="under">Hidden words</p><div class="lid"></div>
<input placeholder="Email"><button style="width:16px;height:16px;padding:0"><svg></svg></button><img src="missing.png">
<p style="background:linear-gradient(red,blue);color:#fff">On a gradient</p></body></html>"""
GOOD = HEAD + """button,input{min-height:44px;min-width:44px;font:inherit}.x{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.scroll{overflow-x:auto}.scroll div{width:900px}.dark{background:#123}.dark p{color:#fff;margin:0}</style></head><body>
<h1>Good page</h1><p>Read <a href="#a">this short guide</a> before you begin the work.</p><span class="x">For screen readers</span>
<label for="e">Email</label><input id="e"><button aria-label="Close"><svg width="20" height="20"></svg></button><button disabled style="color:#ccc">Send</button>
<div class="scroll"><div>A wide table</div></div><div class="dark"><p>Light on dark</p></div><p style="position:absolute;top:700px">Passing under the bar</p><div style="height:1500px"></div><p>End</p><div style="position:fixed;bottom:0;left:0;right:0;height:60px;background:#fff"></div><div style="height:80px"></div></body></html>"""


@unittest.skipUnless(render_check.find_browser(), "no Chrome, Edge or Chromium")
class Rendered(unittest.TestCase):
    def check(self, page, *extra):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "a page.html"
            file.write_text(page, encoding="utf-8")
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                code = render_check.main([str(file), "--json", "--widths", "360", "--out", folder, *extra])
            self.assertIn(code, (0, 1), out.getvalue())
            return code, json.loads(out.getvalue())[0]

    def test_defects_are_measured(self):
        code, result = self.check(BAD)
        self.assertEqual(code, 1)
        self.assertEqual(
            {"sideways-scroll", "contrast", "cut-off", "field-label", "control-name", "tiny-target", "img-alt", "broken-image", "html-lang",
             "page-title", "viewport", "tiny-text", "covered", "text-on-picture", "heading-skip"} - {f["rule"] for f in result["findings"]}, set())

    def test_a_sound_page_is_clean_and_really_pictured(self):
        code, result = self.check(GOOD)
        self.assertEqual((code, result["findings"]), (0, []))
        self.assertGreater(result["screens"], 1)
        self.assertTrue(result["screenshot"])

    def test_a_page_that_never_stops_drawing_is_still_pictured(self):
        moving = GOOD.replace("<p>End</p>", """<canvas width="1400" height="4000" style="width:100%"></canvas><p>End</p><script>
const c = document.querySelector('canvas').getContext('2d'); let n = 0;
(function draw() { c.fillStyle = `hsl(${n++} 50% 50%)`; for (let i = 0; i < 400; i++) c.fillRect(i * 3, (n + i * 7) % 4000, 40, 40); requestAnimationFrame(draw); })();
</script>""")
        self.assertTrue(self.check(moving)[1]["screenshot"])

    def test_a_page_too_busy_to_draw_is_tried_again_standing_still(self):
        tries = []

        def start(browser, url, size, *extra, wait, timeout):
            tries.append(extra)
            if len(tries) == 1:
                raise render_check.subprocess.TimeoutExpired("chrome", 50)
            return "drawn"
        with unittest.mock.patch.object(render_check, "start_browser", start):
            self.assertEqual(render_check.run_browser("chrome", "about:blank", (1, 1), "--dump-dom"), "drawn")
        self.assertEqual(tries, [("--dump-dom",), ("--force-prefers-reduced-motion", "--dump-dom")])

    def test_click_adds_a_view_and_tablet_is_only_measured(self):
        page = GOOD.replace('aria-label="Close"', 'id="go" onclick="document.title=\'x\';document.getElementById(\'more\').hidden=false" aria-label="Close"').replace("<h1>", '<button id="more" hidden onclick="document.body.style.background=\'red\'">More</button><h1>')
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "p.html"
            file.write_text(page, encoding="utf-8")
            sizes = []
            for extra in ([], ["--click", "#go", "--click", "#more"]):
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    self.assertEqual(render_check.main([str(file), "--json", "--widths", "360,768", "--out", folder, *extra]), 0)
                phone, tablet = json.loads(out.getvalue())
                self.assertIsNone(tablet["screenshot"])
                sizes.append(Path(phone["screenshot"]).read_bytes()[16:24])
            self.assertNotEqual(*sizes)
            with contextlib.redirect_stderr(io.StringIO()) as problem:
                self.assertEqual(render_check.main([str(file), "--widths", "360", "--out", folder, "--click", "#nope"]), 2)
            self.assertIn("#nope", problem.getvalue())

    def test_every_step_gets_its_own_view(self):
        page = GOOD.replace("<h1>", """<h1 id="h">""").replace("</body>", """<form><input id="mail" aria-label="Mail" oninput="document.getElementById('h').textContent=this.value"></form></body>""")
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "p.html"
            file.write_text(page, encoding="utf-8")
            tall = []
            for steps in ([], ["--fill", "#mail=a@b.co"], ["--fill", "#mail=a=b"] + ["--click", "#h"] * 5):
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(render_check.main([str(file), "--widths", "360", "--out", folder, *steps]), 0)
                tall.append(Path(folder, "p-360.png").read_bytes()[16:24])
            self.assertEqual(len(set(tall)), 3)
        self.assertEqual(render_check.filling('[name="a=b"]=x=y'), ['[name="a=b"]', "x=y"])

    def test_dead_areas_are_questioned_and_hidden_boxes_put_back(self):
        block = '<div style="height:900px;overflow:hidden;position:relative">%s<p style="margin:0">Top</p><p style="position:absolute;top:1200px">Hidden</p></div>'
        found = lambda inside: {f["rule"] for f in self.check(HEAD + "</style></head><body><h1>T</h1>" + block % inside + "</body></html>", "--widths", "1280")[1]["findings"]}
        self.assertIn("dead-area", found(""))
        self.assertNotIn("dead-area", found('<svg style="position:absolute;top:0" width="1280" height="900" aria-hidden="true"></svg>'))

    def test_dev_server_address(self):
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "shop.html").write_text(GOOD, encoding="utf-8")
            quiet = type("Quiet", (SimpleHTTPRequestHandler,), {"log_message": lambda *a: None})
            server = ThreadingHTTPServer(("127.0.0.1", 0), partial(quiet, directory=folder))
            threading.Thread(target=server.serve_forever, daemon=True).start()
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    code = render_check.main([f"http://127.0.0.1:{server.server_port}/shop.html", "--widths", "360", "--out", folder])
            finally:
                server.shutdown()
                server.server_close()
            self.assertEqual(code, 0)


class BadInput(unittest.TestCase):
    def test_refusals(self):
        for args in (["missing.html"], ["https://example.com"], ["x.html", "--widths", "wide"]):
            with self.subTest(args=args), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(render_check.main(args), 2)


if __name__ == "__main__":
    unittest.main()
