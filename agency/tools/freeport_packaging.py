#!/usr/bin/env python3
"""Packaging kit: the pieces an order travels in, for Freeport Drop 001.

Draws, in the label's one ink, everything that goes in or on the parcel
(spec in brands/freeport/spec/packaging.md):

  packaging/hangtag-001-0N.svg     2 x 3.5 in swing tag, FORM FP-3, one per piece (and a blank)
  packaging/card-packing.svg       4 x 6 in insert, FORM FP-4: the packing declaration, care, returns
  packaging/sticker-seal.svg       4 x 3 in seal sticker across the mailer flap (and the pop-up bag)
  packaging/sticker-seal-reentered.svg  the second seal, for a parcel opened and sealed again
  packaging/sticker-size-X.svg     1.25 x 1.25 in size sticker, S M L XL (the woven label carries no size)

Everything is written through freeport_artwork's helpers, so the working name
comes from NAME / Name there and a rename covers this kit too.

    python3 tools/freeport_packaging.py            # write SVGs to brands/freeport/print/packaging/
    python3 tools/freeport_packaging.py --render   # also PNG previews in brands/freeport/assets/packaging/

Nothing here is a cost estimate. The name must clear before any of it is printed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeport_artwork as fa  # noqa: E402

OUT = os.path.join(fa.OUT, "packaging")
PREVIEWS = os.path.join(fa.ROOT, "brands", "freeport", "assets", "packaging")
RED, PAPER, MONO, DISPLAY, inch = fa.RED, fa.PAPER, fa.MONO, fa.DISPLAY, fa.inch
text, line, rrect, stamp, form_row = fa.text, fa.line, fa.rrect, fa.stamp, fa.form_row

DROP_DATE = "11 FEB 2027"
PORT = "New York, NY · 40.7N 74.0W"
# The four pieces on legal path 1 (no other company's mark). 001-01 and 001-02 wait on the legal path.
PIECES = {
    "001-03": "Declaration tee",
    "001-04": "Stud tee",
    "001-05": "Manifest long sleeve",
    "001-06": "Bonded hoodie",
}
SIZES = ["S", "M", "L", "XL"]


def blank_row(x, y, w, h, label, ink, label_w, size, sw):
    return form_row(x, y, w, h, label, "", ink, label_w, size, sw)


def hangtag(no=None):
    # 2 x 3.5 in swing tag, 300 gsm uncoated card, one ink, 3/16 in hole at top centre. Hung from the hem label.
    W, H = inch(2), inch(3.5)
    m = inch(0.18)
    ink, sw = RED, 3
    g = []
    g.append(f'<circle cx="{W / 2}" cy="{inch(0.3)}" r="{inch(0.09)}" fill="none" stroke="{ink}" stroke-width="2" stroke-dasharray="6 6"/>')
    g.append(text(W / 2, inch(0.68), "FREEPORT", 72, 900, DISPLAY, ink, "middle", -2))
    g.append(text(W / 2, inch(0.68) + 30, "ENTRY PERMIT · FORM FP-3", 17, 500, MONO, ink, "middle", 2.5))
    g.append(line(m, inch(1.1), W - m, inch(1.1), ink, 5))
    y = inch(1.2)
    rh = 74
    rows = [("PIECE", PIECES[no] if no else ""), ("STYLE", f"FP-{no}" if no else ""),
            ("PORT", "New York, NY"), ("COORD.", "40.7N 74.0W"), ("DATE", DROP_DATE)]
    for label, value in rows:
        g.append(form_row(m, y, W - 2 * m, rh, label, value, ink, inch(0.62), 20, sw))
        y += rh
    y += 52
    for i, s in enumerate(["Goods from everywhere,", "declared in New York.",
                           "Every reference is on", "the label at the hem."]):
        g.append(text(W / 2, y + i * 26, s, 18, 500, MONO, ink, "middle", 0.5))
    g.append(text(W / 2, H - m - 6, "DESIGNED BY A MODEL · CLEARED BY A PERSON", 12, 500, MONO, ink, "middle", 1.2))
    name = f"hangtag-{no}.svg" if no else "hangtag-blank.svg"
    return name, fa.svg(2, 3.5, "\n".join(g))


def packing_card():
    # 4 x 6 in insert, 300 gsm uncoated, one ink. The packer fills the top half with a pen.
    W, H = inch(4), inch(6)
    m = inch(0.3)
    ink, sw = RED, 4
    g = []
    g.append(text(m, m + 60, "FREEPORT", 96, 900, DISPLAY, ink, "start", -3))
    g.append(text(W - m, m + 26, "PACKING DECLARATION", 22, 500, MONO, ink, "end", 3))
    g.append(text(W - m, m + 58, "FORM FP-4 · DROP 001", 20, 400, MONO, ink, "end", 2))
    g.append(line(m, m + 86, W - m, m + 86, ink, 7))
    y = m + 110
    g.append(text(m, y + 30, "THIS PARCEL WAS PACKED AND DECLARED AT THE PORT OF NEW YORK", 19, 500, MONO, ink, "start", 1.2))
    y += 48
    rh = 78
    for label in ["ORDER NO", "CONTENTS", "SIZES", "PACKED BY"]:
        g.append(blank_row(m, y, W - 2 * m, rh, label, ink, inch(1.2), 28, sw))
        y += rh
    half = (W - 2 * m) / 2
    g.append(form_row(m, y, half, rh, "PORT", "New York, NY", ink, inch(0.7), 24, sw))
    g.append(blank_row(m + half, y, half, rh, "DATE", ink, inch(0.7), 24, sw))
    y += rh + 44
    blocks = [
        ("CARE", ["Wash cold, inside out. Hang dry. Do not iron the print.",
                  "The puff on 001-04 flattens in a hot dryer and does not come back."]),
        ("RETURNS", ["Within 14 days of delivery, unworn, label attached.",
                     "Write to the address on your order email with the order number.",
                     "We refund the piece, not the shipping. Runs are printed once."]),
        ("DECLARED", ["Every reference on this piece is listed on the woven label",
                      "at the hem, with its origin and coordinates. Objects, never emblems."]),
    ]
    for head, lines in blocks:
        g.append(text(m, y, head, 17, 500, MONO, ink, "start", 2.5))
        y += 26
        for s in lines:
            g.append(text(m, y, s, 19, 400, MONO, ink))
            y += 25
        y += 16
    g.append(stamp(W - m - inch(0.75), H - m - inch(0.5), inch(1.5), inch(0.8),
                   "PORT OF NEW YORK", "DECLARED", DROP_DATE, ink, -6, 1.0))
    g.append(text(m, H - m, "DESIGNED BY A MODEL · CLEARED BY A PERSON", 14, 500, MONO, ink, "start", 1.5))
    return "card-packing.svg", fa.svg(4, 6, "\n".join(g))


def seal_sticker():
    # 4 x 3 in, white matte paper stock, one ink, rounded corners. Folded over the mailer flap; the pop-up bag too.
    W, H = inch(4), inch(3)
    ink = RED
    g = [rrect(6, 6, W - 12, H - 12, 36, ink, 6)]
    g.append(text(W / 2, inch(0.62), "FREEPORT", 150, 900, DISPLAY, ink, "middle", -5))
    g.append(text(W / 2, inch(0.62) + 46, "GOODS FROM EVERYWHERE · DECLARED IN NEW YORK", 20, 500, MONO, ink, "middle", 2.5))
    g.append(line(inch(0.3), inch(1.2), W - inch(0.3), inch(1.2), ink, 5))
    g.append(line(inch(0.3), inch(1.2) + 12, W - inch(0.3), inch(1.2) + 12, ink, 2))
    g.append(text(W / 2, inch(1.72), "SEALED AT THE PORT OF NEW YORK", 32, 700, DISPLAY, ink, "middle", 1))
    g.append(text(W / 2, inch(2.02), "40.7N 74.0W · DROP 001 · " + DROP_DATE, 20, 500, MONO, ink, "middle", 2.5))
    g.append(text(W / 2, inch(2.42), "CONTENTS: CLOTHING · ONE INK · REFERENCES DECLARED ON THE LABEL", 15, 400, MONO, ink, "middle", 1.5))
    # tear line: the seal breaks when the parcel is opened
    g.append(f'<line x1="{inch(0.3)}" y1="{inch(2.7)}" x2="{W - inch(0.3)}" y2="{inch(2.7)}" stroke="{ink}" stroke-width="2" stroke-dasharray="10 8"/>')
    g.append(text(W / 2, inch(2.7) + 30, "OPEN HERE · THE SEAL IS THE RECEIPT", 13, 500, MONO, ink, "middle", 1.5))
    return "sticker-seal.svg", fa.svg(4, 3, "\n".join(g))


def reentry_sticker():
    # 4 x 3 in, the second seal for a return that goes back out or a parcel re-packed after inspection.
    W, H = inch(4), inch(3)
    ink = RED
    g = [rrect(6, 6, W - 12, H - 12, 36, ink, 6)]
    g.append(text(W / 2, inch(0.62), "FREEPORT", 150, 900, DISPLAY, ink, "middle", -5))
    g.append(text(W / 2, inch(0.62) + 46, "GOODS FROM EVERYWHERE · DECLARED IN NEW YORK", 20, 500, MONO, ink, "middle", 2.5))
    g.append(line(inch(0.3), inch(1.2), W - inch(0.3), inch(1.2), ink, 5))
    g.append(line(inch(0.3), inch(1.2) + 12, W - inch(0.3), inch(1.2) + 12, ink, 2))
    g.append(text(W / 2, inch(1.72), "RE-ENTERED AT THE PORT OF NEW YORK", 32, 700, DISPLAY, ink, "middle", 1))
    g.append(text(W / 2, inch(2.02), "OPENED · INSPECTED · SEALED AGAIN", 20, 500, MONO, ink, "middle", 2.5))
    g.append(text(W / 2, inch(2.42), "DATE ______________   OFFICER ______________", 17, 400, MONO, ink, "middle", 1.5))
    g.append(f'<line x1="{inch(0.3)}" y1="{inch(2.7)}" x2="{W - inch(0.3)}" y2="{inch(2.7)}" stroke="{ink}" stroke-width="2" stroke-dasharray="10 8"/>')
    g.append(text(W / 2, inch(2.7) + 30, "OPEN HERE · THE SEAL IS THE RECEIPT", 13, 500, MONO, ink, "middle", 1.5))
    return "sticker-seal-reentered.svg", fa.svg(4, 3, "\n".join(g))


def size_sticker(size):
    # 1.25 x 1.25 in, one ink, on the hangtag's back or the polybag. The woven label carries no size.
    W = inch(1.25)
    ink = RED
    g = [rrect(4, 4, W - 8, W - 8, 18, ink, 4)]
    g.append(text(W / 2, inch(0.26), "SIZE", 16, 500, MONO, ink, "middle", 3))
    g.append(text(W / 2, inch(0.86), size, 170 if len(size) == 1 else 130, 900, DISPLAY, ink, "middle", -4))
    g.append(text(W / 2, W - inch(0.12), "FREEPORT · FP-001", 13, 500, MONO, ink, "middle", 1.5))
    return f"sticker-size-{size}.svg", fa.svg(1.25, 1.25, "\n".join(g))


def main():
    os.makedirs(OUT, exist_ok=True)
    files = [hangtag()] + [hangtag(no) for no in PIECES] + [packing_card(), seal_sticker(), reentry_sticker()]
    files += [size_sticker(s) for s in SIZES]
    sizes = {}
    for name, content in files:
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
        w_in = float(content.split('width="')[1].split('in"')[0])
        h_in = float(content.split('height="')[1].split('in"')[0])
        sizes[name] = (w_in, h_in)
        print("wrote packaging/" + name, f"{w_in} x {h_in} in")
    if "--render" not in sys.argv:
        return
    os.makedirs(PREVIEWS, exist_ok=True)
    for name, (w_in, h_in) in sizes.items():
        fa.render(os.path.join(OUT, name), os.path.join(PREVIEWS, name.replace(".svg", ".png")),
                  int(w_in * 96), int(h_in * 96), fa.PREVIEW_SCALE)
        print("preview", name)


if __name__ == "__main__":
    main()
