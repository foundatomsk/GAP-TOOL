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
    if studio:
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
    W, H = (1080, 1920) if motion else (1080, 1440)
    inner, (x0, y0, x1, y1) = scene(motion)
    scale = min(1.0, (W - 60) / (x1 - x0))
    sw, sh = (x1 - x0) * scale, (y1 - y0) * scale
    pad = 190 if motion else 0
    tx = (W - sw) / 2 - x0 * scale
    ty = pad + 260 + (H - 2 * pad - 260 - 240 - sh) / 2 - y0 * scale
    header = (f'<div class="hd" style="top:{pad + 40}px"><div class="big">NEW YORK,<br>BLOCK BY BLOCK</div><div class="r">HITAI STUDIO<br>2026</div></div>'
              f'<div class="ft" style="bottom:{pad + 44}px"><div class="big">40.7N 74.0W</div><div class="r">EXPERIENTIAL DESIGN &amp; CLOTHING GRAPHICS<br>FOR INDEPENDENT BRANDS<br><span class="mut">DRAFT · READ THE RED BLOCKS FROM ABOVE</span></div></div>')
    bands = ""
    if motion:
        bands = ('<div class="band top"><span>HITAI STUDIO</span><span>NEW YORK · 2026</span></div>'
                 '<div class="band bottom"><span>DROP GRAPHICS · CAPSULES · POP-UPS</span><span>DRAFT</span></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Hitai Studio city {'motion' if motion else 'poster'}</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@500;600;700&family=IBM+Plex+Mono:wght@400;700&display=swap');
html,body{{margin:0;background:{PAPER}}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative}}
svg{{position:absolute;inset:0}}
.band{{position:absolute;left:0;right:0;height:150px;display:flex;align-items:center;justify-content:space-between;padding:0 48px;box-sizing:border-box;font-family:{SANS};font-weight:600;font-size:28px;letter-spacing:.06em;color:{PAPER};background:{INK}}}
.band.top{{top:0}}.band.bottom{{bottom:0;background:{ACCENT}}}
.hd,.ft{{position:absolute;left:48px;right:48px;display:flex;justify-content:space-between;align-items:flex-end;font-family:{SANS};color:{INK}}}
.big{{font-family:'Archivo Black',{SANS};font-size:78px;line-height:.98;letter-spacing:-.02em;white-space:nowrap}}
.hd .r{{text-align:right;font-family:{MONO};font-size:22px;line-height:1.4;padding-bottom:10px;white-space:nowrap}}
.ft .big{{font-size:84px}}
.ft .r{{text-align:right;font-family:{MONO};font-size:19px;line-height:1.5;padding-bottom:8px;white-space:nowrap}}
.mut{{color:{MUTED}}}
{MOTION_CSS if motion else ""}
</style></head><body>
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<g transform="translate({tx:.1f},{ty:.1f}) scale({scale:.4f})">{inner}</g>
</svg>{header}{bands}</body></html>"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--render", action="store_true", help="also render PNG and MP4 (Playwright + ffmpeg)")
    args = ap.parse_args()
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
