#!/usr/bin/env python3
"""Customs Desk kit: the print pieces for the Freeport Drop 001 pop-up.

Draws, in the label's one ink, the pieces the pop-up concept
(brands/freeport/decks/drop-001-popup/) promises:

  popup/card-visitor-declaration.svg   4 x 6 in card, FORM FP-2; the officer fills it, stamps it, you keep it
  popup/ledger-page.svg                letter page, 20 lines; one row per declared object
  popup/desk-sign.svg                  12 x 4 in rail sign, DECLARATIONS
  popup/stamp-declared.svg             2.5 x 1.5 in rubber-stamp artwork
  popup/wall-form.md                   how the 001-03 back form is printed at two metres

Everything is written through freeport_artwork's helpers, so the working name
comes from NAME / Name there and a rename covers this kit too.

    python3 tools/freeport_popup.py            # write SVGs to brands/freeport/print/popup/
    python3 tools/freeport_popup.py --render   # also PNG previews in brands/freeport/assets/popup/

Nothing here is a cost estimate. The name must clear before any of it is printed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeport_artwork as fa  # noqa: E402

OUT = os.path.join(fa.OUT, "popup")
PREVIEWS = os.path.join(fa.ROOT, "brands", "freeport", "assets", "popup")
RED, PAPER, MONO, DISPLAY, inch = fa.RED, fa.PAPER, fa.MONO, fa.DISPLAY, fa.inch
text, line, rrect, stamp, form_row = fa.text, fa.line, fa.rrect, fa.stamp, fa.form_row

DROP_DATE = "11 FEB 2027"


def blank_row(x, y, w, h, label, ink, label_w, size, sw):
    """A form row with the value left empty, for a pen."""
    return form_row(x, y, w, h, label, "", ink, label_w, size, sw)


def card():
    # 4 x 6 in, one ink. Printed on 300 gsm uncoated card, red only; the pen and the stamp do the rest.
    W, H = inch(4), inch(6)
    m = inch(0.3)
    ink, sw = RED, 4
    g = []
    g.append(text(m, m + 60, "FREEPORT", 96, 900, DISPLAY, ink, "start", -3))
    g.append(text(W - m, m + 26, "VISITOR DECLARATION", 22, 500, MONO, ink, "end", 3))
    g.append(text(W - m, m + 58, "FORM FP-2 · DROP 001", 20, 400, MONO, ink, "end", 2))
    g.append(line(m, m + 86, W - m, m + 86, ink, 7))
    y = m + 110
    rh = 84
    g.append(text(m, y + 30, "ONE THING YOU ARE WEARING THAT CAME FROM SOMEWHERE ELSE", 19, 500, MONO, ink, "start", 1.5))
    y += 48
    for label in ["ITEM", "ORIGIN", "COORDINATES", "DECLARANT"]:
        g.append(blank_row(m, y, W - 2 * m, rh, label, ink, inch(1.25), 30, sw))
        y += rh
    # port and date, two half rows
    half = (W - 2 * m) / 2
    g.append(form_row(m, y, half, rh, "PORT", "New York, NY", ink, inch(0.75), 26, sw))
    g.append(form_row(m + half, y, half, rh, "DATE", DROP_DATE, ink, inch(0.75), 26, sw))
    y += rh + 40
    # stamp box, empty: the officer's stamp lands here
    box_h = inch(2.0)
    g.append(rrect(m, y, W - 2 * m, box_h, 0, ink, sw))
    g.append(text(m + 20, y + 34, "OFFICER'S STAMP", 20, 500, MONO, ink, "start", 3))
    g.append(text(W / 2, y + box_h / 2 + 10, "stamp here", 26, 400, MONO, "#E8B4B6", "middle", 2))
    y += box_h + 30
    # remarks: ruled lines for the officer's note on the item
    rem_h = H - m - 90 - y
    g.append(rrect(m, y, W - 2 * m, rem_h, 0, ink, sw))
    g.append(text(m + 20, y + 34, "REMARKS", 20, 500, MONO, ink, "start", 3))
    ly = y + 90
    while ly < y + rem_h - 20:
        g.append(line(m + 20, ly, W - m - 20, ly, ink, 2))
        ly += 56
    # footer
    g.append(line(m, H - m - 60, W - m, H - m - 60, ink, 7))
    g.append(text(m, H - m - 22, "KEEP THIS CARD. IT IS THE RECEIPT.", 20, 500, MONO, ink, "start", 2))
    g.append(text(W - m, H - m - 22, "goods from everywhere, declared in new york", 18, 400, MONO, ink, "end", 1))
    return "card-visitor-declaration.svg", fa.svg(4, 6, "\n".join(g))


def ledger_page():
    # Letter portrait, 20 ruled lines. One row per declared object; the ledger is next season's research.
    W, H = inch(8.5), inch(11)
    m = inch(0.6)
    ink, sw = RED, 4
    g = []
    g.append(text(m, m + 64, "FREEPORT", 104, 900, DISPLAY, ink, "start", -3))
    g.append(text(W - m, m + 28, "DECLARATIONS LEDGER", 26, 500, MONO, ink, "end", 3))
    g.append(text(W - m, m + 62, f"DROP 001 · PORT OF NEW YORK · {DROP_DATE} · PAGE ____", 22, 400, MONO, ink, "end", 2))
    g.append(line(m, m + 92, W - m, m + 92, ink, 8))
    y = m + 130
    cols = [m, m + inch(0.7), m + inch(3.4), m + inch(5.3), m + inch(6.6), W - m]
    hh = 64
    g.append(rrect(m, y, W - 2 * m, hh, 0, ink, sw, fill=ink))
    for cx, label in zip(cols[:-1], ["NO.", "ITEM", "ORIGIN", "COORDINATES", "TIME"]):
        g.append(text(cx + 18, y + hh * 0.66, label, 24, 500, MONO, PAPER, "start", 3))
    y += hh
    rh = 118
    for i in range(20):
        g.append(rrect(m, y, W - 2 * m, rh, 0, ink, sw))
        for cx in cols[1:-1]:
            g.append(line(cx, y, cx, y + rh, ink, sw))
        g.append(text(cols[0] + 18, y + rh * 0.62, f"{i + 1:03d}", 30, 500, MONO, ink))
        y += rh
    g.append(line(m, H - m - 50, W - m, H - m - 50, ink, 8))
    g.append(text(m, H - m - 14, "ONE LINE PER OBJECT DECLARED · THE OFFICER WRITES, THE VISITOR SPELLS", 22, 500, MONO, ink, "start", 2))
    g.append(text(W - m, H - m - 14, "20 lines · 40 people an hour · 5 pages a day", 22, 400, MONO, ink, "end", 1))
    return "ledger-page.svg", fa.svg(8.5, 11, "\n".join(g))


def desk_sign():
    # 12 x 4 in, for a brass rail holder; paper, one ink.
    W, H = inch(12), inch(4)
    m = inch(0.35)
    ink = RED
    g = []
    g.append(rrect(m / 2, m / 2, W - m, H - m, 0, ink, 10))
    g.append(rrect(m / 2 + 24, m / 2 + 24, W - m - 48, H - m - 48, 0, ink, 4))
    g.append(text(W / 2, H * 0.60, "DECLARATIONS", 300, 900, DISPLAY, ink, "middle", -8))
    g.append(text(W / 2, H * 0.60 + 110, "FREEPORT · PORT OF NEW YORK · FORM FP-2 · NO QUEUE-JUMPING", 36, 500, MONO, ink, "middle", 4))
    return "desk-sign.svg", fa.svg(12, 4, "\n".join(g))


def stamp_declared():
    # 2.5 x 1.5 in rubber-stamp die artwork. Straight (the tilt happens in the hand).
    W, H = inch(2.5), inch(1.5)
    g = [stamp(W / 2, H / 2, W * 0.94, H * 0.9, "FREEPORT · PORT OF NEW YORK", "DECLARED", DROP_DATE, RED, 0, 1.0)]
    return "stamp-declared.svg", fa.svg(2.5, 1.5, "\n".join(g))


WALL_FORM = """# The wall: the 001-03 declaration form at two metres

The only graphic in the room is the back of the 001-03 tee, printed big.

- Source: `../001-03-back-declaration.svg` (10 x 12 in, vector, one ink). It scales without loss.
- Print: 1.67 x 2.00 m (the form's 10:12 ratio at two metres tall), uncoated paper, one colour, stamp red
  `{red}` as a spot or the closest match the printer offers. A large-format blueprint shop can run it as a
  single sheet; a tiled print on eight A1 sheets works for a borrowed window.
- Mounting: taped, not framed. Four strips of paper tape, visible, on the corners. If the host's wall is
  glass, print it reversed on the glass side or mount it on the inside facing in.
- The name on it must clear first. If the name changes, run `python3 tools/rename_label.py` and re-export;
  nothing here is edited by hand.
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    files = [card(), ledger_page(), desk_sign(), stamp_declared()]
    sizes = {}
    for name, content in files:
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(content)
        w_in = float(content.split('width="')[1].split('in"')[0])
        h_in = float(content.split('height="')[1].split('in"')[0])
        sizes[name] = (w_in, h_in)
        print("wrote popup/" + name, f"{w_in} x {h_in} in")
    with open(os.path.join(OUT, "wall-form.md"), "w", encoding="utf-8") as f:
        f.write(fa.rename(WALL_FORM.format(red=RED)))
    if "--render" not in sys.argv:
        return
    os.makedirs(PREVIEWS, exist_ok=True)
    for name, (w_in, h_in) in sizes.items():
        fa.render(os.path.join(OUT, name), os.path.join(PREVIEWS, name.replace(".svg", ".png")),
                  int(w_in * 96), int(h_in * 96), fa.PREVIEW_SCALE)
        print("preview", name)


if __name__ == "__main__":
    main()
