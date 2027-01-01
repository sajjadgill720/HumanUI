#!/usr/bin/env python3
"""Render a page at several widths, save screenshots, and measure what was drawn.

    python render_check.py page.html
    python render_check.py page.html --click "#book" --fill "#email=a@b.co" --click "#send"
                                                           also show the page after each of these steps, done in order
    python render_check.py page.html --full                 full-size pictures of every width
    python render_check.py http://localhost:3000/pricing

Needs Python 3.9 or later and an installed Chrome, Edge or Chromium. Nothing else.
Each picture is a set of screens in reading order, scrolled down the page. Look at them.
They are reduced, and the tablet width is measured but not pictured, because pictures are slow to read.
Web addresses must be on this computer (localhost), such as a dev server.

Exit code: 0 no defects, 1 defects found, 2 could not run.
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import urllib.error
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, quote, urlsplit

HEIGHTS = {"phone": 740, "tablet": 1024, "desktop": 800}
MOST_VIEWS = 8
LOCAL = {"localhost", "127.0.0.1", "::1"}
PREFIX = "/__nolookalike/"

# The page sits in a frame of the exact width, because browser windows refuse to be as narrow as a phone.
MEASURE = """<!DOCTYPE html><meta charset="utf-8"><style>body{margin:0}iframe{border:0;display:block}</style>
<iframe id="f" src="%(src)s" style="width:%(width)dpx;height:%(height)dpx"></iframe><pre id="result"></pre>
<script>
const f = document.getElementById('f');
f.onload = () => setTimeout(async () => {
  let out;
  try {
    const w = f.contentWindow;
    await w.document.fonts.ready;
    const code = await (await fetch('%(prefix)scheck.js')).text(), click = %(click)s;
    out = { missing: click.slice(0, 1).map(step => step[0]).find(at => !w.document.querySelector(at)), findings: w.eval(code), height: w.document.documentElement.scrollHeight };
  } catch (error) { out = { error: String(error) }; }
  document.getElementById('result').textContent = 'NOLOOKALIKE' + JSON.stringify(out) + 'END';
}, 1500);
</script>"""

SHOW = """<!DOCTYPE html><meta charset="utf-8"><style>
body{margin:0;background:#888;display:grid;gap:8px;grid-template-columns:repeat(%(columns)d,calc(%(width)dpx*%(scale)s))}
div{width:calc(%(width)dpx*%(scale)s);height:calc(%(height)dpx*%(scale)s);overflow:hidden}
iframe{border:0;width:%(width)dpx;height:%(height)dpx;background:#fff;transform:scale(%(scale)s);transform-origin:0 0}</style><body>
<script>
// One copy at a time: several animated copies running together stall each other for minutes.
const steps = %(click)s;
const show = ([y, ...rest]) => {
  if (y === undefined) return;
  const f = document.createElement('iframe'), box = document.createElement('div');
  f.src = '%(src)s';
  f.onload = () => {
    const go = () => {
      if (y >= 0) return f.contentWindow.scrollTo({ top: y, behavior: 'instant' });
      if (f.used) return;
      f.used = true;
      steps.slice(0, -y).forEach(([at, text], i) => setTimeout(() => {
        const el = f.contentDocument.querySelector(at), w = f.contentWindow;
        if (!el) return;
        const r = el.getBoundingClientRect();
        if (r.bottom < 0 || r.top > w.innerHeight) el.scrollIntoView({ block: 'center', behavior: 'instant' });
        if (text === null) return el.click();
        const kind = el.tagName === 'SELECT' ? w.HTMLSelectElement : el.tagName === 'TEXTAREA' ? w.HTMLTextAreaElement : w.HTMLInputElement;
        Object.getOwnPropertyDescriptor(kind.prototype, 'value').set.call(el, text);   // the way frameworks notice
        for (const type of ['input', 'change']) el.dispatchEvent(new w.Event(type, { bubbles: true }));
      }, i * 250));
    };
    go(); setTimeout(go, 600);
    setTimeout(() => { f.contentWindow.requestAnimationFrame = () => 0; show(rest); }, 1800 + (y < 0 ? -y * 250 : 0));
  };
  box.append(f); document.body.append(box);
};
show(%(offsets)s);
</script>"""


def find_browser(chosen=None):
    if chosen:
        return chosen if Path(chosen).is_file() else shutil.which(chosen)
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge"):
        if shutil.which(name):
            return shutil.which(name)
    places = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
              "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    for base in filter(None, map(os.environ.get, ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"))):
        places += [f"{base}/Google/Chrome/Application/chrome.exe", f"{base}/Microsoft/Edge/Application/msedge.exe"]
    return next((p for p in places if Path(p).is_file()), None)


class Handler(SimpleHTTPRequestHandler):
    """Serves the page's folder, or passes requests to a local dev server, plus the two frames."""
    origin = None

    def log_message(self, *args):
        pass

    def reply(self, body, kind="text/html; charset=utf-8", status=200):
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlsplit(self.path)
        if path.path == PREFIX + "check.js":
            return self.reply((Path(__file__).parent / "page_check.js").read_bytes(), "text/javascript; charset=utf-8")
        if path.path.startswith(PREFIX):
            q = {k: v[0] for k, v in parse_qs(path.query).items()}
            values = {"src": html.escape(q["src"]), "width": int(q["width"]), "height": int(q["height"]), "prefix": PREFIX,
                      "columns": int(q.get("columns", 1)), "offsets": json.dumps([int(y) for y in q.get("offsets", "0").split(",")]),
                      "scale": float(q.get("scale", 1)), "click": json.dumps(json.loads(q.get("click", "[]"))).replace("<", "\\u003c")}
            return self.reply(((SHOW if path.path.endswith("show") else MEASURE) % values).encode())
        if not self.origin:
            return super().do_GET()
        try:
            request = urllib.request.Request(self.origin + self.path, headers={"Accept": self.headers.get("Accept", "*/*")})
            with urllib.request.urlopen(request, timeout=20) as answer:
                self.reply(answer.read(), answer.headers.get("Content-Type", "application/octet-stream"), answer.status)
        except urllib.error.HTTPError as error:
            self.reply(error.read(), error.headers.get("Content-Type", "text/plain"), error.code)
        except OSError as error:
            self.reply(str(error).encode(), "text/plain", 502)


def is_blank(picture):
    """True if a PNG is all one colour, which means the capture failed. Its filtered bytes hold only a few values."""
    data, at, packed = picture.read_bytes(), 8, b""
    while at < len(data):
        size = int.from_bytes(data[at:at + 4], "big")
        if data[at + 4:at + 8] == b"IDAT":
            packed += data[at + 8:at + 8 + size]
        at += size + 12
    return len(set(zlib.decompress(packed))) < 6


def run_browser(browser, url, size, *extra, wait=20000):
    """A page that never stops moving can be too slow to draw without a graphics card, so the second try asks it to hold still."""
    try:
        return start_browser(browser, url, size, *extra, wait=wait, timeout=30)
    except subprocess.TimeoutExpired:
        return start_browser(browser, url, size, "--force-prefers-reduced-motion", *extra, wait=wait, timeout=50)


def start_browser(browser, url, size, *extra, wait, timeout):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) if sys.version_info >= (3, 10) else tempfile.TemporaryDirectory() as profile:
        command = [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run", "--no-default-browser-check",
                   "--disable-extensions", f"--user-data-dir={profile}", f"--window-size={size[0]},{size[1]}", f"--virtual-time-budget={wait}", *extra, url]
        if hasattr(os, "geteuid") and os.geteuid() == 0:
            command.insert(1, "--no-sandbox")  # Chrome refuses to start as root otherwise, as in most containers
        return subprocess.run(command, capture_output=True, timeout=timeout).stdout.decode("utf-8", "replace")


def check_width(browser, base, src, width, out, stem, click=None, full=False):
    height = HEIGHTS["phone" if width < 600 else "tablet" if width < 1000 else "desktop"]
    query = f"src={quote(src, safe='')}&width={width}&height={height}&click={quote(json.dumps(click or []), safe='')}"
    dumped = run_browser(browser, f"{base}{PREFIX}measure?{query}", (max(width, 800), height), "--dump-dom")
    match = re.search(r"NOLOOKALIKE(.*?)END</pre>", dumped, re.S)
    if not match:
        raise RuntimeError(f"no result at {width}px: the page may not have finished loading")
    result = json.loads(html.unescape(match.group(1)))
    if "error" in result:
        raise RuntimeError(f"at {width}px: {result['error']}")
    if result.get("missing"):
        raise RuntimeError(f"nothing on the page matches {result['missing']}")
    views = max(1, -(-result["height"] // height))
    shown = min(views, MOST_VIEWS)
    last = max(0, result["height"] - height)
    offsets = [round(i * last / (shown - 1)) for i in range(shown)] if shown > 1 else [0]
    if views <= MOST_VIEWS:
        offsets = [min(i * height, last) for i in range(shown)]
    offsets += [-n for n in range(1, len(click or []) + 1)]  # a view after each step
    tiles = len(offsets)
    columns = min(tiles, 4 if width < 600 else 3 if width < 1000 else 2)
    rows = -(-tiles // columns)
    scale = 1 if full else .75 if width < 600 else .55
    picture = out / f"{stem}-{width}.png"
    picture.unlink(missing_ok=True)  # an old picture must not pass for a new one
    pictured = full or not 600 <= width < 1000
    try:
        if pictured:
            run_browser(browser, f"{base}{PREFIX}show?{query}&scale={scale}&columns={columns}&offsets={','.join(map(str, offsets))}",
                        (int(columns * (width * scale + 8) - 8), int(rows * (height * scale + 8) - 8)), f"--screenshot={picture}", wait=sum(3000 + 250 * max(0, -y) for y in offsets))
    except subprocess.TimeoutExpired:
        pass  # keep the measurements and the other widths; the missing picture is reported
    return {"width": width, "page_height": result["height"], "screens": views, "shown": shown, "pictured": pictured,
            "screenshot": str(picture) if picture.exists() and not is_blank(picture) else None, "findings": result["findings"]}


def filling(step):
    """Splits '#email=a@b.co' or '[name="email"]=a@b.co' at the first = outside square brackets."""
    match = re.match(r"((?:\[[^\]]*\]|[^=\[])+)=(.*)", step, re.S)
    if not match:
        raise argparse.ArgumentTypeError("use SELECTOR=TEXT, such as #email=a@b.co")
    return [match.group(1).strip(), match.group(2)]


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("page", help="an HTML file, or an address on localhost")
    parser.add_argument("--out", default="ui-shots", help="folder for screenshots (default: ui-shots)")
    parser.add_argument("--widths", default="360,768,1280")
    parser.add_argument("--click", action="append", type=lambda at: [at, None], help="CSS selector to click: adds a picture of the page after it. Repeat for several steps")
    parser.add_argument("--fill", action="append", dest="click", type=filling, metavar="SELECTOR=TEXT", help="types into a field, or picks an option by its value, as a step between clicks")
    parser.add_argument("--full", action="store_true", help="full-size pictures, tablet width included")
    parser.add_argument("--root", help="folder that / means, if the page uses paths like /img/a.png")
    parser.add_argument("--browser", help="path to Chrome, Edge or Chromium")
    parser.add_argument("--json", action="store_true")
    options = parser.parse_args(argv)

    def stop(message):
        print(message, file=sys.stderr)
        return 2

    try:
        widths = [int(w) for w in options.widths.split(",")]
        assert all(200 <= w <= 4000 for w in widths)
    except (ValueError, AssertionError):
        return stop("--widths takes numbers from 200 to 4000, such as 360,1280")
    browser = find_browser(options.browser)
    if not browser:
        return stop("No Chrome, Edge or Chromium found. Pass --browser, or run page_check.js in any browser.")

    origin, folder = None, "."
    if re.match(r"https?://", options.page):
        address = urlsplit(options.page)
        if address.hostname not in LOCAL:
            return stop("Only pages on this computer (localhost) can be checked by address.")
        origin, src = f"{address.scheme}://{address.netloc}", (address.path or "/") + (f"?{address.query}" if address.query else "")
        stem = re.sub(r"\W+", "-", address.path).strip("-") or "page"
    else:
        page = Path(options.page).resolve()
        if not page.is_file():
            return stop(f"no such file: {options.page}")
        folder = Path(options.root).resolve() if options.root else page.parent
        if folder not in page.parents:
            return stop("--root must be a folder that contains the page")
        src, stem = "/" + quote(page.relative_to(folder).as_posix()), page.stem if page.stem != "index" else page.parent.name

    out = Path(options.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    handler = partial(type("Bound", (Handler,), {"origin": origin}), directory=str(folder))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        with ThreadPoolExecutor(3) as pool:
            jobs = [pool.submit(check_width, browser, f"http://127.0.0.1:{server.server_port}", src, w, out, stem, options.click, options.full) for w in widths]
            results = [job.result() for job in jobs]
    except (RuntimeError, OSError, subprocess.TimeoutExpired) as error:
        return stop(f"Could not check the page: {error}")
    finally:
        server.shutdown()
        server.server_close()

    if options.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for r in results:
            print(f"\n{r['width']}px  {r['screens']} screen(s) tall  {r['screenshot'] or ('SCREENSHOT FAILED: look at the page another way' if r['pictured'] else 'measured only')}")
            if r["pictured"] and r["shown"] < r["screens"]:
                print(f"  (screenshot shows {r['shown']} of {r['screens']} screens)")
            for f in r["findings"]:
                times = f" (x{f['count']})" if f["count"] > 1 else ""
                print(f"  {f['level']}  {f['rule']}{times}  {f['message']}")
                for where in f["where"]:
                    print(f"         {where}")
            if not r["findings"]:
                print("  nothing measured as wrong")
        print("\nNow open the screenshots, all in one message. This can't tell you whether the page is any good.")
    if any(r["pictured"] and not r["screenshot"] for r in results):
        return 2
    return 1 if any(f["level"] == "FIX" for r in results for f in r["findings"]) else 0


if __name__ == "__main__":
    sys.exit(main())
