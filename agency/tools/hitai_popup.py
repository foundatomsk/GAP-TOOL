#!/usr/bin/env python3
"""Hitai Studio poster 3: a pop-up, in parts (exploded isometric).

Writes marketing/posters/hitai-popup/poster.html (1080 x 1440) and
motion.html (1080 x 1920); --render adds poster.png, motion.mp4 (6 s) and
motion-cover.png.

The pop-up job from the capabilities deck (layout, fixtures, signage, one
thing to do) drawn as an exploded isometric kit: a plywood floor, a back wall
with the sign, two scaffold-tube rails with tees on hangers, a counter and a
red plinth for the one thing to do. Each part floats above its place on
dashed leaders with a numbered callout. The poster stays exploded; in motion
the parts settle into place. Studio palette (brand/palette.css), unlike the
two studies before it. Reference: scaffolding rails at a Berlin pop-up
(Dezeen) and exploded-view editorial cutaways. Nothing copied.
"""
import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hitai_poster import CX, CY, iso, shade, poly, box, sphere, m_left, m_top, m_right  # noqa: E402
import hitai_poster as hp  # noqa: E402
from hitai_sheet import sheet  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "marketing" / "posters" / "hitai-popup"
INK, PAPER, ACCENT, MUTED, FIELD = "#141414", "#f4efe6", "#d8321f", "#7a756d", "#e4ddd0"
PLY = "#e9dcc3"
SCALE = 0.93
MONO = "'IBM Plex Mono',monospace"
SANS = "Archivo,sans-serif"

TEE = "M 0 18 L 18 0 L 27 0 Q 35 9 43 0 L 52 0 L 70 18 L 62 30 L 55 24 L 55 82 L 15 82 L 15 24 L 8 30 Z"


def leader(x, y, z0, z1):
    if not hp.NOTES:
        return ""
    p0, p1 = iso(x, y, z0), iso(x, y, z1)
    return (f'<g class="ldr"><line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="6 6"/>'
            f'<circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="4" fill="{INK}"/></g>')


def rail(x0, y0, length, lift, motion, tees, cls):
    """Two scaffold posts, a bar, tees on hangers; lifted by `lift`."""
    g = [leader(x0 + 5, y0 + 5, 0, lift), leader(x0 + length - 5, y0 + 5, 0, lift)]
    a = f' class="a {cls}" style="--lift:{lift:.0f}px"' if motion else ""
    parts = [box(x0, y0, lift, 10, 10, 200, MUTED, shadow=False),
             box(x0 + length - 10, y0, lift, 10, 10, 200, MUTED, shadow=False),
             box(x0, y0 + 1, lift + 192, length, 8, 8, INK, shadow=False)]
    # tees hang on the plane y0 + 9, each next one a touch forward
    for i, colour in enumerate(tees):
        u = 22 + i * 44
        m = m_left(x0 + u, y0 + 10 + i * 2, lift + 192)
        hook = f'<path d="M 35 0 Q 35 -14 28 -14 Q 22 -14 22 -8" fill="none" stroke="{INK}" stroke-width="3"/>'
        stroke = f' stroke="{INK}" stroke-width="2"' if colour in (PAPER, FIELD) else ""
        parts.append(f'<g transform="{m}"><g transform="translate(0,6)">{hook}<path d="{TEE}" fill="{colour}"{stroke}/></g></g>')
    g.append(f'<g{a}>{"".join(parts)}</g>')
    return "".join(g)


def callout(n, label, x, y, z, dx, dy, motion):
    """Numbered 2D callout anchored at an iso point, offset (dx, dy) on screen."""
    if not hp.NOTES:
        return ""
    sx, sy = iso(x, y, z)
    ex, ey = sx + dx, sy + dy
    anchor = "end" if dx < 0 else "start"
    tx = ex - 10 if dx < 0 else ex + 10
    cls = ' class="a lbl"' if motion else ""
    return (f'<g{cls}><line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{INK}" stroke-width="1.5"/>'
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="5" fill="{ACCENT}"/>'
            f'<text x="{tx:.1f}" y="{ey + 6:.1f}" text-anchor="{anchor}" font-family="{MONO}" font-size="22" fill="{INK}"><tspan fill="{ACCENT}" font-weight="700">{n}</tspan>  {label}</text></g>')


def scene(motion):
    g = []
    a = (lambda cls, lift: f' class="a {cls}" style="--lift:{lift:.0f}px"') if motion else (lambda cls, lift: "")
    FW, FD = 560, 380
    # floor: plywood sections with seams
    g.append(f'<g{a("floor", 0)}>{box(0, 0, -22, FW, FD, 22, PLY)}')
    for k in range(1, 4):
        p0, p1 = iso(k * FW / 4, 0, 0), iso(k * FW / 4, FD, 0)
        g.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{shade(PLY, .8)}" stroke-width="1.5"/>')
    for k in range(1, 3):
        p0, p1 = iso(0, k * FD / 3, 0), iso(FW, k * FD / 3, 0)
        g.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{shade(PLY, .8)}" stroke-width="1.5"/>')
    g.append('</g>')

    # back wall with the sign, lifted 110
    WL = 170
    g.append(leader(6, 6, 0, WL) + leader(FW - 6, 6, 0, WL))
    g.append(f'<g{a("wall", WL)}>{box(0, 0, WL, FW, 12, 300, PAPER, shadow=False)}')
    face = m_left(0, 12, WL + 300)
    g.append(f'<g transform="{face}"><rect x="28" y="24" width="{FW - 56}" height="110" fill="{ACCENT}"/>'
             f'<text x="50" y="108" font-family="\'Archivo Black\',{SANS}" font-size="78" fill="{PAPER}">POP-UP</text>'
             f'<text x="{FW - 50}" y="108" text-anchor="end" font-family="\'Archivo Black\',{SANS}" font-size="78" fill="{PAPER}">26</text>'
             f'<text x="{FW - 28}" y="170" text-anchor="end" font-family="{MONO}" font-size="20" fill="{INK}">HITAI STUDIO · NEW YORK</text>'
             f'<text x="{FW - 28}" y="200" text-anchor="end" font-family="{MONO}" font-size="20" fill="{MUTED}">40.7N 74.0W · DRAFT</text></g></g>')

    # rails
    g.append(rail(40, 110, 330, 70, motion, [INK, ACCENT, FIELD, INK, FIELD, ACCENT, INK], "rail1"))
    g.append(rail(40, 250, 240, 50, motion, [FIELD, INK, ACCENT, INK, FIELD], "rail2"))

    # counter, lifted 40
    CL = 40
    g.append(leader(420, 200, 0, CL) + leader(540, 320, 0, CL))
    g.append(f'<g{a("counter", CL)}>{box(420, 200, CL, 120, 120, 90, INK, shadow=False)}'
             f'<g transform="{m_top(420, 200, CL + 90)}"><rect x="14" y="14" width="92" height="92" fill="{PAPER}"/></g>'
             f'<g transform="{m_left(420, 320, CL + 90)}"><text x="12" y="58" font-family="{MONO}" font-size="22" fill="{PAPER}">COUNTER</text></g></g>')

    # one thing to do: red plinth with a paper cube, lifted 90
    PL = 90
    g.append(leader(60, 300, 0, PL) + leader(140, 380 - 10, 0, PL))
    g.append(f'<g{a("plinth", PL)}>{box(60, 300, PL, 80, 70, 110, ACCENT, shadow=False)}{box(78, 316, PL + 110, 44, 38, 44, PAPER, shadow=False)}'
             f'<g transform="{m_left(60, 370, PL + 110)}"><text x="8" y="40" font-family="{MONO}" font-size="16" fill="{PAPER}">ONE THING</text><text x="8" y="62" font-family="{MONO}" font-size="16" fill="{PAPER}">TO DO</text></g></g>')
    for i, (px, py) in enumerate([(300, 340), (520, 150), (330, 60)]):
        sx, sy = iso(px, py, 0)
        g.append(sphere(sx, sy, 7, ACCENT, "ball" if motion else ""))

    # callouts
    calls = [("01", "FLOOR", FW, FD * .55, 0, 110, 40), ("02", "RAILS", 40, 110, 70 + 200, -110, -40),
             ("03", "SIGN", FW, 6, WL + 300, 90, -40), ("04", "COUNTER", 540, 260, CL + 90, 110, -20),
             ("05", "ONE THING TO DO", 60, 335, PL + 110, -90, -30)]
    for c in calls:
        g.append(callout(*c, motion))
    ext = []
    for n, label, x, y, z, dx, dy in calls:
        sx, sy = iso(x, y, z)
        wtext = 14 * (len(label) + 4) + 10
        ext.append((sx + dx + (wtext if dx > 0 else -wtext), sy + dy))
    pts = [iso(0, FD, -22), iso(FW, 0, -22), iso(0, 0, WL + 300), iso(FW, FD, -22)] + (ext if hp.NOTES else [])
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return "".join(g), (min(xs), min(ys), max(xs), max(ys))


MOTION_CSS = """
.a{animation-duration:1.4s;animation-timing-function:cubic-bezier(.3,.7,.2,1);animation-fill-mode:both}
.floor{animation-name:fade;animation-duration:.8s}
.wall{animation-name:settle;animation-delay:1.0s}
.rail1{animation-name:settle;animation-delay:1.6s}.rail2{animation-name:settle;animation-delay:2.0s}
.counter{animation-name:settle;animation-delay:2.4s}.plinth{animation-name:settle;animation-delay:2.8s}
.lbl{animation-name:fadeout;animation-duration:.8s;animation-delay:.9s}
.ball{animation-name:bounce;animation-delay:3.6s}
.band{animation:fade 1s both;animation-delay:4.2s}
.ldr{animation:fadeout .8s both;animation-delay:.9s}
@keyframes settle{from{transform:translateY(0)}to{transform:translateY(var(--lift))}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes fadeout{from{opacity:1}to{opacity:0}}
@keyframes bounce{from{transform:translateY(-200px);opacity:0}60%{transform:translateY(0);opacity:1}78%{transform:translateY(-16px)}to{transform:none;opacity:1}}
"""


def page(motion):
    inner, bbox = scene(motion)
    return sheet(inner, bbox, motion, bg=FIELD, fg=INK, accent=ACCENT, title=["A POP-UP,", "IN PARTS"], num="03",
                 small="LAYOUT · FIXTURES · SIGNAGE · ONE THING TO DO", fill=1.1, ax=0.46, ay=0.63, motion_css=MOTION_CSS, page_title="Hitai Studio pop-up")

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
