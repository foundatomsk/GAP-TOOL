#!/usr/bin/env python3
"""Hitai Studio poster 4: New York, block by block (isometric city grid).

Writes marketing/posters/hitai-city/poster.html (1080 x 1440) and
motion.html (1080 x 1920); --render adds poster.png, motion.mp4 (6 s) and
motion-cover.png.

A grid of city blocks drawn isometric, low blocks in paper and field, a few
in ink; the tall red blocks spell HITAI and STUDIO when read from above,
one letter cell per block. One block carries the studio callout with the
coordinates. Big type above and below the band. Studio palette. Reference:
block-by-block city abstractions and isometric pixel maps of New York;
nothing copied. In motion the blocks rise in a wave from the back corner,
the red ones last.
"""
import argparse
import random
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hitai_poster as hp  # noqa: E402
from hitai_sheet import sheet  # noqa: E402
from hitai_poster import iso, box, sphere  # noqa: E402
from hitai_blocks import FONT  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "marketing" / "posters" / "hitai-city"
INK, PAPER, ACCENT, MUTED, FIELD = "#141414", "#f4efe6", "#d8321f", "#7a756d", "#e4ddd0"
GROUND = "#ebe5d9"
MONO = "'IBM Plex Mono',monospace"
SANS = "Archivo,sans-serif"
WORDS = ("HITAI", "STUDIO")
P, B = 30, 22          # cell pitch and block footprint; the rest is street
MARGIN = 1             # cells of plain city around the words
GAP_ROWS = 2           # street rows between the two words


def letter_cells():
    """Set of (col, row) cells that are letters, over the two words."""
    cells, row0 = set(), MARGIN
    for word in WORDS:
        x = MARGIN
        for ch in word:
            rows = FONT[ch]
            for r, line in enumerate(rows):
                for c, bit in enumerate(line):
                    if bit == "#":
                        cells.add((x + c, row0 + r))
            x += len(rows[0]) + 1
        row0 += 7 + GAP_ROWS
    return cells


def scene(motion):
    g = []
    cols = MARGIN * 2 + max(sum(len(FONT[c][0]) + 1 for c in w) - 1 for w in WORDS)
    rows = MARGIN * 2 + 7 * len(WORDS) + GAP_ROWS * (len(WORDS) - 1)
    letters = letter_cells()
    rnd = random.Random(26)
    W, D = cols * P, rows * P
    g.append(f'<g{" class=\"a ground\"" if motion else ""}>{box(-P, -P, -18, W + P, D + P, 18, GROUND)}</g>')
    # studio block: the top-right cell of the A in HITAI
    studio = None
    for c, r in sorted(letters):
        if r == MARGIN + 1 and c > MARGIN + 17 and c < MARGIN + 23:
            studio = (c, r)
            break
    order = sorted((c, r) for r in range(rows) for c in range(cols))
    order.sort(key=lambda t: (t[0] + t[1], t[0]))
    for c, r in order:
        if (c, r) in letters:
            x, y, size, h, colour = c * P, r * P, P, 46, ACCENT
            delay = 2.4 + (c + r) * 0.03
        else:
            x, y, size = c * P + (P - B) / 2, r * P + (P - B) / 2, B
            h = rnd.choice([4, 4, 6, 8, 10, 14, 18, 24])
            colour = rnd.choice([FIELD, FIELD, FIELD, PAPER, PAPER, MUTED, INK]) if h > 8 else FIELD
            delay = 0.3 + (c + r) * 0.035
        cls = f' class="a blk" style="animation-delay:{delay:.2f}s"' if motion else ""
        g.append(f'<g{cls}>{box(x, y, 0, size, size, h, colour, shadow=False, edge=(c, r) not in letters)}</g>')
    # a few red spheres on the streets
    for i in range(5):
        c, r = rnd.randint(0, cols - 1), rnd.randint(0, rows - 1)
        sx, sy = iso(c * P, r * P + P / 2, 0)
        g.append(sphere(sx, sy, 5, ACCENT, "ball" if motion else ""))
    # callout on the studio block
    if studio and hp.NOTES:
        c, r = studio
        sx, sy = iso(c * P + P / 2, r * P + P / 2, 46)
        ex, ey = sx + 120, sy - 70
        cls = ' class="a lbl"' if motion else ""
        g.append(f'<g{cls}><line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="1.5"/>'
                 f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="5" fill="{INK}"/>'
                 f'<text x="{ex + 10:.1f}" y="{ey - 4:.1f}" font-family="{MONO}" font-size="20" fill="{INK}">HITAI STUDIO</text>'
                 f'<text x="{ex + 10:.1f}" y="{ey + 20:.1f}" font-family="{MONO}" font-size="20" fill="{MUTED}">40.7N 74.0W</text></g>')
    pts = [iso(-P, D, -18), iso(W, -P, -18), iso(0, 0, 60), iso(W, D, -18), (iso(W, -P, 0)[0] + 60, 0)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts if p[1]]
    return "".join(g), (min(xs), min(ys), max(xs), max(ys))


MOTION_CSS = """
.a{animation-duration:.9s;animation-timing-function:cubic-bezier(.2,.8,.2,1);animation-fill-mode:both}
.ground{animation-name:fade;animation-duration:.6s}
.blk{animation-name:rise}
.ball{animation-name:bounce;animation-delay:4.2s}
.lbl{animation-name:fade;animation-delay:4.4s}
.band{animation:fade 1s both;animation-delay:4.6s}
.hd{animation:fade 1s both;animation-delay:.2s}.ft{animation:fade 1s both;animation-delay:4.6s}
@keyframes rise{from{transform:translateY(160px);opacity:0}45%{opacity:1}to{transform:none;opacity:1}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes bounce{from{transform:translateY(-200px);opacity:0}60%{transform:translateY(0);opacity:1}78%{transform:translateY(-14px)}to{transform:none;opacity:1}}
"""


def page(motion):
    inner, bbox = scene(motion)
    return sheet(inner, bbox, motion, bg=INK, fg=PAPER, accent=ACCENT, title=["NEW YORK,", "BLOCK", "BY BLOCK"], num="04",
                 small="40.7N 74.0W · READ THE RED BLOCKS FROM ABOVE", fill=1.5, ay=0.63, motion_css=MOTION_CSS, page_title="Hitai Studio city")

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--render", action="store_true", help="also render PNG and MP4 (Playwright + ffmpeg)")
    ap.add_argument("--notes", action="store_true", help="callouts, leaders and legends on (a working version)")
    args = ap.parse_args()
    hp.NOTES = args.notes
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "poster.html").write_text(page(False), encoding="utf-8")
    (OUT / "motion.html").write_text(page(True), encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}/poster.html and motion.html")
    if args.render:
        subprocess.run(["node", str(HERE / "render_asset.js"), str(OUT / "poster.html"), str(OUT / "poster.png"), "1080", "1440"], check=True)
        subprocess.run(["node", str(HERE / "render_reel.js"), str(OUT / "motion.html"), str(OUT / "motion.mp4"), "6", "30", "1080", "1920"], check=True)
        print("rendered poster.png, motion.mp4, motion-cover.png")


if __name__ == "__main__":
    sys.exit(main())
