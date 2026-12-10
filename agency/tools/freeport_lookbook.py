#!/usr/bin/env python3
"""Freeport Drop 001 lookbook shell: eight letter pages, photo slots filled from assets/photos/ when they exist.

    python3 tools/freeport_lookbook.py        # brands/freeport/decks/lookbook.html and .pdf

Pages: cover; the method (the line, the label, the declaration); one page per cleared
piece (001-03 to 001-06) with the on-body photo, the print detail and the label macro;
the Customs Desk; the fact sheet and contact. Each photo slot looks for the sample-day
select named in spec/sample-day.md (`assets/photos/001-0N-<view>-01.jpg`); until the
file exists the flat render stands in for the front view and the other slots show
the shot they are waiting for (the desk page wants `desk-<view>-01.jpg`). Prices and names come from store/catalog.yaml; the
held pieces (001-01, 001-02) are listed on the last page without imagery. DRAFT stamp
until the name clears. Rebuild after sample day with the same command.
"""
import os
import subprocess
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeport_artwork as fa  # noqa: E402
import freeport_presskit as pk  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = fa.ROOT
FP = os.path.join(ROOT, "brands", "freeport")
OUT = os.path.join(FP, "decks")
PHOTOS = os.path.join(FP, "assets", "photos")
BLANKS = {"FP-001-03": "7.5 oz boxy tee", "FP-001-04": "7.5 oz boxy tee, puff ink",
          "FP-001-05": "7.5 oz boxy long sleeve", "FP-001-06": "14 oz brushed fleece hoodie"}
SLOTS = (("body-front", "On body, front", "1080 x 1350"),
         ("print-detail", "Print detail, straight on", "3000 px long edge"),
         ("label-macro", "Label at the hem, macro", "1080 x 1350"))

EXTRA_CSS = """
.lb { display:grid; grid-template-columns:1.25fr 1fr; gap:14pt; margin-top:4pt; }
.lb .main img, .lb .side img { width:100%; display:block; background:#fff; border:1px solid var(--rule); object-fit:cover; }
.lb .main img { aspect-ratio:0.8; }
.lb .side img { aspect-ratio:1.1; }
.slot { border:1.5px dashed var(--red); color:var(--red); display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; font-size:7.5pt; letter-spacing:.1em; text-transform:uppercase; padding:10pt; background:#fff; }
.lb .main .slot { aspect-ratio:0.8; } .lb .side .slot { aspect-ratio:1.1; margin-bottom:12pt; }
.slot b { font:700 9pt/1.2 Archivo, sans-serif; letter-spacing:0; text-transform:none; margin-bottom:4pt; }
.piece h2 { font-size:26pt; margin-bottom:2pt; } .piece .price { font-size:12pt; margin:0 0 10pt; color:var(--red); }
.piece .desc { font-size:9.5pt; max-width:5.5in; }
.method h1 { font-size:40pt; }
.declare { border:1px solid var(--ink); padding:10pt 12pt; font-size:8.5pt; margin:10pt 0; }
.declare b { display:block; font:700 8pt/1.2 Archivo, sans-serif; letter-spacing:.14em; margin-bottom:4pt; }
"""


def slot(sku, key, label, size, fallback=None):
    n = sku[-2:]
    stem = f"001-{n}" if sku.startswith("FP-001-0") and n != "00" else "desk"
    path = os.path.join(PHOTOS, f"{stem}-{key}-01.jpg")
    if os.path.exists(path):
        return f'<img src="{os.path.relpath(path, OUT)}">'
    if fallback and os.path.exists(fallback):
        return f'<img src="{os.path.relpath(fallback, OUT)}" style="object-fit:contain;background:{fa.PAPER}">'
    return f'<div class="slot"><b>{label}</b>{stem}-{key}-01.jpg · {size}<br>sample day, 22 Jan</div>'


def piece_page(p, n):
    sku, name = p["sku"], p["name"].replace(fa.Name + " ", "")
    render = os.path.join(FP, "assets", "products", f"{sku[-6:].lower()}-front.png")
    main = slot(sku, *SLOTS[0], fallback=render)
    sides = "".join(slot(sku, *s) for s in SLOTS[1:])
    body = (f'<div class="piece"><h2>{sku} · {name}</h2><p class="price">${p["price"]:.0f} · {BLANKS.get(sku, "")} · S to XL</p>'
            f'<p class="desc">{p.get("description", "").strip()}</p>'
            f'<div class="lb"><div class="main">{main}</div><div class="side">{sides}</div></div></div>')
    return pk.page(body, f"{n} / 8", kind="Lookbook")


def build():
    with open(os.path.join(ROOT, "store", "catalog.yaml"), encoding="utf-8") as f:
        cat = yaml.safe_load(f)
    products = {p["sku"]: p for p in cat["products"]}
    pages = []
    cover = ('<div class="meta">Lookbook · draft, December 2026 · photographs 22 January</div>'
             '<div class="big"><h1>FREEPORT</h1><div class="line">Drop 001 · Port of Entry. Six pieces, one red ink, '
             'printed in New York. Goods from everywhere, declared in New York.</div></div>')
    pages.append(pk.page(cover, "1 / 8", cls="cover", kind="Lookbook"))
    method = ('<div class="method"><h1>Declared.</h1>'
              '<p>Every reference on a Freeport piece is written on a woven label at the hem: what it is, where it came '
              'from, the coordinates. Objects, never emblems. One ink per drop. The shirt supplies the second colour.</p>'
              '<div class="declare"><b>Declaration · FP-1</b>Goods: one printed tee. Origin of references: as listed on the label. '
              'Port of entry: New York, 40.7N 74.0W. Declared by: the wearer. Inspected by: High Tide Studios.</div>'
              '<p>Designed by an AI model; cleared, produced and signed off by a person. Printed inside every neck.</p>'
              '<p class="hold">Photographs are shot on sample day, 22 January 2027 (the shot list is in spec/sample-day.md). '
              'Until then the flat renders stand in and the dashed boxes name the frame they wait for.</p></div>')
    pages.append(pk.page(method, "2 / 8", kind="Lookbook"))
    for i, sku in enumerate(("FP-001-03", "FP-001-04", "FP-001-05", "FP-001-06"), start=3):
        pages.append(piece_page(products[sku], i))
    desk = ('<h2>The Customs Desk</h2><p>One table, one stamp, forty declarations an hour. On drop day a visitor fills in '
            'the card (FP-2), has it stamped DECLARED and keeps it; the ledger keeps the port. The desk travels to stockists '
            'that want it.</p><div class="lb"><div class="main">'
            f'{slot("FP-001-00", "wide", "The desk, wide, with a visitor", "3000 px long edge")}</div><div class="side">'
            f'{slot("FP-001-00", "stamp", "The stamp coming down", "1080 x 1350")}'
            f'{slot("FP-001-00", "card", "A stamped card in a hand", "1080 x 1350")}</div></div>')
    pages.append(pk.page(desk, "7 / 8", kind="Lookbook"))
    held = [products[s] for s in ("FP-001-01", "FP-001-02")]
    facts = ('<h2>Drop 001 · Port of Entry</h2><table>'
             '<tr><td>Pieces</td><td>' + " · ".join(f'{products[s]["name"].replace(fa.Name + " ", "")} ${products[s]["price"]:.0f}' for s in ("FP-001-03", "FP-001-04", "FP-001-05", "FP-001-06")) + '</td></tr>'
             '<tr><td>Held</td><td>' + " · ".join(p["name"].replace(fa.Name + " ", "") for p in held) + ': a legal path is chosen before either is shown</td></tr>'
             '<tr><td>Blanks</td><td>7.5 oz boxy cotton tees and long sleeve; 14 oz brushed fleece hoodie</td></tr>'
             '<tr><td>Runs</td><td>100 to 150 per piece, printed once in New York, never reprinted</td></tr>'
             '<tr><td>Sizes</td><td>S to XL</td></tr>'
             '<tr><td>Drop</td><td>Thursday 11 February 2027, 11:00 New York; the drop list gets the link an hour early</td></tr>'
             '<tr><td>Where</td><td>[site]; stockists to be announced</td></tr>'
             '<tr><td>Contact</td><td>Leo Thompson, High Tide Studios · [email]</td></tr></table>'
             '<p class="hold">Draft. Numbers match store/catalog.yaml. Not for circulation until the name clears and Leo signs the pieces off.</p>')
    pages.append(pk.page(facts, "8 / 8", kind="Lookbook"))
    html = ('<!doctype html><html><head><meta charset="utf-8"><title>Freeport lookbook</title>'
            f'<style>{pk.CSS}{EXTRA_CSS}</style></head><body>{"".join(pages)}</body></html>')
    os.makedirs(OUT, exist_ok=True)
    html_path = os.path.join(OUT, "lookbook.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(fa.rename(html))
    pdf_path = os.path.join(OUT, "lookbook.pdf")
    subprocess.run(["node", os.path.join(HERE, "render_pdf.js"), html_path, pdf_path], check=True, stdout=subprocess.DEVNULL)
    print("wrote", os.path.relpath(pdf_path, ROOT))


if __name__ == "__main__":
    build()
