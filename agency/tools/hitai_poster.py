#!/usr/bin/env python3
"""Hitai Studio poster and motion piece, isometric.

Writes marketing/posters/hitai-fest/poster.html (1080 x 1440) and motion.html
(1080 x 1920); --render adds poster.png, motion.mp4 (6 s) and motion-cover.png.

Everything is drawn on an isometric grid: five colour blocks on a grey base
slab, the stacked name extruded off the green block's front face, the year
numeral off the yellow block's side, the shapes (gear, octagon, three tide
arcs, a bar, a sunburst) lying on the block tops, a real stair on the pink
block, red and grey dots as small spheres. Inspired by a festival book cover
Leo sent in December 2026; nothing copied. The palette is a deliberate
departure from brand/palette.css, so this is a study, not a brand asset.
NAME holds the stacked syllables; the public name is still Leo's call.
"""
import argparse
import math
import random
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "marketing" / "posters" / "hitai-fest"

NAME = ("HI", "TAI", "STU", "DIO")   # Hitai Studio, stacked in syllables
GREEN, BLUE, PINK, YELLOW, GREY = "#27d97a", "#0b4bd8", "#ff63c9", "#ffe500", "#d9d9d9"
INK, RED, BG, GRID = "#111111", "#C4161C", "#111111", "#262626"
NUM, CAP = INK, INK          # numeral and caption ink
PALETTES = {
    "study": dict(GREEN="#27d97a", BLUE="#0b4bd8", PINK="#ff63c9", YELLOW="#ffe500", GREY="#d9d9d9",
                  INK="#111111", RED="#C4161C", BG="#111111", GRID="#262626", NUM="#111111", CAP="#111111"),
    # the studio's own palette (brand/palette.css): paper tower, ink field, muted, accent, field
    "studio": dict(GREEN="#f4efe6", BLUE="#141414", PINK="#7a756d", YELLOW="#d8321f", GREY="#e4ddd0",
                   INK="#141414", RED="#d8321f", BG="#e4ddd0", GRID="#d6cfc1", NUM="#f4efe6", CAP="#141414"),
}
SUFFIX = ""


def apply_palette(name):
    """Switch the module colours; tools that import this one call it too."""
    global SUFFIX
    globals().update(PALETTES[name])
    SUFFIX = "" if name == "study" else f"-{name}"

CX, CY = 0.8660254, 0.5           # cos 30, sin 30
SCALE = 0.78


def iso(x, y, z=0):
    return ((x - y) * CX, (x + y) * CY - z)


def shade(hex_, f):
    """Multiply towards black for f < 1, mix towards white for f > 1."""
    r, g, b = (int(hex_[i:i + 2], 16) for i in (1, 3, 5))
    if f > 1:
        t = min(1.0, f - 1)
        return "#%02x%02x%02x" % tuple(round(c + (255 - c) * t) for c in (r, g, b))
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(c * f))) for c in (r, g, b))


def poly(points, fill, cls=""):
    pts = " ".join(f"{px:.1f},{py:.1f}" for px, py in points)
    c = f' class="{cls}"' if cls else ""
    return f'<polygon{c} points="{pts}" fill="{fill}"/>'


def box(x, y, z, w, d, h, colour, shadow=True, edge=True):
    """Three visible faces: top, front-left (at y+d), front-right (at x+w)."""
    top = [iso(x, y, z + h), iso(x + w, y, z + h), iso(x + w, y + d, z + h), iso(x, y + d, z + h)]
    left = [iso(x, y + d, z + h), iso(x + w, y + d, z + h), iso(x + w, y + d, z), iso(x, y + d, z)]
    right = [iso(x + w, y, z + h), iso(x + w, y + d, z + h), iso(x + w, y + d, z), iso(x + w, y, z)]
    ao = 16
    shadow_on = shadow
    shadow = (poly([iso(x, y + d, z), iso(x + w, y + d, z), iso(x + w + ao, y + d + ao, z), iso(x, y + d + ao, z)], "rgba(0,0,0,.22)")
              + poly([iso(x + w, y, z), iso(x + w, y + d, z), iso(x + w + ao, y + d + ao, z), iso(x + w + ao, y, z)], "rgba(0,0,0,.22)"))
    ex0, ex1 = iso(x + w, y + d, z + h), iso(x + w, y + d, z)
    edge_line = f'<line x1="{ex0[0]:.1f}" y1="{ex0[1]:.1f}" x2="{ex1[0]:.1f}" y2="{ex1[1]:.1f}" stroke="{shade(colour, 1.18)}" stroke-width="2.5"/>'
    return (shadow if shadow_on else "") + poly(left, shade(colour, 0.80)) + poly(right, shade(colour, 0.62)) + poly(top, colour) + (edge_line if edge else "")


def m_top(x, y, z):
    ox, oy = iso(x, y, z)
    return f"matrix({CX:.4f},{CY},{-CX:.4f},{CY},{ox:.1f},{oy:.1f})"


def m_left(x, y, z):     # face at plane y, reading along +x, v down
    ox, oy = iso(x, y, z)
    return f"matrix({CX:.4f},{CY},0,1,{ox:.1f},{oy:.1f})"


def m_right(x, y, z):    # face at plane x, reading along -y (right-up), v down
    ox, oy = iso(x, y, z)
    return f"matrix({CX:.4f},{-CY},0,1,{ox:.1f},{oy:.1f})"


def extruded_text(lines, matrix, normal, size, step, colour, dark, depth=10, cls_prefix="", x0=0, y0=0, weight="'Archivo Black',Archivo,sans-serif"):
    """Text on a face, extruded `depth` copies along `normal` (screen direction)."""
    out = []
    for i, (text, base_y) in enumerate(lines):
        cls = f' class="a {cls_prefix}{i + 1}"' if cls_prefix else ""
        copies = []
        for k in range(depth + 1):
            fill = colour if k == depth else dark
            dx, dy = normal[0] * step * k, normal[1] * step * k
            copies.append(f'<text x="{x0 + 0:.1f}" y="{base_y}" transform="translate({dx:.2f},{dy:.2f})" '
                          f'font-family="{weight}" font-size="{size}" fill="{fill}">{text}</text>')
        out.append(f'<g{cls}>{"".join(copies)}</g>')
    return f'<g transform="{matrix}">{"".join(out)}</g>'


def flat(shape, matrix, lift, cls=""):
    """A flat shape on a top face: dark copy under, lit copy raised by `lift`."""
    c = f' class="a {cls}"' if cls else ""
    return (f'<g{c}><g transform="{matrix}">{shape("dark")}</g>'
            f'<g transform="translate(0,{-lift})"><g transform="{matrix}">{shape("lit")}</g></g></g>')


def star(cx, cy, r_out, r_in, n, fill, cls=""):
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return poly(pts, fill, cls)


def ngon(cx, cy, r, n, fill, rot=0.0):
    return poly([(cx + r * math.cos(rot + 2 * math.pi * i / n), cy + r * math.sin(rot + 2 * math.pi * i / n)) for i in range(n)], fill)


def sphere(sx, sy, r, colour, cls=""):
    c = f' class="a {cls}"' if cls else ""
    return (f'<g{c}><ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="{r}" ry="{r / 2:.1f}" fill="rgba(0,0,0,.35)"/>'
            f'<circle cx="{sx:.1f}" cy="{sy - r - 2:.1f}" r="{r}" fill="{colour}"/>'
            f'<circle cx="{sx - r * .35:.1f}" cy="{sy - r - 2 - r * .35:.1f}" r="{r * .3:.1f}" fill="rgba(255,255,255,.45)"/></g>')


def PAPER_OR_INK():
    """Caption ink for the muted cell: paper in the studio palette, ink otherwise."""
    return "#f4efe6" if PINK == "#7a756d" else INK


def scene(motion):
    """Returns (svg inner markup, bbox) in iso screen units."""
    g = []
    a = (lambda cls: f'class="a {cls}"') if motion else (lambda cls: "")

    # base slab
    g.append(f'<g {a("b0")}>{box(-40, -40, -60, 720, 720, 60, GREY)}</g>')

    # green block, name on its front face, caption on its top
    g.append(f'<g {a("b1")}>{box(0, 0, 0, 400, 360, 880, GREEN)}')
    cap = [("EXPERIENTIAL DESIGN", 64), ("& CLOTHING GRAPHICS", 102), ("FOR INDEPENDENT", 140), ("BRANDS", 178)]
    g.append(f'<g transform="{m_top(0, 0, 880)}">' + "".join(
        f'<text x="24" y="{y}" font-family="Archivo,sans-serif" font-weight="600" font-size="31" fill="{INK}">{t}</text>' for t, y in cap) + '</g>')
    rows = [(w, 130 + i * 118) for i, w in enumerate(NAME)]
    g.append(extruded_text(rows, m_left(0, 360, 880), (-CX, CY), 142, 1.6, INK, shade(GREEN, 0.45),
                           cls_prefix="r" if motion else "", x0=22))
    g.append('</g>')

    # blue block with the shape field on top
    g.append(f'<g {a("b2")}>{box(400, 0, 0, 240, 360, 300, BLUE)}')
    top = m_top(400, 0, 300)
    g.append(poly([iso(400, 0, 300), iso(510, 0, 300), iso(510, 360, 300), iso(400, 360, 300)], "rgba(0,0,0,.20)"))
    g.append(f'<g transform="{top}"><rect x="16" y="312" width="208" height="36" fill="{shade(YELLOW, .6)}"/></g>'
             f'<g transform="translate(0,-8)"><g transform="{top}"><rect x="16" y="312" width="208" height="36" fill="{YELLOW}"/></g></g>')
    arcs = [("M 24 190 Q 120 120 216 190", 0.5), ("M 24 246 Q 120 176 216 246", 0.6), ("M 24 302 Q 120 232 216 302", 0.7)]
    for i, (d, _) in enumerate(arcs):
        g.append(flat(lambda m, d=d: f'<path d="{d}" fill="none" stroke="{PINK if m == "lit" else shade(PINK, .55)}" stroke-width="30" stroke-linecap="round"/>',
                      top, 9, f"p{i + 1}" if motion else ""))
    g.append(flat(lambda m: ngon(184, 64, 38, 8, GREY if m == "lit" else shade(GREY, .55), math.pi / 8), top, 8, "p4" if motion else ""))
    gear_shape = lambda m: f'<g transform="translate(70,86)"><g class="spin">{star(0, 0, 54, 42, 14, GREEN if m == "lit" else shade(GREEN, .5))}<circle r="14" fill="{BLUE if m == "lit" else shade(BLUE, .5)}"/></g></g>'
    g.append(flat(gear_shape, top, 10, "p5" if motion else ""))
    rnd = random.Random(7)
    for i in range(10):
        u, v = rnd.randint(30, 210), rnd.randint(130, 330)
        sx, sy = iso(400 + u, v, 300)
        g.append(sphere(sx, sy, 7, RED, f"d{i % 4 + 1}" if motion else ""))
    g.append('</g>')

    # pink block: sunburst, stair, grey dots
    g.append(f'<g {a("b3")}>{box(0, 360, 0, 300, 280, 200, PINK)}')
    ptop = m_top(0, 360, 200)
    g.append(flat(lambda m: star(70, 96, 60, 36, 16, YELLOW if m == "lit" else shade(YELLOW, .55)), ptop, 10, "p6" if motion else ""))
    for i in range(4):
        g.append(f'<g {a(f"s{i + 1}")}>{box(140 + i * 40, 410, 200, 40, 200, (i + 1) * 44, YELLOW)}</g>')
    rnd = random.Random(11)
    for i in range(7):
        u, v = rnd.randint(16, 120), rnd.randint(170, 260)
        sx, sy = iso(u, 360 + v, 200)
        g.append(sphere(sx, sy, 6, GREY, f"d{i % 4 + 1}" if motion else ""))
    g.append(f'<g transform="{m_left(0, 640, 200)}">' + "".join(
        f'<text x="18" y="{y}" font-family="Archivo,sans-serif" font-weight="600" font-size="28" fill="{INK}">{t}</text>'
        for t, y in [("DROP GRAPHICS,", 52), ("CAPSULES", 88), ("& POP-UPS", 124), ("NEW YORK", 160)]).replace(f'fill="{INK}"', f'fill="{PAPER_OR_INK()}"') + '</g></g>')

    # yellow block with the numeral on its right face
    g.append(f'<g {a("b4")}>{box(300, 360, 0, 340, 280, 240, YELLOW)}')
    ytop = m_top(300, 360, 240)
    g.append(flat(lambda m: ngon(250, 70, 30, 8, GREY if m == "lit" else shade(GREY, .55), math.pi / 8), ytop, 7, "p4" if motion else ""))
    rnd = random.Random(5)
    for i in range(6):
        u, v = rnd.randint(40, 300), rnd.randint(120, 250)
        sx, sy = iso(300 + u, 360 + v, 240)
        g.append(sphere(sx, sy, 6, GREY, f"d{i % 4 + 1}" if motion else ""))
    g.append(extruded_text([("26", 224)], m_right(640, 640, 240), (CX, CY), 194, 1.6, NUM, shade(YELLOW, .5),
                           cls_prefix="n" if motion else "", x0=14))
    g.append('</g>')

    # captions on the base slab's front faces
    g.append(f'<g {a("c1")}><g transform="{m_left(-40, 680, 0)}"><text x="24" y="40" font-family="Archivo,sans-serif" font-weight="600" font-size="26" fill="{INK}">DESIGNED BY A MODEL · CLEARED BY A PERSON</text></g>'
             f'<g transform="{m_right(680, 680, 0)}"><text x="24" y="40" font-family="Archivo,sans-serif" font-weight="600" font-size="26" fill="{INK}">NEW YORK · 40.7N 74.0W · 2026</text></g></g>')

    pts = [iso(-40, 680, -60), iso(680, -40, -60), iso(0, 0, 880), iso(680, 680, -60)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return "".join(g), (min(xs), min(ys), max(xs), max(ys))


def grid_lines(w, h):
    out = []
    step = 46
    for k in range(-60, 60):
        x0 = k * step
        out.append(f'<line x1="{x0}" y1="0" x2="{x0 + h / CY * CX * 1.2:.0f}" y2="{h * 1.2:.0f}" stroke="{GRID}" stroke-width="1"/>')
        out.append(f'<line x1="{x0 + w}" y1="0" x2="{x0 + w - h / CY * CX * 1.2:.0f}" y2="{h * 1.2:.0f}" stroke="{GRID}" stroke-width="1"/>')
    return "".join(out)


MOTION_CSS = """
.a{animation-duration:1.2s;animation-timing-function:cubic-bezier(.2,.8,.2,1);animation-fill-mode:both}
.b0{animation-name:rise;animation-delay:.1s}.b1{animation-name:rise;animation-delay:.3s}.b2{animation-name:rise;animation-delay:.55s}
.b3{animation-name:rise;animation-delay:.75s}.b4{animation-name:rise;animation-delay:.95s}
.r1{animation-name:slide;animation-delay:1.3s}.r2{animation-name:slide;animation-delay:1.45s}.r3{animation-name:slide;animation-delay:1.6s}.r4{animation-name:slide;animation-delay:1.75s}
.p1{animation-name:pop;animation-delay:1.7s}.p2{animation-name:pop;animation-delay:1.85s}.p3{animation-name:pop;animation-delay:2s}
.p4{animation-name:pop;animation-delay:2.1s}.p5{animation-name:pop;animation-delay:2.2s}.p6{animation-name:pop;animation-delay:2.3s}
.s1{animation-name:rise;animation-delay:2.2s}.s2{animation-name:rise;animation-delay:2.32s}.s3{animation-name:rise;animation-delay:2.44s}.s4{animation-name:rise;animation-delay:2.56s}
.n1{animation-name:slam;animation-delay:2.5s;animation-duration:.8s}
.d1{animation-name:drop;animation-delay:2.8s}.d2{animation-name:drop;animation-delay:2.95s}.d3{animation-name:drop;animation-delay:3.1s}.d4{animation-name:drop;animation-delay:3.25s}
.c1{animation-name:fade;animation-delay:3.3s}
.spin{animation:spin 6s linear both;transform-origin:0 0}
.scene{animation:settle 6s cubic-bezier(.2,.6,.2,1) both;transform-origin:50% 60%}
.p1,.p2,.p3,.p4,.p5,.p6,.n1{transform-box:fill-box;transform-origin:50% 50%}
.band{animation:fade 1s both;animation-delay:3.6s}
@keyframes rise{from{transform:translateY(240px);opacity:0}30%{opacity:1}to{transform:none;opacity:1}}
@keyframes slide{from{transform:translateY(90px);opacity:0}to{transform:none;opacity:1}}
@keyframes pop{from{transform:scale(0);opacity:0}60%{transform:scale(1.12)}to{transform:none;opacity:1}}
@keyframes slam{from{transform:scale(2.2);opacity:0}to{transform:none;opacity:1}}
@keyframes drop{from{transform:translateY(-160px);opacity:0}60%{transform:translateY(0);opacity:1}78%{transform:translateY(-14px)}to{transform:none;opacity:1}}
@keyframes settle{from{transform:scale(1.06)}to{transform:scale(1)}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes spin{from{transform:rotate(0)}to{transform:rotate(360deg)}}
"""


def page(motion):
    W, H = (1080, 1920) if motion else (1080, 1440)
    inner, (x0, y0, x1, y1) = scene(motion)
    sw, sh = (x1 - x0) * SCALE, (y1 - y0) * SCALE
    top_pad = 190 if motion else 0
    bottom_pad = 190 if motion else 0
    tx = (W - sw) / 2 - x0 * SCALE
    ty = top_pad + (H - top_pad - bottom_pad - sh) / 2 - y0 * SCALE
    bands = ""
    if motion:
        bands = (f'<div class="band top"><span>HITAI STUDIO</span><span>NEW YORK · 2026</span></div>'
                 f'<div class="band bottom"><span>DROP GRAPHICS · CAPSULES · POP-UPS</span><span>DRAFT</span></div>')
    css = MOTION_CSS if motion else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Hitai Studio {'motion' if motion else 'poster'}</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@500;600;700&display=swap');
html,body{{margin:0;background:{BG}}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative}}
svg{{position:absolute;inset:0}}
.band{{position:absolute;left:0;right:0;height:150px;display:flex;align-items:center;justify-content:space-between;padding:0 48px;box-sizing:border-box;font-family:Archivo,sans-serif;font-weight:600;font-size:30px;letter-spacing:.06em;color:{INK}}}
.band.top{{top:0;background:{GREEN}}}.band.bottom{{bottom:0;background:{YELLOW}}}
{css}
</style></head><body>
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<g opacity=".8">{grid_lines(W, H)}</g>
<g class="scene"><g transform="translate({tx:.1f},{ty:.1f}) scale({SCALE})">{inner}</g></g>
</svg>{bands}</body></html>"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--render", action="store_true", help="also render PNG and MP4 (Playwright + ffmpeg)")
    ap.add_argument("--palette", choices=sorted(PALETTES), default="study", help="study (default) or studio; studio writes *-studio files")
    args = ap.parse_args()
    apply_palette(args.palette)
    write_outputs(OUT, page, args.render)


def write_outputs(out, page_fn, render):
    out.mkdir(parents=True, exist_ok=True)
    poster, motion = f"poster{SUFFIX}", f"motion{SUFFIX}"
    (out / f"{poster}.html").write_text(page_fn(False), encoding="utf-8")
    (out / f"{motion}.html").write_text(page_fn(True), encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)}/{poster}.html and {motion}.html")
    if render:
        subprocess.run(["node", str(HERE / "render_asset.js"), str(out / f"{poster}.html"), str(out / f"{poster}.png"), "1080", "1440"], check=True)
        subprocess.run(["node", str(HERE / "render_reel.js"), str(out / f"{motion}.html"), str(out / f"{motion}.mp4"), "6", "30", "1080", "1920"], check=True)
        print(f"rendered {poster}.png, {motion}.mp4, {motion}-cover.png")


if __name__ == "__main__":
    sys.exit(main())
