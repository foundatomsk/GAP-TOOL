#!/usr/bin/env python3
"""Hitai Studio poster 6: a drop graphic, one ink (isometric print table).

Writes marketing/posters/hitai-drop/poster.html (1080 x 1440) and
motion.html (1080 x 1920); --render adds poster.png, motion.mp4 (6 s) and
motion-cover.png.

The deck's drop-graphic job (one to three print-ready graphics with
placement and colour specs) as a screen-print table drawn isometric: a tee
pinned flat with the graphic on it, the screen frame floating above on
dashed leaders with the stencil in its mesh, the squeegee on the frame, one
pot of ink, a swatch card. Numbered callouts, legend in the footer. Studio
palette; the graphic is a sample mark, not a client's. In motion the screen
lowers onto the tee, the squeegee pulls, the screen lifts and the graphic
is there.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hitai_poster as hp  # noqa: E402
from hitai_poster import CX, CY, iso, shade, poly, box, sphere, m_top, m_left, m_right, star  # noqa: E402
from hitai_popup import TEE, callout  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "marketing" / "posters" / "hitai-drop"
INK, PAPER, ACCENT, MUTED, FIELD = "#141414", "#f4efe6", "#d8321f", "#7a756d", "#e4ddd0"
MAT, WOOD = "#dcd5c8", "#d8c1a0"
MONO = "'IBM Plex Mono',monospace"
SANS = "Archivo,sans-serif"


def mark(colour):
    """The sample graphic: a sun with a hole, the studio's 'one thing' mark for this study."""
    return star(0, 0, 54, 40, 12, colour) + f'<circle r="16" fill="{PAPER}"/>'


def scene(motion):
    g = []
    a = (lambda cls: f' class="a {cls}"') if motion else (lambda cls: "")
    MW, MD = 560, 400
    g.append(f'<g{a("mat")}>{box(0, 0, -12, MW, MD, 12, MAT, edge=False)}')
    for k in range(40, MW, 40):
        p0, p1 = iso(k, 0, 0), iso(k, MD, 0)
        g.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{shade(MAT, .92)}" stroke-width="1"/>')
    for k in range(40, MD, 40):
        p0, p1 = iso(0, k, 0), iso(MW, k, 0)
        g.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{shade(MAT, .92)}" stroke-width="1"/>')
    g.append(f'<g transform="{m_left(0, MD, 0)}"><text x="16" y="10" font-family="{MONO}" font-size="11" fill="{INK}">PRINT TABLE · SAMPLE MARK · ONE INK</text></g></g>')

    # the tee, pinned flat, with the graphic on the chest
    tx0, ty0, S = 120, 40, 3.9
    tee_top = m_top(tx0, ty0, 0)
    g.append(f'<g{a("tee")}><g transform="{tee_top}"><g transform="scale({S})"><path d="{TEE}" fill="{PAPER}" stroke="{INK}" stroke-width="1.1"/></g>'
             f'<g class="graphic"><g transform="translate({35 * S:.0f},{48 * S:.0f})">{mark(ACCENT)}</g></g>'
             + "".join(f'<circle cx="{px * S:.0f}" cy="{py * S:.0f}" r="4" fill="{INK}"/>' for px, py in [(2, 20), (68, 20), (16, 80), (54, 80)]) + '</g></g>')
    # swatch card beside the tee
    sx0, sy0 = 450, 250
    g.append(f'<g{a("swatch")}>{box(sx0, sy0, 0, 90, 130, 4, PAPER, shadow=True, edge=False)}'
             f'<g transform="{m_top(sx0, sy0, 4)}"><rect x="10" y="10" width="70" height="58" fill="{ACCENT}"/>'
             f'<text x="10" y="90" font-family="{MONO}" font-size="12" fill="{INK}">ONE INK</text><text x="10" y="106" font-family="{MONO}" font-size="12" fill="{MUTED}">ACCENT</text><text x="10" y="122" font-family="{MONO}" font-size="12" fill="{MUTED}">SAMPLE</text></g></g>')
    # ink pot
    ix, iy, ir, ih = 470, 120, 30, 42
    cx0, cy0 = iso(ix, iy, 0)
    cx1, cy1 = iso(ix, iy, ih)
    g.append(f'<g{a("ink")}><ellipse cx="{cx0:.1f}" cy="{cy0:.1f}" rx="{ir * 1.22:.1f}" ry="{ir * .7:.1f}" fill="rgba(0,0,0,.18)"/>'
             f'<rect x="{cx0 - ir * 1.22:.1f}" y="{cy1:.1f}" width="{ir * 2.44:.1f}" height="{cy0 - cy1:.1f}" fill="{shade(INK, 1.1)}"/>'
             f'<ellipse cx="{cx0:.1f}" cy="{cy0:.1f}" rx="{ir * 1.22:.1f}" ry="{ir * .7:.1f}" fill="{shade(INK, 1.1)}"/>'
             f'<ellipse cx="{cx1:.1f}" cy="{cy1:.1f}" rx="{ir * 1.22:.1f}" ry="{ir * .7:.1f}" fill="{INK}"/>'
             f'<ellipse cx="{cx1:.1f}" cy="{cy1:.1f}" rx="{ir * .9:.1f}" ry="{ir * .52:.1f}" fill="{ACCENT}"/></g>')

    # the screen: a wooden frame floating above the tee, mesh with the stencil, squeegee on top
    FL = 150                                   # float height
    fx, fy, fw, fd, ft, fh = tx0 - 10, ty0 + 60, 290, 240, 18, 14
    for px, py in [(fx + 4, fy + 4), (fx + fw - 4, fy + fd - 4)]:
        p0, p1 = iso(px, py, 0), iso(px, py, FL)
        g.append(f'<g class="ldr"><line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="6 6"/><circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="4" fill="{INK}"/></g>')
    g.append(f'<g{a("screen")} style="--lift:{-FL}px">')
    mesh = [iso(fx + ft, fy + ft, FL + fh), iso(fx + fw - ft, fy + ft, FL + fh), iso(fx + fw - ft, fy + fd - ft, FL + fh), iso(fx + ft, fy + fd - ft, FL + fh)]
    g.append(box(fx, fy, FL, fw, ft, fh, WOOD, shadow=False))              # back rail
    g.append(box(fx, fy, FL, ft, fd, fh, WOOD, shadow=False))              # left rail
    g.append(poly(mesh, "rgba(244,239,230,.55)"))                          # mesh
    mx, my = tx0 + 35 * S, ty0 + 48 * S                 # the mark's centre on the table
    g.append(f'<g transform="{m_top(fx + ft, fy + ft, FL + fh)}"><g transform="translate({mx - fx - ft:.0f},{my - fy - ft:.0f})">{mark(INK)}</g></g>')
    g.append(box(fx + fw - ft, fy, FL, ft, fd, fh, WOOD, shadow=False))    # right rail
    g.append(box(fx, fy + fd - ft, FL, fw, ft, fh, WOOD, shadow=False))    # front rail
    g.append(f'<g transform="{m_left(fx, fy + fd, FL + fh)}"><text x="12" y="12" font-family="{MONO}" font-size="10" fill="{INK}">SCREEN · 230 MESH · SAMPLE</text></g>')
    # squeegee: a handle (box) with a rubber blade, on the mesh, pulled along the local x axis
    g.append(f'<g class="sq"><g transform="{m_top(fx + ft, fy + ft, FL + fh)}"><g class="pull">'
             f'<rect x="0" y="8" width="{fw - 2 * ft}" height="22" fill="{ACCENT}"/></g></g>'
             f'<g class="pull-h">{box(fx + ft + 20, fy + 36, FL + fh, fw - 2 * ft - 40, 18, 44, INK, shadow=False)}</g></g>')
    g.append('</g>')

    calls = [("01", "THE SCREEN", fx + fw, fy + fd * .4, FL + fh, 100, -60), ("02", "THE PULL", fx + fw * .5, fy + 36, FL + fh + 44, -120, -60),
             ("03", "THE GRAPHIC", tx0 + 35 * S - 54, ty0 + 48 * S, 0, -120, -10), ("04", "ONE INK", ix + ir, iy, ih, 100, -30),
             ("05", "SWATCH", sx0 + 90, sy0 + 60, 4, 90, 30)]
    for c in calls:
        g.append(callout(*c, motion))
    ext = []
    for n, label, x, y, z, dx, dy in calls:
        px, py = iso(x, y, z)
        wtext = 14 * (len(label) + 4) + 10
        ext.append((px + dx + (wtext if dx > 0 else -wtext), py + dy))
    pts = [iso(0, MD, -12), iso(MW, 0, -12), iso(fx, fy, FL + fh + 60), iso(MW, MD, -12)] + ext
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return "".join(g), (min(xs), min(ys), max(xs), max(ys))


MOTION_CSS = """
.a{animation-duration:1s;animation-timing-function:cubic-bezier(.2,.8,.2,1);animation-fill-mode:both}
.mat{animation-name:fade;animation-duration:.6s}
.tee{animation-name:fade;animation-delay:.4s}.swatch{animation-name:rise;animation-delay:.8s}.ink{animation-name:rise;animation-delay:1s}
.screen{animation:lower 1.2s cubic-bezier(.3,.7,.2,1) both, lift 1s cubic-bezier(.3,.7,.2,1) both;animation-delay:1.2s,4.3s}
.pull{animation:pull 1.2s cubic-bezier(.4,0,.2,1) both;animation-delay:2.7s}
.pull-h{animation:pullh 1.2s cubic-bezier(.4,0,.2,1) both;animation-delay:2.7s}
.graphic{animation:fade .4s both;animation-delay:3.6s}
.ldr{animation:fade .6s both;animation-delay:5.2s}
.lbl{animation-name:fade;animation-delay:5.3s}
.band{animation:fade 1s both;animation-delay:5.3s}
@keyframes lower{from{transform:translateY(0)}to{transform:translateY(var(--lift))}}
@keyframes lift{from{transform:translateY(var(--lift))}to{transform:translateY(0)}}
@keyframes pull{from{transform:translateY(0)}to{transform:translateY(150px)}}
@keyframes pullh{from{transform:translate(0,0)}to{transform:translate(-129.9px,75px)}}
@keyframes rise{from{transform:translateY(120px);opacity:0}40%{opacity:1}to{transform:none;opacity:1}}
@keyframes fade{from{opacity:0}to{opacity:1}}
"""


def page(motion):
    W, H = (1080, 1920) if motion else (1080, 1440)
    inner, (x0, y0, x1, y1) = scene(motion)
    scale = min(1.0, (W - 72) / (x1 - x0))
    sw, sh = (x1 - x0) * scale, (y1 - y0) * scale
    pad = 190 if motion else 0
    tx = (W - sw) / 2 - x0 * scale
    ty = pad + 170 + (H - 2 * pad - 170 - 110 - sh) / 2 - y0 * scale
    header = (f'<div class="hd" style="top:{pad + 44}px"><div>A DROP GRAPHIC,<br>ONE INK</div><div class="r">HITAI STUDIO<br>NEW YORK · 2026</div></div>'
              f'<div class="ft" style="bottom:{pad + 40}px"><span>01 THE SCREEN &nbsp; 02 THE PULL &nbsp; 03 THE GRAPHIC, A SAMPLE MARK &nbsp; 04 ONE INK &nbsp; 05 SWATCH<br>ONE TO THREE PRINT-READY GRAPHICS WITH PLACEMENT AND COLOUR SPECS</span><span>DRAFT</span></div>')
    bands = ""
    if motion:
        bands = ('<div class="band top"><span>HITAI STUDIO</span><span>A DROP GRAPHIC, ONE INK</span></div>'
                 '<div class="band bottom"><span>THE SCREEN · THE PULL · THE GRAPHIC · ONE INK</span><span>DRAFT</span></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Hitai Studio drop {'motion' if motion else 'poster'}</title>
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
