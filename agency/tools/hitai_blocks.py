#!/usr/bin/env python3
"""Hitai Studio poster 2: the name built from isometric blocks.

Writes marketing/posters/hitai-blocks/poster.html (1080 x 1440) and
motion.html (1080 x 1920); --render adds poster.png, motion.mp4 (6 s) and
motion-cover.png.

HITAI stands as five letters of stacked cubes, one colour each, on a paper
ground drawn on an isometric grid; STUDIO lies flat in front as ink tiles.
Red spheres scatter across the ground. In motion the cubes drop in column
by column, the tiles rise, the spheres bounce in. A study in the same
palette as hitai_poster.py; not a brand asset until Leo says otherwise.
"""
import argparse
import random
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hitai_poster import CX, CY, GREEN, BLUE, PINK, YELLOW, GREY, INK, RED, iso, shade, poly, box, sphere, m_top, m_left, m_right  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "marketing" / "posters" / "hitai-blocks"
PAPER, GRID = "#f4efe6", "#e4ddd0"
SCALE = 0.86

FONT = {
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
}
U = 40          # cube size
DEPTH = 56      # standing letter depth along y
WORD = "HITAI"
FLAT = "STUDIO"
COLOURS = [GREEN, BLUE, PINK, YELLOW, GREY]


def standing(word, y0, motion):
    """Cubes for a standing word. Returns (markup, total width in cells)."""
    out, x = [], 0
    cells = []
    for li, ch in enumerate(word):
        rows = FONT[ch]
        w = len(rows[0])
        for r, row in enumerate(rows):
            for c, bit in enumerate(row):
                if bit == "#":
                    cells.append((x + c, len(rows) - 1 - r, COLOURS[li % len(COLOURS)]))
        x += w + 1
    cells.sort(key=lambda t: (t[0], t[1]))      # painter's order: left to right, bottom to top
    for cx, cz, colour in cells:
        delay = f' style="animation-delay:{0.3 + cx * 0.045 + (6 - cz) * 0.05:.2f}s"' if motion else ""
        cls = ' class="a cube"' if motion else ""
        out.append(f'<g{cls}{delay}>{box(cx * U, y0, cz * U, U, DEPTH, U, colour, shadow=(cz == 0))}</g>')
    return "".join(out), x - 1


def flat_word(word, x0, y0, motion):
    """Thin ink tiles lying on the ground, letters read along +x."""
    out, x = [], 0
    tiles = []
    for ch in word:
        rows = FONT[ch]
        w = len(rows[0])
        for r, row in enumerate(rows):
            for c, bit in enumerate(row):
                if bit == "#":
                    tiles.append((x + c, r))
        x += w + 1
    tiles.sort(key=lambda t: (t[0] + t[1]))
    t_u = 26
    for tx, ty in tiles:
        delay = f' style="animation-delay:{2.2 + tx * 0.03 + ty * 0.04:.2f}s"' if motion else ""
        cls = ' class="a tile"' if motion else ""
        out.append(f'<g{cls}{delay}>{box(x0 + tx * t_u, y0 + ty * t_u, 0, t_u - 3, t_u - 3, 10, INK)}</g>')
    return "".join(out), (x - 1) * t_u, len(FONT[word[0]]) * t_u


def scene(motion):
    g = []
    a = (lambda cls: f' class="a {cls}"') if motion else (lambda cls: "")
    word_w_cells = sum(len(FONT[c][0]) + 1 for c in WORD) - 1
    W_ISO = word_w_cells * U                      # 29 cells
    # ground slab
    gx0, gy0, gw, gd = -40, -60, W_ISO + 80, 450
    g.append(f'<g{a("ground")}>{box(gx0, gy0, -46, gw, gd, 46, "#e9e3d8")}</g>')
    # faint iso grid on the ground top
    lines = []
    for k in range(0, gw + 1, U):
        p0, p1 = iso(gx0 + k, gy0, 0), iso(gx0 + k, gy0 + gd, 0)
        lines.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}"/>')
    for k in range(0, gd + 1, U):
        p0, p1 = iso(gx0, gy0 + k, 0), iso(gx0 + gw, gy0 + k, 0)
        lines.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}"/>')
    g.append(f'<g stroke="{GRID}" stroke-width="1">{"".join(lines)}</g>')
    # caption on the ground, behind the letters (top-left of the slab)
    # standing word
    word_markup, _ = standing(WORD, 0, motion)
    g.append(word_markup)
    # flat word in front
    fw, fw_w, fw_d = flat_word(FLAT, 0, DEPTH + 90, motion)
    g.append(fw)
    # spheres on the ground
    rnd = random.Random(3)
    for i in range(16):
        sx, sy = iso(rnd.randint(gx0 + 20, gx0 + gw - 20), rnd.choice([rnd.randint(gy0 + 16, -14), rnd.randint(DEPTH + 8, DEPTH + 76), rnd.randint(DEPTH + 290, gy0 + gd - 16)]), 0)
        g.append(sphere(sx, sy, 8, RED, f"d{i % 4 + 1}" if motion else ""))
    # ground front-face captions
    g.append(f'<g{a("cap")}><g transform="{m_left(gx0, gy0 + gd, 0)}"><text x="20" y="31" font-family="Archivo,sans-serif" font-weight="600" font-size="22" fill="{INK}">EXPERIENTIAL DESIGN &amp; CLOTHING GRAPHICS FOR INDEPENDENT BRANDS</text></g>'
             f'<g transform="{m_right(gx0 + gw, gy0 + gd, 0)}"><text x="20" y="20" font-family="Archivo,sans-serif" font-weight="600" font-size="17" fill="{INK}">DESIGNED BY A MODEL</text><text x="20" y="40" font-family="Archivo,sans-serif" font-weight="600" font-size="17" fill="{INK}">CLEARED BY A PERSON</text></g></g>')
    pts = [iso(gx0, gy0 + gd, -46), iso(gx0 + gw, gy0, -46), iso(0, 0, 7 * U), iso(gx0 + gw, gy0 + gd, -46)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return "".join(g), (min(xs), min(ys), max(xs), max(ys))


MOTION_CSS = """
.a{animation-duration:.9s;animation-timing-function:cubic-bezier(.2,.8,.2,1);animation-fill-mode:both}
.ground{animation-name:fade;animation-delay:0s}
.cube{animation-name:dropin}
.tile{animation-name:rise;animation-duration:.7s}
.d1{animation-name:bounce;animation-delay:3.4s}.d2{animation-name:bounce;animation-delay:3.55s}.d3{animation-name:bounce;animation-delay:3.7s}.d4{animation-name:bounce;animation-delay:3.85s}
.cap{animation-name:fade;animation-delay:3.9s}
.band{animation:fade 1s both;animation-delay:4.2s}
.scene{animation:settle 6s cubic-bezier(.2,.6,.2,1) both;transform-origin:50% 55%}
@keyframes dropin{from{transform:translateY(-420px);opacity:0}25%{opacity:1}70%{transform:translateY(0)}84%{transform:translateY(-10px)}to{transform:none;opacity:1}}
@keyframes rise{from{transform:translateY(120px);opacity:0}40%{opacity:1}to{transform:none;opacity:1}}
@keyframes bounce{from{transform:translateY(-200px);opacity:0}60%{transform:translateY(0);opacity:1}78%{transform:translateY(-16px)}to{transform:none;opacity:1}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes settle{from{transform:scale(1.05)}to{transform:scale(1)}}
"""


def page(motion):
    W, H = (1080, 1920) if motion else (1080, 1440)
    inner, (x0, y0, x1, y1) = scene(motion)
    sw, sh = (x1 - x0) * SCALE, (y1 - y0) * SCALE
    pad = 190 if motion else 0
    tx = (W - sw) / 2 - x0 * SCALE
    ty = pad + 150 + (H - 2 * pad - 150 - 90 - sh) / 2 - y0 * SCALE
    header = (f'<div class="hd" style="top:{pad + 44}px"><div>HITAI STUDIO<br>NEW YORK · 2026</div><div class="r">DROP GRAPHICS<br>CAPSULES<br>POP-UPS</div></div>'
              f'<div class="ft" style="bottom:{pad + 40}px"><span>40.7N 74.0W</span><span>DRAFT · NOT A BRAND ASSET</span></div>')
    bands = ""
    if motion:
        bands = ('<div class="band top"><span>HITAI STUDIO</span><span>NEW YORK · 2026</span></div>'
                 '<div class="band bottom"><span>DROP GRAPHICS · CAPSULES · POP-UPS</span><span>DRAFT</span></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Hitai Studio blocks {'motion' if motion else 'poster'}</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@500;600;700&display=swap');
html,body{{margin:0;background:{PAPER}}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative}}
svg{{position:absolute;inset:0}}
.band{{position:absolute;left:0;right:0;height:150px;display:flex;align-items:center;justify-content:space-between;padding:0 48px;box-sizing:border-box;font-family:Archivo,sans-serif;font-weight:600;font-size:30px;letter-spacing:.06em;color:{PAPER};background:{INK}}}
.band.top{{top:0}}.band.bottom{{bottom:0;color:{INK};background:{YELLOW}}}
.hd,.ft{{position:absolute;left:48px;right:48px;display:flex;justify-content:space-between;font-family:Archivo,sans-serif;font-weight:700;color:{INK};letter-spacing:.02em}}
.hd{{font-size:40px;line-height:1.08}}.hd .r{{text-align:right;font-weight:600;font-size:26px;line-height:1.2;padding-top:6px}}
.ft{{font-size:20px;font-weight:600;letter-spacing:.08em}}
{'.hd{display:none}' if motion else ''}
{MOTION_CSS if motion else ""}
</style></head><body>
<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
<g class="scene"><g transform="translate({tx:.1f},{ty:.1f}) scale({SCALE})">{inner}</g></g>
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
