"""Guard the reader-facing HTML editions in notes/.

The articles in GENERATED are built by notes/render.py. The interactive
wavelets, fibonacci, clock and haagerup articles are standalone. These are static checks (stdlib
only, no browser, no network): dead local links, unparsed math, remote assets,
dropped formulae, and (when fmd is installed) an edition older than its source.
"""
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

NOTES = Path(__file__).resolve().parents[1] / "notes"
GENERATED = (
    "overview", "cubic", "folding", "disk", "construction", "annulus",
    "banks", "fine-graining", "paired-chain", "tricritical", "programme", "inverse",
)
EDITIONS = GENERATED + ("wavelets", "fibonacci", "clock", "haagerup")


class Scan(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.remote, self.bad_math, self.n_math = [], [], [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.n_math += tag == "math"
        if tag == "merror" or (tag == "span" and "math" in (a.get("class") or "").split()):
            self.bad_math.append(tag)
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        for key in ("src", "href"):
            v = (a.get(key) or "").strip()
            if tag != "a" and re.match(r"(https?:)?//", v):
                self.remote.append(v)
        for m in re.findall(r"url\(\s*['\"]?((?:https?:)?//[^)'\"]+)", a.get("style") or ""):
            self.remote.append(m)

    def handle_data(self, data):
        if self.lasttag == "style":
            self.remote += re.findall(r"(?:@import\s+|url\(\s*)['\"]?((?:https?:)?//[^)'\";\s]+)", data)


def scan(html):
    s = Scan()
    s.feed(html)
    return s


def dead_local_links(links, base):
    out = []
    for h in links:
        if re.match(r"([a-z][a-z0-9+.-]*:|//|#)", h, re.I):
            continue
        if not (base / h.split("#")[0].split("?")[0]).resolve().exists():
            out.append(h)
    return out


def markdown_formulae(md):
    """Display and inline $-formulae, ignoring code and escaped dollars."""
    md = re.sub(r"```.*?```|`[^`\n]*`", "", md, flags=re.S).replace(r"\$", "")
    display = re.findall(r"\$\$.*?\$\$", md, flags=re.S)
    rest = re.sub(r"\$\$.*?\$\$", "", md, flags=re.S)
    return len(display) + len(re.findall(r"\$[^$\n]+\$", rest))


class Editions(unittest.TestCase):
    def html(self, name):
        return (NOTES / f"{name}.html").read_text(encoding="utf-8")

    def test_local_links_resolve(self):
        for n in EDITIONS:
            self.assertEqual(dead_local_links(scan(self.html(n)).links, NOTES), [], n)

    def test_math_parsed(self):
        for n in EDITIONS:
            self.assertEqual(scan(self.html(n)).bad_math, [], n)

    def test_illustrated_notes_keep_accessible_svg(self):
        for name in ("overview", "disk", "construction", "fine-graining", "paired-chain", "tricritical",
                     "clock", "haagerup"):
            figures = re.findall(r"<svg\b.*?</svg>", self.html(name), re.S)
            self.assertTrue(figures, name)
            for raw in figures:
                root = ET.fromstring(raw)
                for tag in ("title", "desc"):
                    self.assertTrue(root.findtext("{*}" + tag), f"{name} missing {tag}")

    def test_no_network_assets(self):
        for n in EDITIONS:
            self.assertEqual(scan(self.html(n)).remote, [], n)

    def test_no_dollars_next_to_rendered_math(self):
        for name in GENERATED:
            # A missing closing dollar can silently turn a display into inline maths.
            self.assertNotRegex(self.html(name), r"\$\s*<math\b|</math>\s*\$", name)

    def test_no_formula_dropped(self):
        for n in GENERATED:
            want = markdown_formulae((NOTES / f"{n}.md").read_text(encoding="utf-8"))
            self.assertGreater(want, 0, n)
            self.assertGreaterEqual(scan(self.html(n)).n_math, want, n)

    @unittest.skipUnless(shutil.which("fmd"), "fmd not installed")
    def test_edition_is_built_from_source(self):
        def body(h):
            return re.search(r"<body.*</body>", h, re.S).group(0)  # fonts live in <head>

        with tempfile.TemporaryDirectory() as d:
            for n in GENERATED:
                out = Path(d) / f"{n}.html"
                subprocess.run([sys.executable, NOTES / "render.py", NOTES / f"{n}.md", out],
                               check=True, stdout=subprocess.DEVNULL)
                self.assertEqual(body(out.read_text(encoding="utf-8")), body(self.html(n)),
                                 f"Rebuild with python3 notes/render.py notes/{n}.md notes/{n}.html")


class Negative(unittest.TestCase):
    def test_external_style_assets(self):
        s = scan('<style>@import "//example.org/font.css"; p{background:url(https://example.org/bg)}</style>')
        self.assertEqual(s.remote, ["//example.org/font.css", "https://example.org/bg"])

    def test_detects_bad_math_and_links(self):
        s = scan('<p><span class="math inline">x_</span><math><merror/></math>'
                 '<a href="nope.md">a</a><link href="https://x.org/f.css"></p>')
        self.assertEqual(s.bad_math, ["span", "merror"])
        self.assertEqual(dead_local_links(s.links, NOTES), ["nope.md"])
        self.assertEqual(s.remote, ["https://x.org/f.css"])

    def test_formula_counter_skips_code_and_escapes(self):
        self.assertEqual(markdown_formulae("$a$ `$b$` \\$5 $$c$$ ```\n$d$\n```"), 2)


if __name__ == "__main__":
    unittest.main()
