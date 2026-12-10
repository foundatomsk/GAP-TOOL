#!/usr/bin/env python3
"""Freeport wholesale line sheet and order form (one letter page each, for stockists; the seven-page production line sheet for printers is drop-001-line-sheet.html) from store/catalog.yaml.

    python3 tools/freeport_linesheet.py        # brands/freeport/decks/wholesale-line-sheet.html/.pdf and wholesale-order-form.html/.pdf

Rows come from the catalog (SKU, name, retail, colourways, image), so the sheet
and the store never disagree. Wholesale, minimums and terms are blanks until Leo
sets them (CLAUDE.md: never quote prices not in the file). Pieces under a legal
hold are listed as "held" with no price. The DRAFT stamp stays until the name
clears and Leo says the sheet may go out.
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
OUT = os.path.join(ROOT, "brands", "freeport", "decks")
# Blanks per piece, from brands/freeport/drop-001.md (the catalog carries no blank field)
BLANKS = {"FP-001-01": "7.5 oz boxy tee", "FP-001-02": "7.5 oz boxy tee", "FP-001-03": "7.5 oz boxy tee",
          "FP-001-04": "7.5 oz boxy tee", "FP-001-05": "7.5 oz boxy long sleeve", "FP-001-06": "14 oz brushed fleece hoodie"}

EXTRA_CSS = """
.ls td img { width:0.62in; height:0.62in; object-fit:contain; display:block; background:#fff; border:1px solid var(--rule); }
.ls td { font-size:8pt; padding:3pt 5pt; vertical-align:middle; }
.terms td { font-size:8pt; padding:3pt 5pt; }
h3 { margin-top:10pt; }
.ls td:first-child { width:auto; }
.ls .blank { color:var(--mute); }
.terms td:first-child { width:1.6in; }
.of td, .of th { font-size:8pt; padding:4pt 5pt; }
.of th { background:var(--field); color:var(--ink); font-weight:500; }
.of td.n { width:0.42in; text-align:center; border-bottom:1px solid var(--rule); }
.of td.w { width:0.6in; }
.head td { font-size:8.5pt; padding:5pt 5pt; }
.head td:first-child { width:1.7in; color:var(--mute); }
.head td .line { display:block; border-bottom:1px solid var(--ink); height:12pt; }
.sig { display:grid; grid-template-columns:1fr 1fr; gap:.3in; margin-top:12pt; font-size:8pt; }
.sig div { border-top:1px solid var(--ink); padding-top:4pt; }
"""


def order_form(cat):
    """One page: the stockist's details, a size grid per piece and colourway, totals, terms and two signatures."""
    head = ('<table class="head">'
            '<tr><td>Stockist</td><td><span class="line"></span></td></tr>'
            '<tr><td>Ship to</td><td><span class="line"></span></td></tr>'
            '<tr><td>Buyer, order date</td><td><span class="line"></span></td></tr>'
            '<tr><td>NY resale certificate (ST-120)</td><td>on file: yes / no (no tax is charged on a wholesale order once it is)</td></tr>'
            '<tr><td>Ship window</td><td>week of 8 February 2027, New York · cancel date: order void if not shipped by ____</td></tr>'
            '</table>')
    grid_rows = []
    for p in cat["products"]:
        if not p["sku"].startswith("FP-001") or p.get("legal_hold"):
            continue
        colours = sorted({v["value"].split(" / ")[0] for v in p.get("variants", [])})
        name = p["name"].replace(fa.Name + " ", "")
        for c in colours:
            grid_rows.append(f'<tr><td><b>{p["sku"]}</b> {name}</td><td>{c}</td><td class="w">${p["price"]:.0f}</td><td class="w blank">$ ____</td>'
                             + "".join('<td class="n"></td>' for _ in range(4)) + '<td class="n"></td><td class="w blank">$</td></tr>')
    grid = ('<table class="of"><tr><th>Piece</th><th>Colourway</th><th>Retail</th><th>Wholesale</th><th>S</th><th>M</th><th>L</th><th>XL</th><th>Units</th><th>Total</th></tr>'
            + "".join(grid_rows) + '<tr><td colspan="8" style="text-align:right">Order total</td><td class="n"></td><td class="w blank">$</td></tr></table>')
    terms = ('<h3>Terms</h3><table class="terms">'
             '<tr><td>Payment</td><td class="blank">____ (first order pro forma unless agreed; later orders ____)</td></tr>'
             '<tr><td>Minimum</td><td class="blank">$ ____ per order · ____ units per style</td></tr>'
             '<tr><td>Delivery</td><td>Tracked, from New York, in the ship window above; the order is void if we have not shipped by the cancel date.</td></tr>'
             '<tr><td>Returns</td><td>Damaged or wrong pieces replaced or credited within 14 days of receipt; no returns of unsold stock.</td></tr>'
             '<tr><td>Runs</td><td>Printed once; sold-out sizes are not reprinted. Stockist orders are allocated before the public link opens.</td></tr>'
             '</table>')
    sig = ('<div class="sig"><div>Stockist · name, date</div><div>Label · a person at the studio, name, date</div></div>')
    body = ('<h2>Wholesale order form · Drop 001 · Port of Entry</h2>'
            '<p class="hold">Draft. Wholesale prices, minimum and payment terms are set by Leo; blanks are blanks. '
            'Not for circulation until the name clears. The line sheet shows the pieces.</p>' + head + grid + terms + sig)
    return pk.page(body, "Order form", kind="Wholesale")


def build():
    with open(os.path.join(ROOT, "store", "catalog.yaml"), encoding="utf-8") as f:
        cat = yaml.safe_load(f)
    rows = []
    for p in cat["products"]:
        if not p["sku"].startswith("FP-001"):
            continue
        colours = sorted({v["value"].split(" / ")[0] for v in p.get("variants", [])})
        img = p.get("images") or []
        img_html = f'<img src="{os.path.relpath(os.path.join(ROOT, img[0]), OUT)}">' if img else '<span class="blank">render to come</span>'
        held = bool(p.get("legal_hold"))
        name = p["name"].replace(fa.Name + " ", "")
        rows.append("<tr>"
                    f"<td>{img_html}</td><td><b>{p['sku']}</b><br>{name}</td>"
                    f"<td>{BLANKS.get(p['sku'], '')}</td>"
                    f"<td>{', '.join(colours)}</td><td>S–XL</td>"
                    f"<td>{'held, legal path pending' if held else '$%.0f' % p['price']}</td>"
                    f"<td class=\"blank\">{'—' if held else '$ ____'}</td><td class=\"blank\">{'—' if held else '____'}</td>"
                    "</tr>")
    table = ('<table class="ls"><tr><th></th><th>Piece</th><th>Blank</th><th>Colourways</th><th>Sizes</th>'
             '<th>Retail</th><th>Wholesale</th><th>Min. units</th></tr>' + "".join(rows) + '</table>')
    terms = ('<h3>Terms</h3><table class="terms">'
             '<tr><td>Drop</td><td>Thursday 11 February 2027. Wholesale orders ship to arrive the week before; the public link opens at 11:00 New York.</td></tr>'
             '<tr><td>Order minimum</td><td class="blank">$ ____ per order · ____ units per style, one colourway</td></tr>'
             '<tr><td>Payment</td><td class="blank">____ (pro forma on first order)</td></tr>'
             '<tr><td>Runs</td><td>100 to 150 per piece, printed once in New York, never reprinted. Stockists get first allocation.</td></tr>'
             '<tr><td>Packaging</td><td>Each piece in a paper bag stamped BONDED, with its declaration on a woven label at the hem and "designed by a model, cleared by a person" printed inside the neck.</td></tr>'
             '<tr><td>In store</td><td>We bring the Customs Desk for drop day if you want it: one table, one stamp, forty declarations an hour.</td></tr>'
             '<tr><td>Contact</td><td>Leo Thompson, High Tide Studios · [email]</td></tr></table>')
    body = ('<h2>Line sheet · Drop 001 · Port of Entry</h2>'
            '<p class="hold">Draft. Wholesale, minimums and payment terms are set by Leo; blanks are blanks. '
            'Renders stand in for samples until January. Not for circulation until the name clears.</p>' + table + terms)
    page = pk.page(body, "Line sheet", kind="Wholesale")
    html = ('<!doctype html><html><head><meta charset="utf-8"><title>Freeport line sheet</title>'
            f'<style>{pk.CSS}{EXTRA_CSS}</style></head><body>{page}</body></html>')
    os.makedirs(OUT, exist_ok=True)
    for name, doc in (("wholesale-line-sheet", html),
                      ("wholesale-order-form", '<!doctype html><html><head><meta charset="utf-8"><title>Freeport order form</title>'
                                               f'<style>{pk.CSS}{EXTRA_CSS}</style></head><body>{order_form(cat)}</body></html>')):
        html_path = os.path.join(OUT, name + ".html")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(fa.rename(doc))
        pdf_path = os.path.join(OUT, name + ".pdf")
        subprocess.run(["node", os.path.join(HERE, "render_pdf.js"), html_path, pdf_path], check=True, stdout=subprocess.DEVNULL)
        print("wrote", os.path.relpath(pdf_path, ROOT))


if __name__ == "__main__":
    build()
