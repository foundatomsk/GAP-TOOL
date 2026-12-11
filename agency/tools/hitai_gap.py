#!/usr/bin/env python3
"""Hitai Studio poster 8: one drag, equal gaps (the Gap Tool, isometric).

Writes marketing/posters/hitai-gap/poster.html (1080 x 1440) and
motion.html (1080 x 1920); --render adds poster.png, motion.mp4 (6 s) and
motion-cover.png.

The studio's tooling example from the capabilities deck, the Gap Tool for
Illustrator (script/GapTool.jsx at the repository root), drawn as an
isometric artboard: five blocks sit at uneven gaps on the upper row and at
equal gaps on the lower row, with the gaps dimensioned, the selected gap in
red and a cursor on it. Numbered callouts name the four behaviours. Studio
palette. In motion the upper row's gaps even out block by block, then the
dimension lines draw.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hitai_poster as hp  # noqa: E402
from hitai_poster import CX, CY, iso, shade, poly, box, sphere, m_top, m_left, m_right  # noqa: E402
from hitai_popup import callout  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "marketing" / "posters" / "hitai-gap"
INK, PAPER, ACCENT, MUTED, FIELD = "#141414", "#f4efe6", "#d8321f", "#7a756d", "#e4ddd0"
BOARD = "#ffffff"
MONO = "'IBM Plex Mono',monospace"
SANS = "Archivo,sans-serif"
WIDTHS = [70, 50, 90, 60, 80]          # the five objects along x
UNEVEN = [0, 14, 52, 26, 40]           # gaps before each object, upper row (first is the margin)
GAP = 30                               # the equal gap, lower row
HEIGHTS = [26, 40, 20, 34, 28]
COLOURS = [INK, ACCENT, MUTED, INK, FIELD]


def dim(x0, x1, y, z, label, colour=INK, motion=False, cls=""):
    """A dimension line along x on the top plane at (y, z), label above it."""
    p0, p1 = iso(x0, y, z), iso(x1, y, z)
    t0, t1 = iso(x0, y - 8, z), iso(x1, y - 8, z)
    c = f' class="a {cls}"' if motion and cls else ""
    mx, my = iso((x0 + x1) / 2, y + 22, z)
    return (f'<g{c}><line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{colour}" stroke-width="1.5"/>'
            f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{t0[0]:.1f}" y2="{t0[1]:.1f}" stroke="{colour}" stroke-width="1.5"/>'
            f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{t1[0]:.1f}" y2="{t1[1]:.1f}" stroke="{colour}" stroke-width="1.5"/>'
            f'<text x="{mx:.1f}" y="{my:.1f}" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{colour}">{label}</text></g>')


def row(y, gaps, motion, cls_prefix, shifts=None):
    """Five blocks along x; `shifts` are per-block translations for the motion (iso x units)."""
    g, x = [], 40
    xs = []
    for i, (w, gap) in enumerate(zip(WIDTHS, gaps)):
        x += gap
        xs.append(x)
        style = ""
        if motion and shifts:
            dx = shifts[i]
            style = f' style="--dx:{dx * CX:.1f}px;--dy:{dx * CY:.1f}px;animation-delay:{1.4 + i * .25:.2f}s"'
        cls = f' class="a {cls_prefix}"' if motion and shifts else ""
        g.append(f'<g{cls}{style}>{box(x, y, 0, w, 50, HEIGHTS[i], COLOURS[i])}</g>')
        x += w
    return "".join(g), xs


def scene(motion):
    g = []
    a = (lambda cls: f' class="a {cls}"') if motion else (lambda cls: "")
    BW, BD = 560, 330
    g.append(f'<g{a("board")}>{box(0, 0, -14, BW, BD, 14, BOARD, edge=False)}</g>')
    # lower row: equal gaps, already done
    even = [GAP] * 5
    lower, lx = row(190, even, motion, "")
    # upper row: uneven, and in motion each block slides to its even position
    shifts = []
    xu, xe = 40, 40
    for i, w in enumerate(WIDTHS):
        xu += UNEVEN[i]
        xe += even[i]
        shifts.append(xe - xu)
        xu += w
        xe += w
    upper, ux = row(40, UNEVEN, motion, "slide", shifts)
    g.append(f'<g>{upper}</g>')
    # dimensions for the upper row gaps (before: uneven)
    for i in range(1, 5):
        x0 = ux[i - 1] + WIDTHS[i - 1]
        x1 = ux[i]
        g.append(dim(x0, x1, 40 + 50 + 16, 0, str(x1 - x0), MUTED if i != 2 else ACCENT, motion, "dimu"))
    g.append(f'<g>{lower}</g>')
    for i in range(1, 5):
        x0 = lx[i - 1] + WIDTHS[i - 1]
        g.append(dim(x0, lx[i], 190 + 50 + 16, 0, str(GAP), INK, motion, "diml"))
    # the selected gap on the lower row: a red slab between blocks 2 and 3, with the cursor
    sx0, sx1 = lx[1] + WIDTHS[1], lx[2]
    g.append(f'<g{a("sel")}>' + poly([iso(sx0, 190, 1), iso(sx1, 190, 1), iso(sx1, 240, 1), iso(sx0, 240, 1)], ACCENT))
    cx, cy = iso((sx0 + sx1) / 2 + 12, 236, 22)
    g.append(f'<path d="M {cx:.1f} {cy:.1f} l 0 26 l 7 -6 l 5 11 l 5 -2 l -5 -11 l 9 -1 z" fill="{INK}" stroke="{PAPER}" stroke-width="1.5"/></g>')
    # row labels on the board's front face
    g.append(f'<g transform="{m_left(0, BD, 0)}"><text x="16" y="10" font-family="{MONO}" font-size="9" fill="{INK}">ARTBOARD 1 · BEFORE ABOVE, AFTER BELOW · GAP TOOL FOR ILLUSTRATOR · SAMPLE</text></g>')

    calls = [("01", "MOVE GAP", (sx0 + sx1) / 2, 240, 1, -110, 70), ("02", "RESIZE GAP", lx[4] + WIDTHS[4], 215, HEIGHTS[4], 50, 60),
             ("03", "MOVE OBJECTS WITH GAP", ux[0] + 20, 40, HEIGHTS[0], -40, -110), ("04", "RESIZE GAP, MOVE OBJECTS", ux[4] + WIDTHS[4], 65, HEIGHTS[4], -20, -330)]
    for c in calls:
        g.append(callout(*c, motion))
    ext = []
    for n, label, x, y, z, dx, dy in calls:
        px, py = iso(x, y, z)
        wtext = 13.2 * (len(label) + 3) + 12
        ext.append((px + dx + (wtext if dx > 0 else -wtext), py + dy))
    pts = [iso(0, BD, -14), iso(BW, 0, -14), iso(0, 0, 60), iso(BW, BD, -14)] + ext
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return "".join(g), (min(xs), min(ys), max(xs), max(ys))


MOTION_CSS = """
.a{animation-duration:1s;animation-timing-function:cubic-bezier(.3,.7,.2,1);animation-fill-mode:both}
.board{animation-name:fade;animation-duration:.6s}
.slide{animation-name:slide;animation-duration:.9s}
.dimu{animation-name:fadeout;animation-duration:.5s;animation-delay:1.3s}
.diml{animation-name:fade;animation-delay:3.4s}
.sel{animation-name:fade;animation-delay:3.8s}
.lbl{animation-name:fade;animation-delay:4.4s}
.band{animation:fade 1s both;animation-delay:4.8s}
@keyframes slide{from{transform:translate(0,0)}to{transform:translate(var(--dx),var(--dy))}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes fadeout{from{opacity:1}to{opacity:0}}
"""


def page(motion):
    W, H = (1080, 1920) if motion else (1080, 1440)
    inner, (x0, y0, x1, y1) = scene(motion)
    scale = min(1.7, (W - 72) / (x1 - x0))
    sw, sh = (x1 - x0) * scale, (y1 - y0) * scale
    pad = 190 if motion else 0
    tx = (W - sw) / 2 - x0 * scale
    ty = pad + 170 + (H - 2 * pad - 170 - 110 - sh) / 2 - y0 * scale
    header = (f'<div class="hd" style="top:{pad + 44}px"><div>ONE DRAG,<br>EQUAL GAPS</div><div class="r">HITAI STUDIO<br>NEW YORK · 2026</div></div>'
              f'<div class="ft" style="bottom:{pad + 40}px"><span>01 MOVE GAP &nbsp; 02 RESIZE GAP &nbsp; 03 MOVE OBJECTS WITH GAP &nbsp; 04 RESIZE GAP, MOVE OBJECTS<br>THE GAP TOOL FOR ILLUSTRATOR · TOOLING IS QUOTED PER JOB</span><span>DRAFT</span></div>')
    bands = ""
    if motion:
        bands = ('<div class="band top"><span>HITAI STUDIO</span><span>ONE DRAG, EQUAL GAPS</span></div>'
                 '<div class="band bottom"><span>THE GAP TOOL FOR ILLUSTRATOR</span><span>DRAFT</span></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Hitai Studio gap {'motion' if motion else 'poster'}</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@500;600;700&family=IBM+Plex+Mono:wght@400;700&display=swap');
html,body{{margin:0;background:{PAPER}}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative}}
svg{{position:absolute;inset:0}}
.band{{position:absolute;left:0;right:0;height:150px;display:flex;align-items:center;justify-content:space-between;padding:0 48px;box-sizing:border-box;font-family:{SANS};font-weight:600;font-size:28px;letter-spacing:.06em;color:{PAPER};background:{INK}}}
.band.top{{top:0}}.band.bottom{{bottom:0;background:{ACCENT}}}
.hd,.ft{{position:absolute;left:48px;right:48px;display:flex;justify-content:space-between;font-family:{SANS};font-weight:700;color:{INK}}}
.hd{{font-size:58px;line-height:1.0;letter-spacing:-.015em}}.hd .r{{text-align:right;font-weight:600;font-size:24px;line-height:1.25;padding-top:8px;font-family:{MONO}}}
.ft{{font-family:{MONO};font-size:17px;font-weight:400;letter-spacing:.02em;line-height:1.5;align-items:flex-end}}
{MOTION_CSS if motion else ""}
{'.hd,.ft{display:none}' if motion else ''}
</style></head><body>
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<g transform="translate({tx:.1f},{ty:.1f}) scale({scale:.4f})">{inner}</g>
</svg>{header}{bands}</body></html>"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--render", action="store_true", help="also render PNG and MP4 (Playwright + ffmpeg)")
    args = ap.parse_args()
    hp.write_outputs(OUT, page, args.render)


if __name__ == "__main__":
    sys.exit(main())
