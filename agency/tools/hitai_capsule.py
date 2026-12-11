#!/usr/bin/env python3
"""Hitai Studio poster 5: a capsule, held together (isometric flat lay).

Writes marketing/posters/hitai-capsule/poster.html (1080 x 1440) and
motion.html (1080 x 1920); --render adds poster.png, motion.mp4 (6 s) and
motion-cover.png.

The deck's capsule job (a set that holds together plus launch graphics) as
an isometric flat lay on a cutting mat: an open mailer box with the folded
set inside, a tee laid flat with a sample placement spec in dashed red and
dimension lines, a hang tag, one pot of ink. Numbered callouts, legend in
the footer. Studio palette; the spec is marked SAMPLE and is not a client
fact. In motion the set drops into the box, the spec draws itself, the
callouts fade in.
"""
import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hitai_poster import CX, CY, iso, shade, poly, box, sphere, m_top, m_left, m_right  # noqa: E402
from hitai_popup import TEE, callout  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "marketing" / "posters" / "hitai-capsule"
INK, PAPER, ACCENT, MUTED, FIELD = "#141414", "#f4efe6", "#d8321f", "#7a756d", "#e4ddd0"
KRAFT, MAT = "#d8c1a0", "#dcd5c8"
MONO = "'IBM Plex Mono',monospace"
SANS = "Archivo,sans-serif"


def scene(motion):
    g = []
    a = (lambda cls: f' class="a {cls}"') if motion else (lambda cls: "")
    MW, MD = 640, 440
    # cutting mat with a 40-unit grid
    g.append(f'<g{a("mat")}>{box(0, 0, -10, MW, MD, 10, MAT, edge=False)}')
    for k in range(40, MW, 40):
        p0, p1 = iso(k, 0, 0), iso(k, MD, 0)
        g.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{shade(MAT, .9)}" stroke-width="1"/>')
    for k in range(40, MD, 40):
        p0, p1 = iso(0, k, 0), iso(MW, k, 0)
        g.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{shade(MAT, .9)}" stroke-width="1"/>')
    g.append(f'<g transform="{m_top(0, MD - 44, 0)}"><text x="14" y="30" font-family="{MONO}" font-size="16" fill="{MUTED}">CUTTING MAT · 40 MM GRID · SAMPLE</text></g></g>')

    # mailer box, open: walls as four thin boxes, lid flap hinged at the back
    bx, by, bw, bd, bh, t = 40, 40, 260, 200, 56, 8
    g.append(f'<g{a("boxp")}>')
    g.append(poly([iso(bx, by, 0), iso(bx + bw, by, 0), iso(bx + bw, by + bd, 0), iso(bx, by + bd, 0)], shade(KRAFT, .72)))   # floor inside
    g.append(box(bx, by, 0, bw, t, bh, KRAFT, shadow=False))            # back wall
    g.append(box(bx, by, 0, t, bd, bh, KRAFT, shadow=False))            # left wall
    g.append(f'<g class="lid">' + poly([iso(bx, by, bh), iso(bx + bw, by, bh), iso(bx + bw, by - 26, bh + 150), iso(bx, by - 26, bh + 150)], shade(KRAFT, 1.08)) + '</g>')
    lx, ly = iso(bx, by - 26, bh + 150)
    g.append(f'<g transform="matrix({CX:.4f},{CY},-0.138,1,{lx:.1f},{ly:.1f})">'
             f'<text x="22" y="62" font-family="\'Archivo Black\',{SANS}" font-size="44" fill="{ACCENT}">HITAI</text>'
             f'<text x="22" y="96" font-family="{MONO}" font-size="16" fill="{INK}">CAPSULE · NEW YORK · 2026</text></g>')
    g.append('</g>')
    # the folded set inside the box: three stacked tees
    for i, colour in enumerate([INK, ACCENT, PAPER]):
        z, ox = i * 18, (2 - i) * 14
        g.append(f'<g{a(f"set{i + 1}")}>{box(bx + 24 + ox, by + 24 + ox // 2, z, 190, 134, 18, colour, shadow=False)}'
                 f'<g transform="{m_top(bx + 24 + ox, by + 24 + ox // 2, z + 18)}"><path d="M 86 0 q 14 16 28 0" fill="none" stroke="{PAPER if colour == INK else INK}" stroke-width="2"/></g></g>')
    g.append(box(bx + bw - t, by, 0, t, bd, bh, KRAFT, shadow=False))   # right wall
    g.append(box(bx, by + bd - t, 0, bw, t, bh, KRAFT, shadow=False))   # front wall
    g.append(f'<g transform="{m_left(bx, by + bd, bh)}"><text x="14" y="46" font-family="{MONO}" font-size="18" fill="{INK}">THE SET · 3 PIECES</text></g>')

    # tee laid flat with the placement spec
    tx0, ty0 = 340, 60
    g.append(f'<g{a("tee")}><g transform="{m_top(tx0, ty0, 0)}"><g transform="scale(3.6)">'
             f'<path d="{TEE}" fill="{PAPER}" stroke="{INK}" stroke-width="1.2"/></g>'
             f'<rect class="spec" x="100" y="118" width="120" height="104" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-dasharray="10 8"/>'
             f'<line x1="100" y1="240" x2="220" y2="240" stroke="{INK}" stroke-width="1.5"/><line x1="100" y1="234" x2="100" y2="246" stroke="{INK}" stroke-width="1.5"/><line x1="220" y1="234" x2="220" y2="246" stroke="{INK}" stroke-width="1.5"/>'
             f'<text x="160" y="262" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{INK}">W</text>'
             f'<line x1="240" y1="118" x2="240" y2="222" stroke="{INK}" stroke-width="1.5"/><line x1="234" y1="118" x2="246" y2="118" stroke="{INK}" stroke-width="1.5"/><line x1="234" y1="222" x2="246" y2="222" stroke="{INK}" stroke-width="1.5"/>'
             f'<text x="252" y="170" font-family="{MONO}" font-size="15" fill="{INK}">H</text>'
             f'<text x="100" y="104" font-family="{MONO}" font-size="14" fill="{ACCENT}">CENTRE CHEST · SAMPLE</text>'
             f'</g></g>')
    # hang tag standing on the mat
    hx, hy = 70, 300
    g.append(f'<g{a("tag")}>{box(hx, hy, 0, 70, 6, 100, PAPER, shadow=True)}'
             f'<g transform="{m_left(hx, hy + 6, 100)}"><text x="8" y="26" font-family="{MONO}" font-size="12" fill="{INK}">HITAI</text><text x="8" y="44" font-family="{MONO}" font-size="12" fill="{MUTED}">ONE OF</text><text x="8" y="60" font-family="{MONO}" font-size="12" fill="{MUTED}">THE SET</text><circle cx="35" cy="86" r="4" fill="none" stroke="{ACCENT}" stroke-width="2"/></g>'
             + sphere(*iso(hx + 35, hy + 40, 0), 5, ACCENT) + '</g>')
    # ink pot: a short cylinder
    ix, iy, ir, ih = 585, 395, 30, 42
    cx0, cy0 = iso(ix, iy, 0)
    cx1, cy1 = iso(ix, iy, ih)
    g.append(f'<g{a("ink")}><ellipse cx="{cx0:.1f}" cy="{cy0:.1f}" rx="{ir * 1.22:.1f}" ry="{ir * .7:.1f}" fill="rgba(0,0,0,.18)"/>'
             f'<rect x="{cx0 - ir * 1.22:.1f}" y="{cy1:.1f}" width="{ir * 2.44:.1f}" height="{cy0 - cy1:.1f}" fill="{shade(INK, 1.1)}"/>'
             f'<ellipse cx="{cx0:.1f}" cy="{cy0:.1f}" rx="{ir * 1.22:.1f}" ry="{ir * .7:.1f}" fill="{shade(INK, 1.1)}"/>'
             f'<ellipse cx="{cx1:.1f}" cy="{cy1:.1f}" rx="{ir * 1.22:.1f}" ry="{ir * .7:.1f}" fill="{INK}"/>'
             f'<ellipse cx="{cx1:.1f}" cy="{cy1:.1f}" rx="{ir * .9:.1f}" ry="{ir * .52:.1f}" fill="{ACCENT}"/></g>')

    calls = [("01", "THE SET", bx + 240, by + 60, 54, 120, -90), ("02", "PLACEMENT", tx0 + 230, ty0 + 110, 0, 110, -60),
             ("03", "HANG TAG", hx + 35, hy, 100, -90, -40), ("04", "ONE INK", ix + ir, iy, ih, 110, -30)]
    for c in calls:
        g.append(callout(*c, motion))
    ext = []
    for n, label, x, y, z, dx, dy in calls:
        sx, sy = iso(x, y, z)
        wtext = 14 * (len(label) + 4) + 10
        ext.append((sx + dx + (wtext if dx > 0 else -wtext), sy + dy))
    pts = [iso(0, MD, -10), iso(MW, 0, -10), iso(bx, by - 26, bh + 150), iso(MW, MD, -10)] + ext
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return "".join(g), (min(xs), min(ys), max(xs), max(ys))


MOTION_CSS = """
.a{animation-duration:1s;animation-timing-function:cubic-bezier(.2,.8,.2,1);animation-fill-mode:both}
.mat{animation-name:fade;animation-duration:.6s}
.boxp{animation-name:fade;animation-delay:.4s}
.set1{animation-name:dropin;animation-delay:1.2s}.set2{animation-name:dropin;animation-delay:1.5s}.set3{animation-name:dropin;animation-delay:1.8s}
.tee{animation-name:fade;animation-delay:2.3s}
.spec{stroke-dashoffset:460;animation:draw 1.2s linear both;animation-delay:2.8s}
.tag{animation-name:rise;animation-delay:3.2s}.ink{animation-name:rise;animation-delay:3.5s}
.lbl{animation-name:fade;animation-delay:4.2s}
.band{animation:fade 1s both;animation-delay:4.6s}
@keyframes dropin{from{transform:translateY(-260px);opacity:0}30%{opacity:1}75%{transform:translateY(0)}88%{transform:translateY(-8px)}to{transform:none;opacity:1}}
@keyframes rise{from{transform:translateY(120px);opacity:0}40%{opacity:1}to{transform:none;opacity:1}}
@keyframes draw{to{stroke-dashoffset:0}}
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
    header = (f'<div class="hd" style="top:{pad + 44}px"><div>A CAPSULE,<br>HELD TOGETHER</div><div class="r">HITAI STUDIO<br>NEW YORK · 2026</div></div>'
              f'<div class="ft" style="bottom:{pad + 40}px"><span>01 THE SET, THREE PIECES &nbsp; 02 PLACEMENT, A SAMPLE SPEC &nbsp; 03 HANG TAG &nbsp; 04 ONE INK<br>A SET THAT HOLDS TOGETHER, PLUS LAUNCH GRAPHICS</span><span>DRAFT</span></div>')
    bands = ""
    if motion:
        bands = ('<div class="band top"><span>HITAI STUDIO</span><span>A CAPSULE, HELD TOGETHER</span></div>'
                 '<div class="band bottom"><span>THE SET · PLACEMENT · HANG TAG · ONE INK</span><span>DRAFT</span></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Hitai Studio capsule {'motion' if motion else 'poster'}</title>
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
