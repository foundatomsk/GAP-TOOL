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
    # Woven label, 2 x 2.75 in, ink on label ground (ground colour is the thread base)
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
    y += 36
    for desc, origin, coords in goods:
        g.append(text(m, y, desc, 21, 400, MONO, ink))
        y += 28
        g.append(text(m, y, f"{origin} · {coords}", 21, 400, MONO, ink))
        y += 40
    y += 10
    g.append(text(m, y, "Designed by a model.", 22, 500, MONO, ink))
    y += 30
    g.append(text(m, y, "Cleared by a person.", 22, 500, MONO, ink))
    y += 46
    g.append(text(m, y, "Printed in New York · 1 ink", 19, 400, MONO, ink))
    y += 26
    g.append(text(m, y, "7.5 oz cotton · wash cold", 19, 400, MONO, ink))
    return f"label-declaration-{piece_no}.svg", svg(2, 2.75, "\n".join(g), bg=PAPER)


LABELS = {
    "001-03": [("Stud grid, 2×4 module", "Billund", "55.7N 9.1E"), ("\"Thank you\" bag rhythm", "Bronx", "40.8N 73.9W"),
               ("Rice-ball wrapper fold", "Shinjuku", "35.7N 139.7E"), ("Danfo stripe, yellow on black", "Lagos", "6.5N 3.4E")],
    "001-04": [("Stud grid, 2×4 module", "Billund", "55.7N 9.1E"), ("Puff print, raised", "New York", "40.7N 74.0W")],
    "001-05": [("Cargo manifest, tabular", "Rotterdam", "51.9N 4.5E"), ("Customs stamp, double rule", "New York", "40.7N 74.0W")],
    "001-06": [("Bonded warehouse stamp", "New York", "40.7N 74.0W"), ("Hold until cleared", "Everywhere", "—")],
}


def piece_001_01_house():
    # Stack hit, house-mark variant (legal path 2): seven Freeport marks heaped, one black ink, 3 in hit
    W = inch(3.4)
    cx, cy = W / 2, W / 2
    ink = BLACK
    g = []
    # 1 big FREEPORT word, slightly rotated
    g.append(f'<g transform="rotate(-8 {cx} {cy})">' + text(cx, cy + 40, "FREEPORT", 190, 900, DISPLAY, ink, "middle", -8) + '</g>')
    # 2 BONDED stamp, overlapping lower left
    g.append(stamp(cx - 230, cy + 190, 520, 230, "NEW YORK", "BONDED", "NO. 001", ink, 9, 0.9))
    # 3 stud mark, upper right
    sm, _ = stud_mark(cx + 60, cy - 370, 380, ink, label=False)
    g.append(f'<g transform="rotate(12 {cx + 250} {cy - 300})">{sm}</g>')
    # 4 DECLARED word, upright serif-less caps, upper left
    g.append(f'<g transform="rotate(-20 {cx - 300} {cy - 260})">' + text(cx - 300, cy - 230, "DECLARED", 96, 700, DISPLAY, ink, "middle", 4) + '</g>')
    # 5 coordinates line, lower right
    g.append(f'<g transform="rotate(4 {cx + 230} {cy + 300})">' + text(cx + 230, cy + 310, "40.7N 74.0W", 84, 500, MONO, ink, "middle", 2) + '</g>')
    # 6 PORT OF ENTRY bar
    g.append(f'<g transform="rotate(-3 {cx} {cy - 120})"><rect x="{cx - 420}" y="{cy - 160}" width="840" height="80" fill="{ink}"/>'
             + text(cx, cy - 100, "PORT OF ENTRY", 56, 700, DISPLAY, PAPER, "middle", 8) + '</g>')
    # 7 No. 001 small stamp, dead centre top
    g.append(stamp(cx + 40, cy - 440 + 300, 300, 130, "DROP", "001", "CLEARED", ink, 16, 0.9))
    body = f'<g transform="translate({cx} {cy}) scale(0.8) translate({-cx} {-cy})">' + "\n".join(g) + '</g>'
    return "001-01b-house-stack.svg", svg(3.4, 3.4, body)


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


def mockup(name, shape, colour, prints, title):
    """prints: list of (svg filename, x, y, w) in a 1000-wide garment space where the garment is ~20 in wide => 50 px/in."""
    under, over = garment_layers(shape, colour, back=name.endswith("-back"))
    # Ink on a pale shirt takes the cloth's shading (multiply); on a dyed shirt plastisol sits on top, opaque.
    blend = "multiply" if colour in ("white", "off-white") else "normal"
    imgs = "".join(
        f'<img src="../../print/{p[0]}" style="position:absolute;left:{p[1]}px;top:{p[2]}px;width:{p[3]}px;'
        f'transform:rotate({p[4] if len(p) > 4 else 0}deg);transform-origin:0 0;mix-blend-mode:{blend};opacity:.94">' for p in prints)
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    body{{margin:0;background:#E9E7E1;width:1000px;height:1000px;font-family:{MONO};}}
    .stage{{position:relative;width:1000px;height:1000px;isolation:isolate}}
    .cap{{position:absolute;left:24px;top:20px;font-size:18px;color:#5E5E58;letter-spacing:.1em;text-transform:uppercase}}
    svg.l{{position:absolute;left:0;top:0}}
    </style></head><body><div class="stage">
    <svg class="l" width="1000" height="1000" viewBox="0 0 1000 1000">{under}</svg>{imgs}
    <svg class="l" width="1000" height="1000" viewBox="0 0 1000 1000" style="mix-blend-mode:{'multiply' if blend == 'multiply' else 'normal'}">{over}</svg>
    <div class="cap">{title} · {colour} · flat mockup, 50 px per inch</div></div></body></html>"""
    path = os.path.join(MOCKUPS, name + ".html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(rename(html))
    return path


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

    if "--render" not in sys.argv:
        return
    os.makedirs(PREVIEWS, exist_ok=True)
    os.makedirs(MOCKUPS, exist_ok=True)
    for name, (w_in, h_in) in sizes.items():
        render(os.path.join(OUT, name), os.path.join(PREVIEWS, name.replace(".svg", ".png")), int(w_in * 96), int(h_in * 96), PREVIEW_SCALE,
               transparent=not name.startswith("label-"))
        print("preview", name)
    # 50 px per inch; a 3 in hit = 150 px; left chest at about (300, 330); back form at centre
    specs = [
        ("001-03-front", TEE, "white", [("001-03-front-stamp.svg", 255, 300, 200)], "001-03 Declaration tee, front"),
        ("001-03-back", TEE, "white", [("001-03-back-declaration.svg", 250, 300, 500)], "001-03 Declaration tee, back"),
        ("001-04-front", TEE, "off-white", [("001-04-stud-mark-chest.svg", 255, 310, 160)], "001-04 Stud tee, front"),
        ("001-04-back", TEE, "olive", [("001-04-stud-mark-back.svg", 225, 320, 550)], "001-04 Stud tee, back"),
        ("001-05-front", LONG, "heather", [("001-05-chest-hit.svg", 270, 320, 125),
                                            ("001-05-sleeve-manifest.svg", 258, 330, 420, 100)], "001-05 Manifest long sleeve, front"),
        ("001-06-front", HOOD, "black", [("001-06-bonded-chest.svg", 362, 440, 275)], "001-06 Bonded hoodie, front"),
        ("001-01b-front", TEE, "off-white", [("001-01b-house-stack.svg", 250, 300, 170)], "001-01b Stack hit, house marks"),
    ]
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


if __name__ == "__main__":
    main()
