#!/usr/bin/env python3
"""Drop 002 stripe orders: one spec page, no garments.

    python3 tools/freeport_drop002.py            # brands/freeport/print/drop-002/stripe-orders.svg
    python3 tools/freeport_drop002.py --render   # plus a PNG preview in brands/freeport/assets/previews/

Six declared stripe sequences as bars in ledger blue on paper, with widths in
millimetres and the object, port and coordinates each one is taken from. This is
what the knitter is asked about in January (minimums per colourway) and what Leo
reads before saying which pieces to draw. Widths are the draft's; measured from
the objects by eye and to be checked against a real awning, sock, strap and tape.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeport_artwork as fa  # noqa: E402

BLUE = "#1F3A93"
OUT = os.path.join(fa.OUT, "drop-002")
inch, text, line, rrect = fa.inch, fa.text, fa.line, fa.rrect
MM = fa.DPI / 25.4

# (no, piece, object, port, coords, where, order) ; order = list of (width_mm, ink?) repeated across the strip
ORDERS = [
    ("002-01", "Awning tee", "Bodega awning stripe order", "Jackson Heights", "40.7N 73.9W", "rib collar and cuffs, knitted",
     [(18, True), (6, False), (6, True), (6, False)]),
    ("002-02", "Tube sock long sleeve", "Tube-sock top, three bands", "Bronx", "40.8N 73.9W", "cuffs, knitted",
     [(10, False), (5, True), (4, False), (5, True), (4, False), (5, True), (10, False)]),
    ("002-03", "Strap polo", "Cargo lashing strap webbing", "Rotterdam", "51.9N 4.5E", "placket and collar tipping",
     [(3, False), (1.5, True), (3, False), (1.5, True), (3, False), (12, True), (3, False), (1.5, True), (3, False), (1.5, True), (3, False)]),
    ("002-04", "Tape hoodie", "Bonded-warehouse barrier tape", "Newark", "40.7N 74.2W", "hem and cuff rib, two bands",
     [(12, True), (12, False)]),
    ("002-05", "Ledger tee", "Ruled ledger page", "Billund", "55.7N 9.1E", "printed rules across the back",
     [(0.4, True), (7.6, False)]),
    ("002-06", "Bond tee", "Customs bond form, single entry", "New York", "40.7N 74.0W", "printed boxes, one filled line",
     [(0.6, True), (23.4, False)]),
]


def strip(x, y, w, h, order, ink):
    """Repeat the stripe order across a strip of width w; bars run vertically (as on a cuff seen flat)."""
    g = [rrect(x, y, w, h, 0, ink, 3)]
    cx = x
    while cx < x + w:
        for mm, on in order:
            sw = mm * MM
            if on:
                g.append(f'<rect x="{cx}" y="{y}" width="{min(sw, x + w - cx)}" height="{h}" fill="{ink}"/>')
            cx += sw
            if cx >= x + w:
                break
    return "\n".join(g)


def page():
    W, H = inch(8.5), inch(11)
    m = inch(0.6)
    ink = BLUE
    g = []
    g.append(text(m, m + 70, "FREEPORT", 110, 900, fa.DISPLAY, ink, "start", -3))
    g.append(text(W - m, m + 30, "DROP 002 · BONDED · STRIPE ORDERS", 26, 500, fa.MONO, ink, "end", 3))
    g.append(text(W - m, m + 66, "SPEC · DRAFT 01 · ONE INK, LEDGER BLUE · NOTHING DRAWN", 22, 400, fa.MONO, ink, "end", 2))
    g.append(line(m, m + 100, W - m, m + 100, ink, 8))
    y = m + 150
    row_h = (H - y - m - 120) / len(ORDERS)
    for no, piece, obj, port, coords, where, order in ORDERS:
        g.append(text(m, y + 30, f"{no} · {piece}", 30, 700, fa.DISPLAY, ink, "start", 0))
        g.append(text(W - m, y + 30, f"{port} · {coords}", 24, 500, fa.MONO, ink, "end", 2))
        g.append(text(m, y + 66, f"{obj} · {where}", 22, 400, fa.MONO, ink))
        g.append(strip(m, y + 90, W - 2 * m, row_h - 190, order, ink))
        widths = " · ".join(f"{mm:g} {'ink' if on else 'blank'}" for mm, on in order)
        g.append(text(m, y + row_h - 60, f"ORDER, MM, REPEATING: {widths}", 20, 400, fa.MONO, ink, "start", 1))
        g.append(line(m, y + row_h - 30, W - m, y + row_h - 30, ink, 2))
        y += row_h
    g.append(line(m, H - m - 60, W - m, H - m - 60, ink, 8))
    g.append(text(m, H - m - 18, "BLANK = THE GARMENT'S OWN COLOUR · WIDTHS BY EYE, TO CHECK ON THE OBJECTS · KNIT MINIMUMS PER COLOURWAY TO CONFIRM", 19, 500, fa.MONO, ink, "start", 2))
    g.append(text(W - m, H - m - 18, "designed by a model · cleared by a person", 19, 400, fa.MONO, ink, "end", 1))
    return fa.svg(8.5, 11, "\n".join(g), bg=fa.PAPER)


def main():
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "stripe-orders.svg")
    with open(path, "w", encoding="utf-8") as f:
        f.write(page())
    print("wrote", os.path.relpath(path, fa.ROOT))
    if "--render" in sys.argv:
        dst = os.path.join(fa.PREVIEWS, "drop-002-stripe-orders.png")
        fa.render(path, dst, int(8.5 * 96), int(11 * 96), fa.PREVIEW_SCALE)
        print("preview", os.path.relpath(dst, fa.ROOT))


if __name__ == "__main__":
    main()
