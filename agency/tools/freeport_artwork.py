#!/usr/bin/env python3
"""Generate Freeport Drop 001 artwork as real-unit SVG print files.

    python3 tools/freeport_artwork.py            # writes brands/freeport/print/*.svg
    python3 tools/freeport_artwork.py --render   # also renders PNG previews + flat mockups

All files are 300 dpi coordinate space (1 in = 300 units) with physical
width/height so a printer opens them at size. One ink per drop: Drop 001 is
stamp red (#C4161C); the stack tee variant is carbon black. Text is live
(Archivo / IBM Plex Mono via Google Fonts); outline it in Illustrator before
sending to the printer, or use the "Forms, not fonts" fallbacks.

House codes: brands/freeport/house-codes.md
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
OUT = os.path.join(ROOT, "brands", "freeport", "print")
PREVIEWS = os.path.join(ROOT, "brands", "freeport", "assets", "previews")
MOCKUPS = os.path.join(ROOT, "brands", "freeport", "assets", "mockups")
PRODUCTS = os.path.join(ROOT, "brands", "freeport", "assets", "products")

DPI = 300
# Previews render at 2 x 96 = 192 px per inch, so a 3 in chest hit previews 576 px wide and reads sharp in decks.
PREVIEW_SCALE = 2
# The label's working name. Every print file, post and queue file is written with
# these two strings, so a rename after the trademark search is a change here only.
NAME = "FREEPORT"
Name = "Freeport"
RED = "#C4161C"
BLACK = "#161616"
PAPER = "#F2F1EC"
DISPLAY = "Archivo, Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'IBM Plex Mono', 'JetBrains Mono', Menlo, Consolas, monospace"
FONTS = ("@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;900"
         "&family=IBM+Plex+Mono:wght@400;500&display=swap');")


def inch(v):
    return v * DPI


def svg(w_in, h_in, body, bg=None):
    w, h = inch(w_in), inch(h_in)
    bgrect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w_in}in" height="{h_in}in" '
           f'viewBox="0 0 {w} {h}">\n<style><![CDATA[{FONTS}]]></style>\n{bgrect}\n{body}\n</svg>\n')
    return rename(out)


def rename(s):
    """Apply the working name (NAME / Name) to generated text."""
    return s.replace("FREEPORT", NAME).replace("Freeport", Name)


def text(x, y, s, size, weight=700, family=DISPLAY, fill=RED, anchor="start", spacing=0, extra=""):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{spacing}" {extra}>{s}</text>')


def rrect(x, y, w, h, r, stroke, sw, fill="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" ry="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def line(x1, y1, x2, y2, stroke, sw):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"/>'


# ------------------------------------------------------------------ marks

def stamp(cx, cy, w, h, top, big, bottom, ink=RED, angle=-4, scale_text=1.0):
    """A customs stamp: double rounded border, small line, big word, small line. Centred at cx,cy."""
    x, y = cx - w / 2, cy - h / 2
    sw = h * 0.035
    inner_w = w - sw * 6
    ls = h * 0.02
    def fit(line, base):
        n = max(len(line), 1)
        return max(6, min(base, (inner_w / n - ls) / 0.62))
    top_sz = fit(top, h * 0.12 * scale_text)
    bot_sz = fit(bottom, h * 0.10 * scale_text)
    big_sz = min(h * 0.40 * scale_text, inner_w / (max(len(big), 1) * 0.68))
    g = [f'<g transform="rotate({angle} {cx} {cy})">',
         rrect(x, y, w, h, h * 0.08, ink, sw),
         rrect(x + sw * 2.2, y + sw * 2.2, w - sw * 4.4, h - sw * 4.4, h * 0.06, ink, sw * 0.5),
         text(cx, y + h * 0.26, top, top_sz, 500, MONO, ink, "middle", h * 0.02),
         text(cx, y + h * 0.66, big, big_sz, 900, DISPLAY, ink, "middle", -h * 0.01),
         text(cx, y + h * 0.86, bottom, bot_sz, 500, MONO, ink, "middle", h * 0.02),
         '</g>']
    return "\n".join(g)


def circle_d(cx, cy, r):
    return f"M {cx - r} {cy} a {r} {r} 0 1 0 {2 * r} 0 a {r} {r} 0 1 0 {-2 * r} 0 Z"


def stud_mark(x, y, w, ink=RED, label=True):
    """House mark: a 2x4 stud grid in Freeport's own proportions (pitch 1, stud 0.62, plate margin 0.19)."""
    pitch = w / (4 + 2 * 0.19)
    margin = 0.19 * pitch
    plate_w, plate_h = w, 2 * pitch + 2 * margin
    r = 0.31 * pitch
    g = [rrect(x, y, plate_w, plate_h, 0.08 * pitch, ink, 0.07 * pitch)]
    for row in range(2):
        for col in range(4):
            cx = x + margin + pitch * (col + 0.5)
            cy = y + margin + pitch * (row + 0.5)
            # A stud seen from above: the top, a thin unprinted ring, the lip. One ink; the ring is the shirt.
            g.append(f'<path fill-rule="evenodd" fill="{ink}" d="{circle_d(cx, cy, r)} {circle_d(cx, cy, r * 0.8)} {circle_d(cx, cy, r * 0.66)}"/>')
    if label:
        lbl = "STUD GRID · 2×4 · BILLUND · 55.7N 9.1E"
        g.append(text(x + plate_w / 2, y + plate_h + 0.36 * pitch, lbl,
                      min(0.19 * pitch, plate_w / (len(lbl) * 0.64)), 500, MONO, ink, "middle", 0.01 * pitch))
    return "\n".join(g), plate_h


def form_row(x, y, w, h, label, value, ink, label_w, size, sw):
    return "\n".join([
        rrect(x, y, w, h, 0, ink, sw),
        line(x + label_w, y, x + label_w, y + h, ink, sw),
        text(x + size * 0.8, y + h * 0.62, label, size * 0.72, 500, MONO, ink, "start", size * 0.08),
        text(x + label_w + size * 0.8, y + h * 0.64, value, size, 400, MONO, ink),
    ])


# ------------------------------------------------------------------ pieces

def piece_001_03_front():
    # 3 in stamp on a 4 x 4 in canvas, tilted 4 degrees
    body = stamp(inch(2), inch(2), inch(3), inch(1.45), "PORT OF ENTRY · DROP 001", "FREEPORT", "NEW YORK · 40.7N 74.0W")
    return "001-03-front-stamp.svg", svg(4, 4, body)


DECLARED = [
    ("01", "Stud grid, 2×4 module", "Billund", "55.7N 9.1E"),
    ("02", "\"Thank you\" bag rhythm", "Bronx", "40.8N 73.9W"),
    ("03", "Rice-ball wrapper fold", "Shinjuku", "35.7N 139.7E"),
    ("04", "Danfo stripe, yellow on black", "Lagos", "6.5N 3.4E"),
    ("05", "Customs stamp, double rule", "New York", "40.7N 74.0W"),
    ("06", "Cargo manifest, tabular", "Rotterdam", "51.9N 4.5E"),
]

PIECES = [
    ("001-01", "Stack hit tee", "0.24", "New York"),
    ("001-02", "Rich in Soul tee", "0.26", "New York"),
    ("001-03", "Declaration tee", "0.24", "New York"),
    ("001-04", "Stud tee", "0.25", "Billund"),
    ("001-05", "Manifest long sleeve", "0.32", "Rotterdam"),
    ("001-06", "Bonded hoodie", "0.68", "New York"),
]


def piece_001_03_back():
    # 10 x 12 in customs declaration form, one ink
    W, H = inch(10), inch(12)
    m = inch(0.5)
    ink = RED
    sw = 6
    g = []
    # header
    g.append(text(m, m + 70, "FREEPORT", 150, 900, DISPLAY, ink, "start", -4))
    g.append(text(W - m, m + 40, "CUSTOMS DECLARATION", 40, 500, MONO, ink, "end", 4))
    g.append(text(W - m, m + 95, "FORM FP-1 · DROP 001 · PORT OF ENTRY", 34, 400, MONO, ink, "end", 3))
    g.append(line(m, m + 130, W - m, m + 130, ink, 10))
    # meta rows
    y = m + 170
    rows = [("PORT", "New York, NY"), ("CARRIER", "Freeport · High Tide Studios"),
            ("DECLARANT", "A model"), ("CLEARED BY", "A person"), ("DATE", "February 2027 · NYFW week")]
    rh = 112
    for label, value in rows:
        g.append(form_row(m, y, W - 2 * m, rh, label, value, ink, inch(2.2), 42, sw))
        y += rh
    # goods table
    y += 80
    g.append(text(m, y + 10, "GOODS TO DECLARE", 44, 700, DISPLAY, ink, "start", 2))
    y += 44
    cols = [m, m + 200, m + inch(5.0), m + inch(7.2), W - m]
    hh = 80
    g.append(rrect(m, y, W - 2 * m, hh, 0, ink, sw, fill=ink))
    for cx, label in zip(cols[:-1], ["NO.", "DESCRIPTION", "ORIGIN", "COORDINATES"]):
        g.append(text(cx + 24, y + hh * 0.66, label, 28, 500, MONO, PAPER, "start", 3))
    y += hh
    rh = 124
    for no, desc, origin, coords in DECLARED:
        g.append(rrect(m, y, W - 2 * m, rh, 0, ink, sw))
        for cx in cols[1:-1]:
            g.append(line(cx, y, cx, y + rh, ink, sw))
        g.append(text(cols[0] + 24, y + rh * 0.62, no, 42, 500, MONO, ink))
        g.append(text(cols[1] + 24, y + rh * 0.62, desc, 42, 400, MONO, ink))
        g.append(text(cols[2] + 24, y + rh * 0.62, origin, 42, 400, MONO, ink))
        g.append(text(cols[3] + 24, y + rh * 0.62, coords, 42, 400, MONO, ink))
        y += rh
    # remarks box
    y += 60
    g.append(rrect(m, y, W - 2 * m, 300, 0, ink, sw))
    g.append(text(m + 24, y + 44, "REMARKS", 28, 500, MONO, ink, "start", 3))
    remarks = ["A free port is where goods from everywhere sit side by side",
               "before they belong to anyone. Every reference on this shirt",
               "arrived from somewhere else and is listed above. Nothing to hide."]
    for i, r in enumerate(remarks):
        g.append(text(m + 24, y + 120 + i * 60, r, 40, 400, MONO, ink))
    y += 300
    # value line
    y += 70
    g.append(text(m, y + 30, "VALUE DECLARED: EVERY REFERENCE, WITH WHERE IT CAME FROM.", 32, 500, MONO, ink, "start", 2))
    # signatures
    y += 160
    bw = (W - 2 * m - 60) / 2
    for i, label in enumerate(["DESIGNED BY A MODEL", "CLEARED BY A PERSON"]):
        bx = m + i * (bw + 60)
        g.append(rrect(bx, y, bw, 360, 0, ink, sw))
        g.append(text(bx + 24, y + 44, label, 28, 500, MONO, ink, "start", 3))
        g.append(line(bx + 24, y + 290, bx + bw - 24, y + 290, ink, 4))
    # cleared stamp over the second box
    g.append(stamp(m + bw + 60 + bw * 0.5, y + 180, bw * 0.82, 250, "FREEPORT · NEW YORK", "CLEARED", "001 · FEB 2027", ink, -7, 0.9))
    # footer
    g.append(line(m, H - m - 60, W - m, H - m - 60, ink, 10))
    g.append(text(m, H - m - 10, "PRINTED IN NEW YORK · 1 INK · 7.5 OZ COTTON", 28, 500, MONO, ink, "start", 3))
    g.append(text(W - m, H - m - 10, "freeport · goods from everywhere, declared in new york", 28, 400, MONO, ink, "end", 1))
    return "001-03-back-declaration.svg", svg(10, 12, "\n".join(g))


def piece_001_04():
    # 3.2 x 2 in chest hit: the stud mark
    body, ph = stud_mark(inch(0.1), inch(0.2), inch(3.0), RED)
    return "001-04-stud-mark-chest.svg", svg(3.2, 2.2, body)


def piece_001_04_back():
    # 10 in wide back version, no label (the label lives on the woven tag)
    body, ph = stud_mark(inch(0.5), inch(0.5), inch(10.0), RED, label=False)
    return "001-04-stud-mark-back.svg", svg(11, 7, body)


def piece_001_05():
    # Cargo manifest, 16 x 3 in landscape strip, laid along the left sleeve
    W = inch(16)
    ink = RED
    g = []
    m = 60
    g.append(text(m, 120, "CARGO MANIFEST", 110, 900, DISPLAY, ink, "start", -3))
    g.append(text(W - m, 80, "FREEPORT · DROP 001 · PORT OF ENTRY", 34, 500, MONO, ink, "end", 3))
    g.append(text(W - m, 130, "VESSEL: HIGH TIDE · VOY 001 · NEW YORK", 30, 400, MONO, ink, "end", 2))
    g.append(line(m, 160, W - m, 160, ink, 8))
    y = 215
    cols = [m, m + 330, m + 1500, m + 2050, m + 2600, W - m]
    heads = ["NO.", "DESCRIPTION", "GROSS KG", "PORT", "QTY"]
    for cx, h in zip(cols[:-1], heads):
        g.append(text(cx, y, h, 26, 500, MONO, ink, "start", 3))
    y += 24
    g.append(line(m, y, W - m, y, ink, 4))
    for no, name, kg, port in PIECES:
        y += 66
        for cx, v in zip(cols[:-1], [no, name.upper(), kg, port.upper(), "100–150"]):
            g.append(text(cx, y, v, 38, 400, MONO, ink))
    y += 30
    g.append(line(m, y, W - m, y, ink, 4))
    y += 60
    g.append(text(m, y, "TOTAL GROSS 1.99 KG PER SET · 6 LINES · 1 INK · NOTHING UNDECLARED", 34, 500, MONO, ink, "start", 2))
    g.append(text(W - m, y, "DESIGNED BY A MODEL · CLEARED BY A PERSON", 34, 500, MONO, ink, "end", 2))
    # tick boxes down the right margin, like a checked manifest
    for i in range(6):
        bx, by = W - m - 24, 305 + i * 66 - 30
        g.append(rrect(bx - 40, by, 36, 36, 4, ink, 5))
        g.append(line(bx - 32, by + 18, bx - 20, by + 30, ink, 5))
        g.append(line(bx - 20, by + 30, bx - 8, by + 6, ink, 5))
    return "001-05-sleeve-manifest.svg", svg(16, 3, "\n".join(g))


def piece_001_05_chest():
    body = stamp(inch(1.25), inch(0.7), inch(2.2), inch(1.0), "DROP 001", "FREEPORT", "MANIFEST · 001-05", RED, -4, 0.95)
    return "001-05-chest-hit.svg", svg(2.5, 1.4, body)


def piece_001_06():
    body = stamp(inch(2.75), inch(1.35), inch(5), inch(2.3), "FREEPORT · BONDED WAREHOUSE · NEW YORK", "BONDED",
                 "NO. 001-06 · HELD UNTIL CLEARED", RED, -4)
    return "001-06-bonded-chest.svg", svg(5.5, 2.7, body)


def label(piece_no, goods):
    # Woven label, 2 x 2.75 in, ink on label ground (ground colour is the thread base). Design pass: the goods are
    # numbered, the coordinates stand in a ledger column, the sign-off sits at the foot like the bottom of a form.
    W, H = inch(2), inch(2.75)
    ink = BLACK
    g = []
    m = 36
    g.append(rrect(m / 2, m / 2, W - m, H - m, 0, ink, 4))
    g.append(text(m, m + 36, "FREEPORT · DECLARATION", 22, 500, MONO, ink, "start", 2))
    g.append(text(W - m, m + 36, f"No. {piece_no}", 22, 500, MONO, RED, "end", 1))
    g.append(line(m, m + 54, W - m, m + 54, ink, 3))
    y = m + 100
    g.append(text(m, y, "GOODS TO DECLARE", 24, 700, DISPLAY, ink, "start", 2))
    g.append(text(W - m, y, f"{len(goods):02d}", 24, 700, DISPLAY, ink, "end", 1))
    y += 40
    for i, (desc, origin, coords) in enumerate(goods):
        g.append(text(m, y, f"{i + 1:02d}", 21, 500, MONO, ink))
        g.append(text(m + 44, y, desc, 21, 400, MONO, ink))
        y += 27
        g.append(text(m + 44, y, origin, 21, 400, MONO, ink))
        g.append(text(W - m, y, coords, 21, 400, MONO, ink, "end"))
        y += 13
        g.append(f'<line x1="{m + 44}" y1="{y}" x2="{W - m}" y2="{y}" stroke="{ink}" stroke-width="1.5" stroke-dasharray="3 5"/>')
        y += 27
    # the foot of the form
    g.append(line(m, H - m - 158, W - m, H - m - 158, ink, 3))
    g.append(text(m, H - m - 122, "Designed by a model.", 22, 500, MONO, ink))
    g.append(text(m, H - m - 92, "Cleared by a person.", 22, 500, MONO, ink))
    g.append(line(m, H - m - 70, W - m, H - m - 70, ink, 1.5))
    g.append(text(m, H - m - 40, "Printed in New York · 1 ink", 19, 400, MONO, ink))
    g.append(text(m, H - m - 14, "7.5 oz cotton · wash cold", 19, 400, MONO, ink))
    return f"label-declaration-{piece_no}.svg", svg(2, 2.75, "\n".join(g), bg=PAPER)


LABELS = {
    "001-03": [("Stud grid, 2×4 module", "Billund", "55.7N 9.1E"), ("\"Thank you\" bag rhythm", "Bronx", "40.8N 73.9W"),
               ("Rice-ball wrapper fold", "Shinjuku", "35.7N 139.7E"), ("Danfo stripe, yellow on black", "Lagos", "6.5N 3.4E")],
    "001-04": [("Stud grid, 2×4 module", "Billund", "55.7N 9.1E"), ("Puff print, raised", "New York", "40.7N 74.0W")],
    "001-05": [("Cargo manifest, tabular", "Rotterdam", "51.9N 4.5E"), ("Customs stamp, double rule", "New York", "40.7N 74.0W")],
    "001-06": [("Bonded warehouse stamp", "New York", "40.7N 74.0W"), ("Hold until cleared", "Everywhere", "—")],
}


def piece_001_01_house():
    # Stack hit, house-mark variant (legal path 2): seven of the label's own marks heaped, one black ink, 3 in hit.
    # Redrawn in the design pass: the marks overlap at their edges on purpose, like stamps in a passport, and each one
    # still reads; the old heap ran the coordinates into the stamp and the bar through the stud plate.
    W = inch(3.4)
    ink = BLACK
    g = []
    # 1 DECLARED, top left, a word stamped on its own
    g.append(f'<g transform="rotate(-5 300 150)">' + text(80, 190, "DECLARED", 118, 900, DISPLAY, ink, "start", 2) + "</g>")
    # 2 DROP 001 stamp, top right, tucked under the end of DECLARED
    g.append(stamp(850, 168, 290, 145, "DROP", "001", "CLEARED", ink, 10, 0.95))
    # 3 PORT OF ENTRY bar across the top third
    g.append(f'<g transform="rotate(-2 510 300)"><rect x="70" y="262" width="880" height="86" fill="{ink}"/>'
             + text(510, 323, "PORT OF ENTRY", 58, 700, DISPLAY, PAPER, "middle", 10) + "</g>")
    # 4 the name, the biggest mark, sitting on the bar
    g.append(f'<g transform="rotate(-4 510 470)">' + text(510, 515, "FREEPORT", 158, 900, DISPLAY, ink, "middle", -5) + "</g>")
    # 5 BONDED stamp, lower left
    g.append(stamp(300, 700, 460, 210, "NEW YORK", "BONDED", "NO. 001", ink, 7, 0.95))
    # 6 the stud plate, lower right, its corner over the stamp's edge
    sm, ph = stud_mark(510, 610, 400, ink, label=False)
    g.append(f'<g transform="rotate(-9 750 680)">{sm}</g>')
    # 7 coordinates, a ledger line along the foot
    g.append(f'<g transform="rotate(-2 510 930)">' + text(510, 950, "40.7N 74.0W", 76, 500, MONO, ink, "middle", 8) + "</g>")
    return "001-01b-house-stack.svg", svg(3.4, 3.4, "\n".join(g))


# ------------------------------------------------------------------ mockups

TEE = ("M 180 230 L 330 150 Q 500 110 670 150 L 820 230 L 880 400 L 760 450 L 740 400 L 740 880 "
       "Q 500 920 260 880 L 260 400 L 240 450 L 120 400 Z")
LONG = ("M 180 230 L 330 150 Q 500 110 670 150 L 820 230 L 900 720 L 780 760 L 740 420 L 740 880 "
        "Q 500 920 260 880 L 260 420 L 220 760 L 100 720 Z")
# The hoodie has long sleeves, a ribbed hem and cuffs; the body keeps the tee's chest so the hit sits where the spec says.
HOOD = ("M 170 270 L 330 190 Q 500 160 670 190 L 830 270 L 905 740 L 790 770 L 745 440 L 745 860 "
        "L 745 900 Q 500 925 255 900 L 255 860 L 255 440 L 210 770 L 95 740 Z")
HOOD_BACK = "M 330 225 Q 330 60 500 50 Q 670 60 670 225 Q 500 260 330 225 Z"
HOOD_OPEN = "M 385 215 Q 395 105 500 98 Q 605 105 615 215 Q 500 250 385 215 Z"

SHIRT_COLOURS = {"white": "#F4F3EF", "off-white": "#ECE7DA", "black": "#1B1B1B", "olive": "#6E7452", "sand": "#D6C7A8", "heather": "#9A9A96"}


def shade(hex_colour, f):
    """Darken (f < 1) or lighten (f > 1) a hex colour; used for rib, seams and the inside of the neck."""
    c = [int(hex_colour[i:i + 2], 16) for i in (1, 3, 5)]
    c = [min(255, int(v * f)) if f <= 1 else int(v + (255 - v) * (f - 1)) for v in c]
    return "#" + "".join(f"{v:02X}" for v in c)


def garment_layers(shape, colour, back=False):
    """The garment drawn in two layers around the print: under it the body, rib, seams and cloth grain; over it the
    folds and light, so the ink sits in the cloth and bends with it. Returns (under_svg, over_svg), 1000 x 1000."""
    base = SHIRT_COLOURS[colour]
    dark = colour in ("black",)
    rib, seam, inside = shade(base, 0.9), shade(base, 0.82), shade(base, 0.62 if not dark else 0.55)
    if dark:
        rib, seam = shade(base, 1.06), shade(base, 1.22)
    stitch = shade(base, 0.72) if not dark else shade(base, 1.35)
    defs = f"""<defs>
      <clipPath id="g"><path d="{shape}"/></clipPath>
      <filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="14"/></filter>
      <filter id="softer" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="26"/></filter>
      <filter id="shadow" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="18"/></filter>
      <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed="7"/>
        <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 {0.10 if not dark else 0.22} 0"/></filter>
      <linearGradient id="side" x1="0" x2="1" y1="0" y2="0">
        <stop offset="0" stop-color="#000" stop-opacity=".10"/><stop offset=".22" stop-color="#000" stop-opacity="0"/>
        <stop offset=".78" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".12"/></linearGradient>
    </defs>"""
    u = [defs]
    # shadow on the ground, then the hood behind the shoulders
    u.append(f'<path d="{shape}" fill="#000" opacity=".16" filter="url(#shadow)" transform="translate(6 14)"/>')
    if shape == HOOD:
        u.append(f'<path d="{HOOD_BACK}" fill="{shade(base, 0.94)}" stroke="{seam}" stroke-width="2"/>')
        u.append(f'<path d="M 500 52 L 500 {150 if back else 96}" stroke="{seam}" stroke-width="2"/>')
    u.append(f'<path d="{shape}" fill="{base}" stroke="{seam}" stroke-width="2"/>')
    u.append(f'<rect width="1000" height="1000" filter="url(#grain)" clip-path="url(#g)"/>')
    # neck: front shows the inside of the back neck and a rib band; the back shows a shallow rib
    if shape == HOOD:
        if not back:
            u.append(f'<path d="{HOOD_OPEN}" fill="{inside}"/>')
            u.append(f'<path d="M 385 215 Q 500 250 615 215" fill="none" stroke="{rib}" stroke-width="14"/>')
    elif back:
        u.append(f'<path d="M 402 140 Q 500 170 598 140" fill="none" stroke="{rib}" stroke-width="16" stroke-linecap="round"/>')
        u.append(f'<path d="M 404 150 Q 500 180 596 150" fill="none" stroke="{stitch}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    else:
        u.append(f'<path d="M 404 139 Q 500 214 596 139 Q 500 160 404 139 Z" fill="{inside}"/>')
        u.append(f'<path d="M 398 136 Q 500 226 602 136" fill="none" stroke="{rib}" stroke-width="18" stroke-linecap="round"/>')
        u.append(f'<path d="M 392 142 Q 500 240 608 142" fill="none" stroke="{stitch}" stroke-width="1.6" stroke-dasharray="5 4"/>')
    # armhole seams: set-in sleeves
    if shape == TEE:
        arm = [("M 262 398 Q 250 300 268 196", 1), ("M 738 398 Q 750 300 732 196", 1)]
        hems = ["M 136 388 L 248 432", "M 864 388 L 752 432"]
    elif shape == HOOD:
        arm = [("M 257 440 Q 244 340 262 252", 1), ("M 743 440 Q 756 340 738 252", 1)]
        hems = ["M 116 704 L 204 727", "M 884 704 L 796 727"]
    else:
        arm = [("M 262 420 Q 246 310 262 206", 1), ("M 738 420 Q 754 310 738 206", 1)]
        hems = ["M 112 700 L 228 738", "M 888 700 L 772 738"]
    for d, _ in arm:
        u.append(f'<path d="{d}" fill="none" stroke="{seam}" stroke-width="2.4"/>')
    for d in hems:
        u.append(f'<path d="{d}" fill="none" stroke="{stitch}" stroke-width="1.8" stroke-dasharray="6 5"/>')
    if shape == HOOD:
        # ribbed hem band and the kangaroo pocket (front only)
        u.append(f'<path d="M 255 860 Q 500 885 745 860" fill="none" stroke="{seam}" stroke-width="2.4"/>')
        for x in range(270, 740, 9):
            u.append(f'<line x1="{x}" y1="{866 + 0.00009 * (x - 500) ** 2 * -1 + 12}" x2="{x}" y2="{900 + -0.00006 * (x - 500) ** 2 + 6}" stroke="{rib}" stroke-width="2"/>')
        if not back:
            u.append(f'<path d="M 340 845 L 365 700 Q 500 682 635 700 L 660 845" fill="none" stroke="{seam}" stroke-width="2.4"/>')
            u.append(f'<path d="M 346 842 L 370 708 Q 500 690 630 708 L 654 842" fill="none" stroke="{stitch}" stroke-width="1.6" stroke-dasharray="5 4"/>')
            # drawcords with aglets
            for x0, x1 in ((455, 448), (545, 552)):
                u.append(f'<path d="M {x0} 232 Q {x0 - 4 if x0 < 500 else x0 + 4} 300 {x1} 365" fill="none" stroke="{shade(base, 0.8 if not dark else 1.5)}" stroke-width="7" stroke-linecap="round"/>')
                u.append(f'<line x1="{x1}" y1="360" x2="{x1}" y2="384" stroke="{shade(base, 0.55 if not dark else 1.7)}" stroke-width="8" stroke-linecap="round"/>')
        # cuffs
        for d in ("M 95 740 L 210 770 L 202 735 L 103 708 Z", "M 905 740 L 790 770 L 798 735 L 897 708 Z"):
            u.append(f'<path d="{d}" fill="{rib}" stroke="{seam}" stroke-width="1.6"/>')
    else:
        # bottom hem stitch
        u.append(f'<path d="M 262 858 Q 500 896 738 858" fill="none" stroke="{stitch}" stroke-width="1.8" stroke-dasharray="6 5"/>')
        if shape == LONG:
            for d in ("M 100 720 L 220 760 L 226 728 L 108 690 Z", "M 900 720 L 780 760 L 774 728 L 892 690 Z"):
                u.append(f'<path d="{d}" fill="{rib}" stroke="{seam}" stroke-width="1.6"/>')
    # over the print: folds and light, clipped to the garment
    o = [defs.replace('id="', 'id="o')
         .replace("url(#", "url(#o")]
    o.append('<g clip-path="url(#og)">')
    o.append('<rect width="1000" height="1000" fill="url(#oside)"/>')
    folds = [("M 300 430 Q 360 600 330 860", 34, .10), ("M 690 440 Q 640 620 680 860", 30, .09),
             ("M 470 560 Q 500 700 455 880", 26, .06), ("M 270 250 Q 330 300 360 400", 22, .07)]
    lights = [("M 395 300 Q 430 520 400 820", 46, .30), ("M 610 330 Q 590 560 625 820", 40, .22)]
    for d, w, a in folds:
        o.append(f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w}" opacity="{a * (0.6 if dark else 0.8)}" filter="url(#osoft)"/>')
    for d, w, a in lights:
        o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" opacity="{a * (0.2 if dark else 0.45)}" filter="url(#osofter)"/>')
    o.append("</g>")
    return "\n".join(u), "\n".join(o)


def mockup(name, shape, colour, prints, title, out=None, prefix="../../print/"):
    """prints: list of (svg filename, x, y, w[, rot]) in the 1000 px garment space, at PPI pixels per inch."""
    under, over = garment_layers(shape, colour, back=name.endswith("-back"))
    # Ink on a pale shirt takes the cloth's shading (multiply); on a dyed shirt plastisol sits on top, opaque.
    blend = "multiply" if colour in ("white", "off-white") else "normal"
    imgs = "".join(
        f'<img src="{prefix}{p[0]}" style="position:absolute;left:{p[1]}px;top:{p[2]}px;width:{p[3]}px;'
        f'transform:rotate({p[4] if len(p) > 4 else 0}deg);transform-origin:0 0;mix-blend-mode:{blend};opacity:.94">' for p in prints)
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    body{{margin:0;background:#E9E7E1;width:1000px;height:1000px;font-family:{MONO};}}
    .stage{{position:relative;width:1000px;height:1000px;isolation:isolate}}
    .cap{{position:absolute;left:24px;top:20px;font-size:18px;color:#5E5E58;letter-spacing:.1em;text-transform:uppercase}}
    svg.l{{position:absolute;left:0;top:0}}
    </style></head><body><div class="stage">
    <svg class="l" width="1000" height="1000" viewBox="0 0 1000 1000">{under}</svg>{imgs}
    <svg class="l" width="1000" height="1000" viewBox="0 0 1000 1000" style="mix-blend-mode:{'multiply' if blend == 'multiply' else 'normal'}">{over}</svg>
    <div class="cap">{title} · {colour} · flat mockup, prints at size ({PPI} px per inch)</div></div></body></html>"""
    path = os.path.join(out or MOCKUPS, name + ".html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(rename(html))
    return path



# ------------------------------------------------------------------ placement at true size

# The garment drawings are a 20 in body across 480 px, so 24 px per inch. Until the design pass of 10 Dec 2026 the
# mockups said 50 px per inch and showed every print at twice its size, and put "left chest" on the viewer's left.
# Left chest and left sleeve are the wearer's left: the viewer's right on a front view.
PPI = 24
HPS = {"tee": 140, "long": 140, "hood": 196}  # high point of the shoulder, y in px


def place(svg_name, canvas_w_in, cx_in, top_in, body="tee", rot=0):
    """A print file placed by the spec's measures: canvas centre cx_in from the centre line (+ = wearer's left),
    canvas top top_in below the high point of the shoulder."""
    w = canvas_w_in * PPI
    return (svg_name, round(500 + cx_in * PPI - w / 2), round(HPS[body] + top_in * PPI), round(w), rot)


# ------------------------------------------------------------------ route B garments (design pass, 10 Dec 2026)
# A second drawing of each Drop 001 piece, beside the first; Leo picks per piece. Same rules: one red ink, objects
# never emblems, every new reference declared on the route B label. Files go to print/route-b/.

def piece_001_03_front_b():
    # A claim stub, perforated: the count of goods is the graphic. 3.4 x 1.7 in on a 3.6 x 2 in canvas.
    W, H = inch(3.6), inch(2.0)
    ink, g = RED, []
    x, y, w, h = 30, 30, W - 60, H - 60
    tab = inch(0.72)
    g.append(rrect(x, y, w, h, 26, ink, 9))
    g.append(f'<line x1="{x + tab}" y1="{y + 16}" x2="{x + tab}" y2="{y + h - 16}" stroke="{ink}" stroke-width="6" stroke-dasharray="14 12"/>')
    g.append(f'<circle cx="{x + tab / 2}" cy="{y + 78}" r="28" fill="none" stroke="{ink}" stroke-width="7"/>')
    g.append(f'<g transform="rotate(-90 {x + tab / 2 + 14} {y + h / 2 + 70})">'
             + text(x + tab / 2 + 14, y + h / 2 + 70, "No. 001-03", 42, 500, MONO, ink, "middle", 4) + "</g>")
    rx = x + tab + 40
    g.append(text(rx, y + 74, "FREEPORT · CUSTOMS DECLARATION", 32, 500, MONO, ink, "start", 3))
    g.append(line(rx, y + 98, x + w - 34, y + 98, ink, 6))
    g.append(text(rx - 8, y + h - 74, "06", 270, 900, DISPLAY, ink, "start", -12))
    g.append(text(rx + 330, y + 214, "GOODS", 76, 900, DISPLAY, ink, "start", -1))
    g.append(text(rx + 330, y + 286, "TO DECLARE", 50, 900, DISPLAY, ink, "start", 0))
    g.append(text(rx + 330, y + 346, "LISTED AT THE HEM", 27, 500, MONO, ink, "start", 3))
    g.append(line(rx, y + h - 64, x + w - 34, y + h - 64, ink, 4))
    g.append(text(rx, y + h - 22, "NEW YORK · 40.7N 74.0W · DROP 001", 30, 500, MONO, ink, "start", 3))
    return "001-03-front-stub.svg", svg(3.6, 2.0, "\n".join(g))


def piece_001_03_back_b():
    # The form, pushed: six numbered lines at ten-metre size and a 6 in CLEARED stamp across the last of them.
    W, H = inch(11), inch(13.5)
    m, ink, g = 70, RED, []
    g.append(text(m, 210, "GOODS TO DECLARE", 236, 900, DISPLAY, ink, "start", -7))
    g.append(text(m, 310, "FORM FP-1 · DROP 001 · PORT OF ENTRY · NEW YORK", 58, 500, MONO, ink, "start", 7))
    g.append(line(m, 370, W - m, 370, ink, 18))
    y, rh = 390, 430
    for no, desc, origin, coords in DECLARED:
        g.append(text(m - 6, y + 350, no, 340, 900, DISPLAY, "none", "start", -14,
                      f'stroke="{ink}" stroke-width="12" stroke-linejoin="round"'))
        g.append(text(m + 560, y + 200, desc.upper(), 100, 900, DISPLAY, ink, "start", -1))
        g.append(text(m + 560, y + 310, f"{origin.upper()} · {coords}", 72, 500, MONO, ink, "start", 6))
        y += rh
        g.append(line(m, y, W - m, y, ink, 8))
    y += 120
    g.append(text(m, y, "DECLARED BY", 52, 500, MONO, ink, "start", 6))
    g.append(text(m, y + 130, "A MODEL", 120, 900, DISPLAY, ink, "start", -2))
    g.append(text(m, y + 300, "CLEARED BY", 52, 500, MONO, ink, "start", 6))
    g.append(text(m, y + 430, "A PERSON", 120, 900, DISPLAY, ink, "start", -2))
    g.append(stamp(W - m - 900, y + 130, 1720, 700, "FREEPORT · NEW YORK", "CLEARED", "001 · 11 FEB 2027", ink, -9))
    g.append(line(m, H - 150, W - m, H - 150, ink, 18))
    g.append(text(m, H - 70, "PRINTED IN NEW YORK · 1 INK · 7.5 OZ COTTON", 56, 500, MONO, ink, "start", 6))
    return "001-03-back-form-large.svg", svg(11, 13.5, "\n".join(g))


def plate_elevation(x, y_base, p, ink, sw, covered=()):
    """A 2x4 plate seen from the side, sitting on y_base: body 0.42 p tall, four studs 0.62 p wide and 0.2 p tall.
    Studs whose centre falls inside a covered x-range (a plate on top) are not drawn."""
    ph, sh, sd = 0.42 * p, 0.2 * p, 0.62 * p
    m = 0.19 * p
    w = 4 * p + 2 * m
    g = [f'<rect x="{x}" y="{y_base - ph}" width="{w}" height="{ph}" fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"/>']
    for i in range(4):
        cx = x + m + p * (i + 0.5)
        if any(a - 1 <= cx <= b + 1 for a, b in covered):
            continue
        g.append(f'<path d="M {cx - sd / 2} {y_base - ph} L {cx - sd / 2} {y_base - ph - sh} L {cx + sd / 2} {y_base - ph - sh} '
                 f'L {cx + sd / 2} {y_base - ph}" fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"/>')
    return "\n".join(g), w, ph


def dim(x1, x2, y, label, size, ink, sw, above=True):
    """A dimension line with slash ticks, the measure written over it."""
    t = size * 0.5
    g = [line(x1, y, x2, y, ink, sw * 0.6),
         line(x1, y - t, x1, y + t, ink, sw * 0.6), line(x2, y - t, x2, y + t, ink, sw * 0.6),
         line(x1 - t * 0.5, y + t * 0.5, x1 + t * 0.5, y - t * 0.5, ink, sw),
         line(x2 - t * 0.5, y + t * 0.5, x2 + t * 0.5, y - t * 0.5, ink, sw),
         text((x1 + x2) / 2, y - size * 0.5 if above else y + size * 1.2, label, size, 500, MONO, ink, "middle", size * 0.08)]
    return "\n".join(g)


def piece_001_04_chest_b():
    # Plan over elevation, a drawing of the object rather than a badge of it. 3.4 x 2.7 in.
    W, H = inch(3.4), inch(2.7)
    ink, g = RED, []
    sm, ph = stud_mark(60, 40, 900, ink, label=False)
    g.append(sm)
    p = 900 / 4.38
    el, w, _ = plate_elevation(60, 40 + ph + 170, p, ink, 0.07 * p)
    g.append(el)
    g.append(text(60, H - 34, "STUD GRID · 2×4 · BILLUND · 55.7N 9.1E", 31, 500, MONO, ink, "start", 2.4))
    return "001-04-stud-drawing-chest.svg", svg(3.4, 2.7, "\n".join(g))


def piece_001_04_back_b():
    # The house stack (code 04) as a drawing sheet: plan, a stack of three in elevation, dimensions, a title block.
    W, H = inch(11), inch(13.5)
    ink, g, m = RED, [], 90
    g.append(text(m, 120, "PLAN", 56, 500, MONO, ink, "start", 8))
    pw = 2600
    sm, ph = stud_mark(m, 170, pw, ink, label=False)
    g.append(sm)
    p = pw / 4.38
    g.append(dim(m, m + pw, 170 + ph + 110, "4.38 · TWO ROWS OF FOUR · OWN PROPORTIONS", 54, ink, 10, above=False))
    # elevation: a stack of three, each stepped one pitch, drawn at the plan's line weight
    ey = 170 + ph + 330
    g.append(text(m, ey, "ELEVATION · A STACK OF THREE", 56, 500, MONO, ink, "start", 8))
    pe = 1900 / 4.38
    pwid = 4 * pe + 2 * 0.19 * pe
    phe = 0.42 * pe
    base = ey + 120 + 3 * phe + 0.2 * pe
    offs = [0, pe, 2 * pe]
    sw_e = 0.07 * pe
    for i, off in enumerate(offs):
        x = m + off
        covered = [(m + offs[i + 1], m + offs[i + 1] + pwid)] if i + 1 < len(offs) else []
        el, _, _ = plate_elevation(x, base - i * phe, pe, ink, sw_e, covered)
        g.append(el)
    g.append(dim(m, m + pwid, base + 120, "4.38", 54, ink, 10, above=False))
    g.append(dim(m + pwid, m + pwid + 2 * pe, base + 120, "2 × 1.00", 54, ink, 10, above=False))
    # title block, bottom right
    tx, tw, rh = W - m - 1500, 1500, 116
    ty = H - m - rh * 6
    rows = [("DRAWING", "FP-001-04 · SHEET 1/1"), ("OBJECT", "Stud grid, 2×4 module"), ("ORIGIN", "Billund · 55.7N 9.1E"),
            ("RATIOS", "1 · 0.62 · 0.19"), ("DRAWN BY", "A model"), ("CHECKED BY", "A person")]
    for i, (k, v) in enumerate(rows):
        g.append(form_row(tx, ty + i * rh, tw, rh, k, v, ink, 460, 54, 8))
    return "001-04-stud-drawing-back.svg", svg(11, 13.5, "\n".join(g))


def piece_001_05_chest_b():
    # A container door data plate, riveted: the piece's own numbers in the plate's order. 3 x 2 in.
    W, H = inch(3), inch(2)
    ink, g = RED, []
    g.append(rrect(24, 24, W - 48, H - 48, 34, ink, 10))
    for cx, cy in ((70, 70), (W - 70, 70), (70, H - 70), (W - 70, H - 70)):
        g.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="none" stroke="{ink}" stroke-width="7"/>')
    g.append(text(W / 2, 120, "MANIFEST · 001-05", 62, 900, DISPLAY, ink, "middle", 1))
    g.append(line(110, 146, W - 110, 146, ink, 6))
    rows = [("MAX. GROSS", "0.32 KG"), ("TARE", "0.00 KG"), ("NET", "0.32 KG"), ("CU. CAP.", "ONE SLEEVE"), ("PORT", "ROTTERDAM")]
    for i, (k, v) in enumerate(rows):
        yy = 214 + i * 68
        g.append(text(110, yy, k, 34, 500, MONO, ink, "start", 3))
        g.append(text(W - 110, yy, v, 40, 500, MONO, ink, "end", 2))
    return "001-05-data-plate-chest.svg", svg(3, 2, "\n".join(g))


def piece_001_06_front_b():
    # The quiet front: a numbered pull-tight security seal, drawn, 3.4 in long on the left chest.
    W, H = inch(3.6), inch(1.4)
    ink, g = RED, []
    sw = 9
    fx, fy, fw, fh = 30, 40, 400, 300
    g.append(rrect(fx, fy, fw, fh, 30, ink, sw))
    g.append(f'<circle cx="{fx + 60}" cy="{fy + fh / 2}" r="22" fill="none" stroke="{ink}" stroke-width="7"/>')
    g.append(text(fx + 230, fy + 92, "BONDED", 66, 900, DISPLAY, ink, "middle", 1))
    g.append(line(fx + 110, fy + 118, fx + fw - 30, fy + 118, ink, 5))
    g.append(text(fx + 230, fy + 180, "No. 001-06", 40, 500, MONO, ink, "middle", 3))
    g.append(text(fx + 230, fy + 240, "0000150", 40, 500, MONO, ink, "middle", 6))
    # lock body, then the strap, ribbed, tapering to a tail
    bx = fx + fw
    g.append(rrect(bx, fy + 90, 70, 120, 14, ink, sw))
    sx, ex = bx + 70, W - 40
    g.append(f'<path d="M {sx} {fy + 118} L {ex - 60} {fy + 128} L {ex} {fy + 150} L {ex - 60} {fy + 172} L {sx} {fy + 182} Z" '
             f'fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linejoin="round"/>')
    for xx in range(int(sx + 30), int(ex - 80), 26):
        g.append(line(xx, fy + 128, xx, fy + 172, ink, 5))
    return "001-06-seal-chest.svg", svg(3.6, 1.4, "\n".join(g))


def piece_001_06_back_b():
    # The loud part moves to the back: the BONDED stamp at 11 in across the shoulders.
    body = stamp(inch(5.75), inch(2.6), inch(11), inch(4.6), "FREEPORT · BONDED WAREHOUSE · NEW YORK", "BONDED",
                 "NO. 001-06 · HELD UNTIL CLEARED", RED, -4)
    return "001-06-bonded-back.svg", svg(11.5, 5.2, body)


LABELS_B = {
    "001-03": LABELS["001-03"] + [("Claim stub, perforated", "New York", "40.7N 74.0W")],
    "001-04": LABELS["001-04"] + [("Drawing sheet, title block", "Geneva", "46.2N 6.1E")],
    "001-05": LABELS["001-05"] + [("Container data plate", "Rotterdam", "51.9N 4.5E")],
    "001-06": [("Bonded warehouse stamp", "New York", "40.7N 74.0W"), ("Security seal, numbered", "Newark", "40.7N 74.2W"),
               ("Hold until cleared", "Everywhere", "—")],
}

ROUTE_B_PRINT = os.path.join(OUT, "route-b")
ROUTE_B_ASSETS = os.path.join(ROOT, "brands", "freeport", "assets", "routes", "garments-b")


def route_b_files():
    files = [piece_001_03_front_b(), piece_001_03_back_b(), piece_001_04_chest_b(), piece_001_04_back_b(),
             piece_001_05_chest_b(), piece_001_06_front_b(), piece_001_06_back_b()]
    for no, goods in LABELS_B.items():
        n, content = label(no, goods)
        files.append((n.replace(".svg", "-route-b.svg"), content))
    return files


def specs_a():
    return [
        ("001-03-front", TEE, "white", [place("001-03-front-stamp.svg", 4, 4.2, 2.6)], "001-03 Declaration tee, front"),
        ("001-03-back", TEE, "white", [place("001-03-back-declaration.svg", 10, 0, 3)], "001-03 Declaration tee, back"),
        ("001-04-front", TEE, "off-white", [place("001-04-stud-mark-chest.svg", 3.2, 4.2, 3.2)], "001-04 Stud tee, front"),
        ("001-04-back", TEE, "olive", [place("001-04-stud-mark-back.svg", 11, 0, 3)], "001-04 Stud tee, back"),
        ("001-05-front", LONG, "heather", [place("001-05-chest-hit.svg", 2.5, 4.2, 3.4, "long"),
                                           ("001-05-sleeve-manifest.svg", 821, 295, 16 * PPI, 82.6)], "001-05 Manifest long sleeve, front"),
        ("001-06-front", HOOD, "black", [place("001-06-bonded-chest.svg", 5.5, 0, 8.0, "hood")], "001-06 Bonded hoodie, front"),
        ("001-01b-front", TEE, "off-white", [place("001-01b-house-stack.svg", 3.4, 4.2, 2.6)], "001-01b Stack hit, house marks"),
    ]


def specs_b():
    return [
        ("001-03-front", TEE, "white", [place("001-03-front-stub.svg", 3.6, 4.2, 3.0)], "001-03 Declaration tee, front, route B"),
        ("001-03-back", TEE, "white", [place("001-03-back-form-large.svg", 11, 0, 2.6)], "001-03 Declaration tee, back, route B"),
        ("001-04-front", TEE, "off-white", [place("001-04-stud-drawing-chest.svg", 3.4, 4.2, 3.0)], "001-04 Stud tee, front, route B"),
        ("001-04-back", TEE, "olive", [place("001-04-stud-drawing-back.svg", 11, 0, 2.6)], "001-04 Stud tee, back, route B"),
        ("001-05-front", LONG, "heather", [place("001-05-data-plate-chest.svg", 3, 4.2, 3.2, "long"),
                                           ("../001-05-sleeve-manifest.svg", 821, 295, 16 * PPI, 82.6)], "001-05 Manifest long sleeve, front, route B"),
        ("001-06-front", HOOD, "black", [place("001-06-seal-chest.svg", 3.6, 5.4, 5.8, "hood")], "001-06 Bonded hoodie, front, route B"),
        ("001-06-back", HOOD, "black", [place("001-06-bonded-back.svg", 11.5, 0, 3.0, "hood")], "001-06 Bonded hoodie, back, route B"),
    ]


SECOND_COLOUR = {"001-03-front": "black", "001-03-back": "black", "001-04-front": "olive", "001-04-back": "off-white",
                 "001-05-front": "black", "001-06-front": "sand", "001-06-back": "sand"}
COLOURWAYS = os.path.join(ROOT, "brands", "freeport", "assets", "routes", "colourways")


def colourways():
    """Every piece in its second colour, both routes, and one board: the print area cropped so the ink can be judged.
    Red on black is 3.0:1 (brand/contrast.md): a mark, not text; small type on a black shirt will not read."""
    from PIL import Image, ImageDraw
    os.makedirs(COLOURWAYS, exist_ok=True)
    rows = []
    for route, specs, prefix, first in (("A", specs_a(), "../../../print/", MOCKUPS), ("B", specs_b(), "../../../print/route-b/", ROUTE_B_ASSETS)):
        r1, r2 = [], []
        for name, shape, colour, prints, title in specs:
            if name not in SECOND_COLOUR:
                continue
            alt = SECOND_COLOUR[name]
            out = f"{name}-{alt}" + ("-route-b" if route == "B" else "")
            page = mockup(out, shape, alt, prints, title + f" ({alt})", out=COLOURWAYS, prefix=prefix)
            render(page, os.path.join(COLOURWAYS, out + ".png"), 1000, 1000)
            r1.append((name, os.path.join(first, name + ".png")))
            r2.append((name, os.path.join(COLOURWAYS, out + ".png")))
        rows += [(f"{route}: first colour", r1), (f"{route}: second colour", r2)]
    names = ["001-03-front", "001-03-back", "001-04-front", "001-04-back", "001-05-front", "001-06-front", "001-06-back"]
    cw, ch, gap = 360, 300, 12
    sheet = Image.new("RGB", (len(names) * (cw + gap) + gap, len(rows) * (ch + gap + 30) + gap), "#d9d6cd")
    d = ImageDraw.Draw(sheet)
    for ri, (lab, items) in enumerate(rows):
        y = gap + ri * (ch + gap + 30)
        d.text((gap, y + 4), lab, fill="#161616")
        for n, path in items:
            i = names.index(n)
            im = Image.open(path).convert("RGB").crop((200, 130, 800, 630)).resize((cw, ch))
            sheet.paste(im, (gap + i * (cw + gap), y + 24))
    sheet.save(os.path.join(os.path.dirname(COLOURWAYS), "colourways.png"))


def board(out_png):
    """Route A over route B, piece by piece, at the size a person reads a phone (one sheet for Leo)."""
    from PIL import Image, ImageDraw
    cols = [("001-03-front", "001-03-front"), ("001-03-back", "001-03-back"), ("001-04-front", "001-04-front"),
            ("001-04-back", "001-04-back"), ("001-05-front", "001-05-front"), ("001-06-front", "001-06-front"),
            (None, "001-06-back")]
    tw, gap = 380, 14
    sheet = Image.new("RGB", (len(cols) * (tw + gap) + gap, 3 * (tw + gap + 34) + gap + 10), "#d9d6cd")
    d = ImageDraw.Draw(sheet)
    for row, (folder, label_) in enumerate(((MOCKUPS, "A: drawn 10 Dec (current)"), (ROUTE_B_ASSETS, "B: design pass"))):
        y = gap + row * (tw + gap + 34)
        d.text((gap, y + 4), label_, fill="#161616")
        for i, pair in enumerate(cols):
            name = pair[row]
            if not name:
                continue
            im = Image.open(os.path.join(folder, name + ".png")).convert("RGB").resize((tw, tw))
            sheet.paste(im, (gap + i * (tw + gap), y + 26))
    # third row: the route B print files themselves, on paper, so the drawing can be read
    y = gap + 2 * (tw + gap + 34)
    d.text((gap, y + 4), "B: the print files", fill="#161616")
    files = ["001-03-front-stub", "001-03-back-form-large", "001-04-stud-drawing-chest", "001-04-stud-drawing-back",
             "001-05-data-plate-chest", "001-06-seal-chest", "001-06-bonded-back"]
    for i, n in enumerate(files):
        im = Image.open(os.path.join(ROUTE_B_ASSETS, "previews", n + ".png")).convert("RGBA")
        im.thumbnail((tw - 20, tw - 20))
        cell = Image.new("RGB", (tw, tw), PAPER)
        cell.paste(im, ((tw - im.width) // 2, (tw - im.height) // 2), im)
        sheet.paste(cell, (gap + i * (tw + gap), y + 26))
    sheet.save(out_png)


def render(src, dst, w, h, scale=1, transparent=False):
    subprocess.run(["node", os.path.join(HERE, "render_asset.js"), src, dst, str(w), str(h), str(scale),
                    "1" if transparent else "0"], check=True,
                   stdout=subprocess.DEVNULL)


def main():
    os.makedirs(OUT, exist_ok=True)
    files = [piece_001_03_front(), piece_001_03_back(), piece_001_04(), piece_001_04_back(), piece_001_05(),
             piece_001_05_chest(), piece_001_06(), piece_001_01_house()]
    for no, goods in LABELS.items():
        files.append(label(no, goods))
    sizes = {}
    for name, content in files:
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
        w_in = float(content.split('width="')[1].split('in"')[0])
        h_in = float(content.split('height="')[1].split('in"')[0])
        sizes[name] = (w_in, h_in)
        print("wrote", name, f"{w_in} x {h_in} in")

    os.makedirs(ROUTE_B_PRINT, exist_ok=True)
    sizes_b = {}
    for name, content in route_b_files():
        with open(os.path.join(ROUTE_B_PRINT, name), "w", encoding="utf-8") as f:
            f.write(content)
        sizes_b[name] = (float(content.split('width="')[1].split('in"')[0]), float(content.split('height="')[1].split('in"')[0]))
        print("wrote route-b/" + name)

    if "--render" not in sys.argv:
        return
    os.makedirs(PREVIEWS, exist_ok=True)
    os.makedirs(MOCKUPS, exist_ok=True)
    for name, (w_in, h_in) in sizes.items():
        render(os.path.join(OUT, name), os.path.join(PREVIEWS, name.replace(".svg", ".png")), int(w_in * 96), int(h_in * 96), PREVIEW_SCALE,
               transparent=not name.startswith("label-"))
        print("preview", name)
    specs = specs_a()
    for name, shape, colour, prints, title in specs:
        page = mockup(name, shape, colour, prints, title)
        render(page, os.path.join(MOCKUPS, name + ".png"), 1000, 1000)
        print("mockup", name)
        # Store product image: the same mockup on paper at 2000 x 2000 (brand/sizes.md), no caption
        os.makedirs(PRODUCTS, exist_ok=True)
        with open(page, encoding="utf-8") as f:
            html = f.read()
        html = (html.replace("background:#E9E7E1", f"background:{PAPER}")
                    .replace("<style>", "<style>html{zoom:2}.cap{display:none}", 1))
        ppage = os.path.join(PRODUCTS, name + ".html")
        with open(ppage, "w", encoding="utf-8") as f:
            f.write(html)
        render(ppage, os.path.join(PRODUCTS, name + ".png"), 2000, 2000)
        print("product", name)
    # route B: previews, mockups and the A-over-B board (assets/routes/garments-b/)
    os.makedirs(os.path.join(ROUTE_B_ASSETS, "previews"), exist_ok=True)
    for name, (w_in, h_in) in sizes_b.items():
        render(os.path.join(ROUTE_B_PRINT, name), os.path.join(ROUTE_B_ASSETS, "previews", name.replace(".svg", ".png")),
               int(w_in * 96), int(h_in * 96), PREVIEW_SCALE, transparent=not name.startswith("label-"))
    for name, shape, colour, prints, title in specs_b():
        page = mockup(name, shape, colour, prints, title, out=ROUTE_B_ASSETS, prefix="../../../print/route-b/")
        render(page, os.path.join(ROUTE_B_ASSETS, name + ".png"), 1000, 1000)
        print("route B mockup", name)
    board(os.path.join(os.path.dirname(ROUTE_B_ASSETS), "garments-a-vs-b.png"))
    print("board routes/garments-a-vs-b.png")
    colourways()
    print("board routes/colourways.png")


if __name__ == "__main__":
    main()
