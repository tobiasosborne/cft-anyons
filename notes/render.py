#!/usr/bin/env python3
"""Typeset a note from Markdown to one self-contained HTML essay.

    python3 notes/render.py                       # notes/overview.md -> notes/overview.html
    python3 notes/render.py notes/x.md notes/x.html

fmd does the Markdown, native MathML and font embedding (--font serif). This
script keeps fmd's embedded @font-face blocks, swaps in the essay stylesheet,
moves the dateline above the title, normalises MathML for browsers, and, when
the source contains the marker <!-- plate --> followed by a paragraph starting
"Plate.", sets that paragraph as the caption of the inline SVG plate below.
Standard library only. Exits non-zero if any maths fails to parse.
"""
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
DESCRIPTION = ("The programme to reconstruct a rigorous 1+1-dimensional "
               "conformal field theory from categorical input through families "
               "of local lattice models.")

CSS = r"""
:root {
  color-scheme: light dark;
  --paper: #fbfaf5;
  --ink: #23211d;
  --muted: #6c6759;
  --rule: #ddd8ca;
  --obs: #1d5a85;
  --state: #a2461f;
  --serif: "FMD Body", "Source Serif 4", Newsreader, "Iowan Old Style",
    "Palatino Linotype", Georgia, Cambria, "Times New Roman", serif;
  --mono: "FMD Mono", ui-monospace, Menlo, Consolas, monospace;
}
@media (prefers-color-scheme: dark) {
  :root {
    --paper: #171612;
    --ink: #e9e5da;
    --muted: #a09a8c;
    --rule: #3b3830;
    --obs: #86b6df;
    --state: #e39a78;
  }
}
*, *::before, *::after { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; text-size-adjust: 100%; }
body {
  margin: 0;
  background: var(--paper);
  color: var(--ink);
  font-family: var(--serif);
  font-size: clamp(1.0625rem, 0.99rem + 0.3vw, 1.25rem);
  line-height: 1.62;
  font-kerning: normal;
  font-feature-settings: "kern" 1, "liga" 1;
  text-rendering: optimizeLegibility;
  -webkit-font-smoothing: antialiased;
  hyphens: manual;
  overflow-wrap: break-word;
}
article {
  max-width: 35rem;
  margin: 0 auto;
  padding: clamp(2.75rem, 8vw, 6rem) 1.25rem clamp(4rem, 10vw, 8rem);
}
::selection { background: color-mix(in srgb, var(--obs) 25%, transparent); }

header { margin-bottom: 2.2rem; }
.kicker {
  margin: 0 0 1.1rem;
  font-size: 0.74rem;
  line-height: 1.4;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  color: var(--muted);
  hyphens: none;
}
h1 {
  margin: 0;
  font-size: clamp(2.15rem, 1.35rem + 3.6vw, 3.35rem);
  font-weight: 400;
  line-height: 1.07;
  letter-spacing: -0.018em;
  text-wrap: balance;
  hyphens: none;
}
header::after {
  content: "";
  display: block;
  width: 3rem;
  margin-top: 1.7rem;
  border-top: 1px solid var(--ink);
}

h2 {
  margin: 3.4rem 0 1rem;
  font-size: 1.38rem;
  font-weight: 700;
  line-height: 1.22;
  letter-spacing: -0.006em;
  text-wrap: balance;
  hyphens: none;
  break-after: avoid;
}
h2::before {
  content: "";
  display: block;
  width: 1.6rem;
  margin-bottom: 0.85rem;
  border-top: 1px solid var(--muted);
}

p { margin: 0 0 1.05em; text-wrap: pretty; }
article > p:first-of-type { font-size: 1.16em; line-height: 1.5; }
.question { font-size: 1.14em; line-height: 1.5; }
blockquote {
  margin: 1.35rem 0;
  padding: 0.1em 0 0.1em 1em;
  border-left: 3px solid var(--obs);
  font-size: 1.13em;
  line-height: 1.5;
}
blockquote p:last-child { margin-bottom: 0; }

a {
  color: inherit;
  text-decoration: underline;
  text-decoration-thickness: 1px;
  text-underline-offset: 0.18em;
  text-decoration-color: color-mix(in srgb, var(--obs) 55%, transparent);
}
a:hover { color: var(--obs); text-decoration-color: currentColor; }
a:focus-visible { outline: 2px solid var(--obs); outline-offset: 2px; border-radius: 2px; }

em { font-style: italic; }
strong { font-weight: 700; }

ul { margin: 0 0 1.2em; padding: 0; list-style: none; }
ol { margin: 0 0 1.2em; padding-left: 1.5em; }
li { margin: 0 0 0.75em; text-wrap: pretty; }
ul > li { position: relative; padding-left: 1.5em; }
ul > li::before { content: "\2013"; position: absolute; left: 0; color: var(--muted); }

/* mathematics, native MathML */
math { font-family: "Latin Modern Math", "STIX Two Math", "Cambria Math", "Noto Sans Math", math, serif; font-size: 1.05em; }
math[display="block"] {
  display: block math;
  margin: 1.5em 0;
  padding: 0.2em 0;
  font-size: 1.2em;
  text-align: center;
  overflow-x: auto;
  overflow-y: hidden;
}
span.math { font-family: var(--mono); background: #fff3cd; color: #7a5900; padding: 0 0.25em; }

/* the plate */
figure { margin: 2.4rem 0; padding: 0; }
figure svg { display: block; width: 100%; max-width: 30rem; height: auto; margin: 0 auto; overflow: visible; }
figcaption { margin: 0.9rem auto 0; max-width: 30rem; font-size: 0.9rem; line-height: 1.5; color: var(--muted); text-wrap: pretty; }
figcaption .label { font-style: italic; margin-right: 0.15em; }
figcaption .obs, .t-obs { color: var(--obs); font-weight: 700; }
figcaption .state, .t-state { color: var(--state); font-weight: 700; }
svg .mesh { stroke: var(--muted); stroke-width: 1.4; fill: none; }
svg .guide { stroke: var(--rule); stroke-width: 1; stroke-dasharray: 2 4; fill: none; }
svg .hot { stroke: var(--obs); stroke-width: 5; stroke-linecap: butt; fill: none; }
svg .a-obs { stroke: var(--obs); fill: var(--obs); stroke-width: 2; }
svg .a-state { stroke: var(--state); fill: var(--state); stroke-width: 2; }
svg text { font-family: var(--serif); font-size: 15px; fill: var(--muted); }
svg text.halo { paint-order: stroke; stroke: var(--paper); stroke-width: 5px; stroke-linejoin: round; }
svg text.obs { fill: var(--obs); }
svg text.state { fill: var(--state); }
svg text.strong { font-weight: 700; }
svg .sym { font-style: italic; }

@media (max-width: 26rem) {
  article { padding-left: 1rem; padding-right: 1rem; }
  math[display="block"] { font-size: min(1.05em, 4.95vw); }
}
@page {
  margin: 22mm 21mm;
  @bottom-center { content: counter(page); font: 10pt "FMD Body", serif; color: #555; }
}
@media print {
  :root { --paper: #fff; --ink: #000; --muted: #444; --rule: #bbb; --obs: #1d5a85; --state: #a2461f; }
  body { font-size: 11pt; line-height: 1.5; background: #fff; }
  article { max-width: none; padding: 0; }
  header { margin-bottom: 1.1rem; }
  header::after { margin-top: 1rem; }
  h1 { font-size: 28pt; }
  h2 { margin: 1.6rem 0 0.6rem; font-size: 14pt; break-inside: avoid; }
  h2::before { margin-bottom: 0.45rem; }
  p { orphans: 3; widows: 3; }
  figure { margin: 1.2rem 0; }
  figure svg { max-width: 24rem; }
  math[display="block"] { margin: 0.8em 0; }
  p:has(+ math[display="block"]) { break-after: avoid; }
  a { text-decoration-color: currentColor; }
  a[href^="http"]::after { content: " <" attr(href) ">"; font-size: 0.78em; color: var(--muted); overflow-wrap: anywhere; hyphens: none; }
  figure, ul, li, math[display="block"] { break-inside: avoid; }
}
"""

# --------------------------------------------------------------------------- plate

def plate_svg() -> str:
    x0, x1, yt, yb = 36, 324, 46, 214
    coarse = [x0 + 72 * j for j in range(5)]
    fine = [x0 + 36 * j for j in range(9)]
    out = []
    out.append('<svg viewBox="0 0 360 262" role="img" aria-labelledby="plate-title plate-desc" focusable="false">')
    out.append('<title id="plate-title">Observables refine from coarse to fine, states pull back from fine to coarse</title>')
    out.append('<desc id="plate-desc">Two horizontal meshes, one above the other. The upper coarse mesh n has four '
               'cells and carries the algebra A sub n. The lower fine mesh m has eight cells, each coarse cell '
               'split in two, and carries the algebra A sub m. The second coarse cell and its two fine cells are '
               'highlighted. A downward arrow on the left, labelled observables refine, runs from coarse to fine '
               'by alpha sub m comma n. An upward arrow on the right, labelled states pull back, runs from fine '
               'to coarse by composing a vacuum omega sub m with alpha sub m comma n.</desc>')
    for x in coarse:
        out.append(f'<line class="guide" x1="{x}" y1="{yt}" x2="{x}" y2="{yb}"/>')
    # meshes
    out.append(f'<line class="mesh" x1="{x0}" y1="{yt}" x2="{x1}" y2="{yt}"/>')
    out.append(f'<line class="mesh" x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}"/>')
    for x in fine:
        h = 7 if x in coarse else 4
        out.append(f'<line class="mesh" x1="{x}" y1="{yb-h}" x2="{x}" y2="{yb+h}"/>')
    for x in coarse:
        out.append(f'<line class="mesh" x1="{x}" y1="{yt-7}" x2="{x}" y2="{yt+7}"/>')
    # one observable and its refinement
    out.append(f'<line class="hot" x1="{coarse[1]}" y1="{yt}" x2="{coarse[2]}" y2="{yt}"/>')
    out.append(f'<line class="hot" x1="{coarse[1]}" y1="{yb}" x2="{coarse[2]}" y2="{yb}"/>')
    # arrows
    out.append('<line class="a-obs" x1="72" y1="64" x2="72" y2="192"/>')
    out.append('<polygon class="a-obs" points="72,203 65,189 79,189"/>')
    out.append('<line class="a-state" x1="288" y1="196" x2="288" y2="70"/>')
    out.append('<polygon class="a-state" points="288,58 281,72 295,72"/>')
    # labels, top and bottom rows
    out.append(f'<text x="{x0}" y="22">coarse mesh <tspan class="sym">n</tspan></text>')
    out.append(f'<text x="{x1}" y="22" text-anchor="end">algebra <tspan class="sym">A</tspan><tspan class="sym" dy="3" font-size="11">n</tspan></text>')
    out.append(f'<text x="{x0}" y="245">fine mesh <tspan class="sym">m</tspan></text>')
    out.append(f'<text x="{x1}" y="245" text-anchor="end">algebra <tspan class="sym">A</tspan><tspan class="sym" dy="3" font-size="11">m</tspan></text>')
    # direction labels
    out.append('<text class="halo obs strong" x="90" y="106">observables refine</text>')
    out.append('<text class="halo obs" x="90" y="125">coarse to fine by <tspan class="sym">α</tspan>'
               '<tspan class="sym" dy="3" font-size="11">m,n</tspan></text>')
    out.append('<text class="halo state strong" x="270" y="150" text-anchor="end">states pull back</text>')
    out.append('<text class="halo state" x="270" y="169" text-anchor="end">fine to coarse by <tspan class="sym">ω</tspan>'
               '<tspan class="sym" dy="3" font-size="11">m</tspan><tspan dy="-3">∘</tspan>'
               '<tspan class="sym">α</tspan><tspan class="sym" dy="3" font-size="11">m,n</tspan></text>')
    out.append('</svg>')
    return "\n".join(out)

# --------------------------------------------------------------------------- MathML

SCRIPT_HOLES = {"B": "ℬ", "E": "ℰ", "F": "ℱ", "H": "ℋ", "I": "ℐ",
                "L": "ℒ", "M": "ℳ", "R": "ℛ", "e": "ℯ", "g": "ℊ", "o": "ℴ"}

def script_letter(c: str) -> str:
    if c in SCRIPT_HOLES:
        return SCRIPT_HOLES[c]
    if "A" <= c <= "Z":
        return chr(0x1D49C + ord(c) - 65)
    if "a" <= c <= "z":
        return chr(0x1D4B6 + ord(c) - 97)
    return c

def tidy_mathml(html: str) -> str:
    # fmd wraps the letter in mrow for \mathcal{C} and omits it for \mathcal C.
    # Browsers can ignore mathvariant on mstyle, so use the Unicode letter.
    for token in (r"<mi>([A-Za-z])</mi>", r"<mrow><mi>([A-Za-z])</mi></mrow>"):
        html = re.sub(r'<mstyle mathvariant="script">' + token + r'</mstyle>',
                      lambda m: f"<mi>{script_letter(m.group(1))}</mi>", html)
    # Keep adjacent number tokens separate. They can be the base and exponent of a power.
    # punctuation and bars are operators
    html = re.sub(r"<mi>([.,|])</mi>", r"<mo>\1</mo>", html)
    # Keep brackets at text size next to large sums and integrals.
    html = re.sub(r"<mo>([()\[\]])</mo>", r'<mo stretchy="false">\1</mo>', html)
    return html

def validate_math(html: str) -> list[str]:
    problems = []
    if re.search(r'<span\b[^>]*\bclass="[^"]*\bmath\b[^"]*"', html):
        problems.append("fmd left unparsed LaTeX in a span.math")
    maths = re.findall(r"<math\b.*?</math>", html, flags=re.S)
    for i, m in enumerate(maths):
        try:
            root = ET.fromstring(m)
        except ET.ParseError as e:
            problems.append(f"math #{i+1} not well-formed XML ({e})")
            continue
        if not any(el.tag.endswith(("}mi", "}mn", "}mo")) for el in root.iter()):
            problems.append(f"math #{i+1} has no token elements")
        for el in root.iter():
            if el.tag.endswith("}merror"):
                problems.append(f"math #{i+1} contains a MathML error")
            if el.tag.endswith("}mstyle") and el.get("mathvariant"):
                problems.append(f"math #{i+1} keeps mathvariant on mstyle")
    return problems

# --------------------------------------------------------------------------- build

def run_fmd(src: Path) -> str:
    cmd = ["fmd", "render", str(src), "--no-config", "--font", "serif", "--allow-html", "--out", "-"]
    res = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return res.stdout

def build(src: Path, dst: Path) -> None:
    raw = run_fmd(src)
    fonts = "\n".join(re.findall(r"@font-face\s*\{.*?\}", raw, flags=re.S))
    title = re.search(r"<title>(.*?)</title>", raw, flags=re.S).group(1)
    body = re.search(r"<main[^>]*>(.*)</main>", raw, flags=re.S).group(1).strip()
    body = tidy_mathml(body)

    # dateline above the title
    m = re.match(r"(<h1[^>]*>.*?</h1>)\s*<p><em>(.*?)</em></p>\s*", body, flags=re.S)
    if not m:
        sys.exit("render.py: expected an h1 followed by an italic dateline paragraph")
    h1 = re.sub(r"<h1[^>]*>", "<h1>", m.group(1))
    header = f'<header>\n<p class="kicker">{m.group(2)}</p>\n{h1}\n</header>\n'
    body = header + body[m.end():]

    # plate
    pm = re.search(r"<!-- plate -->\s*<p>Plate\.\s*(.*?)</p>", body, flags=re.S)
    if pm:
        cap = pm.group(1)
        cap = re.sub(r"<strong>(observables)</strong>", r'<span class="obs">\1</span>', cap, flags=re.I)
        cap = re.sub(r"<strong>(states)</strong>", r'<span class="state">\1</span>', cap, flags=re.I)
        fig = (f"<figure>\n{plate_svg()}\n"
               f'<figcaption><span class="label">Plate.</span> {cap}</figcaption>\n</figure>')
        body = body[:pm.start()] + fig + body[pm.end():]

    # closing question
    body = re.sub(r'(<h2 id="first-question">.*?</h2>\s*)<p>', r'\1<p class="question">', body, flags=re.S)

    description = DESCRIPTION if src.stem == "overview" else title
    problems = validate_math(body)
    html = (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<meta name="color-scheme" content="light dark">\n'
        f'<meta name="description" content="{description}">\n'
        f"<title>{title}</title>\n<style>\n{fonts}\n{CSS}</style>\n</head>\n"
        f"<body>\n<article>\n{body}\n</article>\n</body>\n</html>\n"
    )
    if pm:
        try:
            ET.fromstring(re.search(r"<svg\b.*?</svg>", html, flags=re.S).group(0))
        except ET.ParseError as e:
            problems.append(f"plate SVG not well-formed ({e})")
    elif "<!-- plate -->" in body:
        problems.append("plate marker needs a caption starting with 'Plate.'")
    # References can link to any publisher. Reading the note itself must work offline.
    if re.search(r"""(?:\bsrc\s*=|url\()\s*['"]?(?:https?:)?//""", html, re.I):
        problems.append("network asset referenced")
    if problems:
        for p in problems:
            print("render.py: PROBLEM", p, file=sys.stderr)
        sys.exit(1)
    dst.write_text(html, encoding="utf-8")
    n_math = len(re.findall(r"<math\b", html))
    print(f"render.py: wrote {dst} ({len(html.encode('utf-8'))//1024} KiB, {n_math} formulae, plate {'yes' if pm else 'no'})")
    print("render.py: MathML and SVG parse cleanly, no network assets")

if __name__ == "__main__":
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "overview.md"
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_suffix(".html")
    build(src, dst)
