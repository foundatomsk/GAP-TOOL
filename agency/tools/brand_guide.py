#!/usr/bin/env python3
"""One-page brand guide: brand/guide.html and guide.pdf from the facts in brand/brand.md.

    python3 tools/brand_guide.py          # writes brand/guide.html and brand/guide.pdf (letter, one page)

This is the studio's own guide and the template for the one-page guide a
Brand Sprint hands over (CLAUDE.md price list). Name, palette, type, voice
and the layout rules on one sheet; the wordmark and mark from brand/. A
client's guide comes from the same page:

    python3 tools/brand_guide.py --client marlow-bakes
        reads clients/<slug>/brand.yaml (copied from clients/_template/brand.yaml by
        new_client.py), the wordmark at clients/<slug>/assets/logo.svg and the mark at
        assets/logo-mark.svg (the wordmark stands in if there is no mark), and writes
        clients/<slug>/deliverables/guide.html and guide.pdf.
"""
import os
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
BRAND = os.path.join(ROOT, "brand")

FACTS = {
    "name": "High Tide Studios",
    "short": "High Tide",
    "line": "New York",
    "date": "Draft 01 · 10 December 2026",
    "never": "Never “HTS” in public. Tagline in bios only, never on the logo.",
    "palette": [("Ink", "#141414", "text, logo"), ("Paper", "#f4efe6", "backgrounds"),
                ("Accent", "#d8321f", "one per layout, max"), ("Muted", "#7a756d", "captions, labels, rules"),
                ("Field", "#e4ddd0", "image wells, placeholders")],
    "type": [("Display", "Helvetica Neue 700, tight (−0.02em), sentence case", "'Helvetica Neue',Helvetica,Arial,sans-serif", "700", "Design for brands and for ourselves."),
             ("Text", "Georgia 400: body copy, long captions, paragraphs", "Georgia,'Times New Roman',serif", "400", "A brief written by someone who has done it before."),
             ("Labels", "SF Mono 500, uppercase, 0.08em: anything that counts or measures", "'SF Mono',Menlo,Consolas,monospace", "500", "1080 × 1350 · 90 PX MARGIN · ONE ACCENT")],
    "voice": ["Plain, specific, dry.", "Hook under eight words, one idea, one ask.",
              "No hype words, no exclamation marks in client email, one emoji at most.",
              "Say plainly that a model designs and a person approves."],
    "layout": ["8 pt grid. Margins one twelfth of the short side.", "One accent per layout. Photography or illustration, not both.",
               "Text sets left. Centre only a single word or a mark.", "Mark never under 24 px, wordmark never under 180 px; clear space the height of the mark.",
               "A rule in the accent under the content, above the footer, on every post and page."],
    "files": "brand/logo.svg · brand/logo-mark.svg · brand/palette.css · brand/post-template.html · brand/sizes.md",
}
LOGO = {"wordmark": os.path.join(BRAND, "logo.svg"), "mark": os.path.join(BRAND, "logo-mark.svg")}

CSS = """
@page { size: letter; margin: 0; }
html, body { margin:0; background:#fff; }
body { font-family: Georgia,'Times New Roman',serif; color:#141414; }
.page { width:8.5in; height:11in; box-sizing:border-box; padding:.55in .6in .5in; background:#f4efe6; position:relative; overflow:hidden; }
.head { display:flex; justify-content:space-between; align-items:flex-start; }
.head img { height:.9in; }
.head .meta { text-align:right; font:500 8.5pt/1.5 'SF Mono',Menlo,Consolas,monospace; letter-spacing:.08em; text-transform:uppercase; color:#7a756d; }
h1 { font:700 24pt/1 'Helvetica Neue',Helvetica,Arial,sans-serif; letter-spacing:-.02em; margin:.22in 0 0; }
h1 small { display:block; font:400 11pt/1.4 Georgia,serif; letter-spacing:0; color:#7a756d; margin-top:6pt; }
h2 { font:500 8.5pt/1 'SF Mono',Menlo,Consolas,monospace; letter-spacing:.1em; text-transform:uppercase; color:#7a756d; margin:.2in 0 .08in; padding-top:.07in; border-top:1.5pt solid #141414; }
.cols { display:grid; grid-template-columns:1fr 1fr; column-gap:.4in; }
.swatches { display:grid; grid-template-columns:repeat(5,1fr); gap:.08in; }
.sw div { height:.5in; border:.75pt solid #141414; }
.sw b { display:block; font:700 9pt/1.2 'Helvetica Neue',Helvetica,Arial,sans-serif; margin-top:4pt; }
.sw span { display:block; font:500 7.5pt/1.3 'SF Mono',Menlo,Consolas,monospace; color:#7a756d; }
.type .row { display:grid; grid-template-columns:1.1in 1fr; gap:.12in; align-items:baseline; padding:3pt 0; border-bottom:.5pt solid #c9c2b6; }
.type .row:last-child { border-bottom:0; }
.type .k { font:500 8pt/1.4 'SF Mono',Menlo,Consolas,monospace; color:#7a756d; text-transform:uppercase; letter-spacing:.08em; }
.type .k i { display:block; font:400 7.5pt/1.3 Georgia,serif; text-transform:none; letter-spacing:0; font-style:normal; }
ul { margin:0; padding:0; list-style:none; font:400 9pt/1.4 Georgia,serif; }
ul li { padding:2.5pt 0 2.5pt .16in; position:relative; }
ul li:before { content:""; position:absolute; left:0; top:.1in; width:.08in; height:1.5pt; background:#d8321f; }
.logos { display:flex; gap:.3in; align-items:center; }
.logos .well { background:#e4ddd0; padding:.1in .16in; display:flex; align-items:center; justify-content:center; }
.logos img { height:.42in; display:block; }
.rule { position:absolute; left:.6in; right:.6in; bottom:.7in; height:2pt; background:#d8321f; }
.foot { position:absolute; left:.6in; right:.6in; bottom:.42in; display:flex; justify-content:space-between; font:500 7.5pt/1 'SF Mono',Menlo,Consolas,monospace; letter-spacing:.08em; text-transform:uppercase; color:#7a756d; }
.foot b { color:#141414; font-family:'Helvetica Neue',Helvetica,Arial,sans-serif; font-weight:700; letter-spacing:0; font-size:9pt; }
"""


def build(facts=FACTS, logo=LOGO, out_dir=BRAND, name="guide"):
    f = facts
    sw = "".join(f'<div class="sw"><div style="background:{hx}"></div><b>{n}</b><span>{hx}<br>{use}</span></div>' for n, hx, use in f["palette"])
    ty = "".join(f'<div class="row"><div class="k">{k}<i>{d}</i></div><div style="font:{w} 13pt/1.2 {fam}">{s}</div></div>' for k, d, fam, w, s in f["type"])
    rel = lambda p: os.path.relpath(p, out_dir)
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{f['name']} · brand guide</title><style>{CSS}</style></head>
<body><div class="page">
<div class="head"><img src="{rel(logo['wordmark'])}" alt="{f['name']} wordmark"><div class="meta">Brand guide · one page<br>{f['date']}</div></div>
<h1>{f['name']}<small>Short form “{f['short']}”. Line under the name on documents: “{f['line']}”. {f['never']}</small></h1>
<h2>Palette</h2><div class="swatches">{sw}</div>
<h2>Type</h2><div class="type">{ty}</div>
<div class="cols"><div><h2>Voice</h2><ul>{"".join(f"<li>{v}</li>" for v in f["voice"])}</ul></div>
<div><h2>Layout</h2><ul>{"".join(f"<li>{v}</li>" for v in f["layout"])}</ul></div></div>
<h2>Marks</h2><div class="logos"><div class="well"><img src="{rel(logo['wordmark'])}" alt=""></div><div class="well"><img src="{rel(logo['mark'])}" alt=""></div>
<ul style="flex:1"><li>Wordmark on paper; the mark alone for avatars and favicons.</li><li>Live type in the SVG: outline before a final asset.</li><li>Files: {f['files']}</li></ul></div>
<div class="rule"></div><div class="foot"><span><b>{f['name']}</b> · {f['line']}</span><span>A model drafts · a person decides</span></div>
</div></body></html>"""
    html_path = os.path.join(out_dir, name + ".html")
    pdf_path = os.path.join(out_dir, name + ".pdf")
    with open(html_path, "w", encoding="utf-8") as fh:
        fh.write(html)
    subprocess.run(["node", os.path.join(HERE, "render_pdf.js"), html_path, pdf_path], check=True, stdout=subprocess.DEVNULL)
    return html_path, pdf_path


def client_guide(slug):
    folder = os.path.join(ROOT, "clients", slug)
    spec = os.path.join(folder, "brand.yaml")
    if not os.path.exists(spec):
        sys.exit(f"no {os.path.relpath(spec, ROOT)}; copy clients/_template/brand.yaml and fill it")
    with open(spec, encoding="utf-8") as fh:
        facts = yaml.safe_load(fh)
    missing = [k for k in FACTS if k not in facts]
    if missing:
        sys.exit(f"{os.path.relpath(spec, ROOT)} is missing: {', '.join(missing)}")
    facts["palette"] = [tuple(x) for x in facts["palette"]]
    facts["type"] = [tuple(x) for x in facts["type"]]
    if len(facts["palette"]) != 5:
        sys.exit("palette needs exactly five swatches (the page has five wells)")
    wordmark = os.path.join(folder, "assets", "logo.svg")
    mark = os.path.join(folder, "assets", "logo-mark.svg")
    if not os.path.exists(wordmark):
        sys.exit(f"no {os.path.relpath(wordmark, ROOT)}")
    if not os.path.exists(mark):
        mark = wordmark
    out = os.path.join(folder, "deliverables")
    os.makedirs(out, exist_ok=True)
    return build(facts, {"wordmark": wordmark, "mark": mark}, out)


if __name__ == "__main__":
    if "--client" in sys.argv:
        paths = client_guide(sys.argv[sys.argv.index("--client") + 1])
    else:
        paths = build()
    for p in paths:
        print("wrote", os.path.relpath(p, ROOT))
