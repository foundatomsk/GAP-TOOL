#!/usr/bin/env python3
"""Hitai Studio poster 7: the studio, cut open (isometric room cutaway).

Writes marketing/posters/hitai-room/poster.html (1080 x 1440) and
motion.html (1080 x 1920); --render adds poster.png, motion.mp4 (6 s) and
motion-cover.png.

Two walls and a floor, cut open: the desk with two screens, the print table
with a tee on it, a scaffold rail with tees, a shelf with boxes, a window,
and the six poster studies pinned on the back wall as small cards. Numbered
callouts, legend in the footer. Studio palette. Reference: isometric room
cutaways and illustrated office plans; nothing copied, and the room is a
drawing, not the studio's floor plan. In motion the walls rise, the
furniture drops in, the posters appear one by one.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hitai_poster as hp  # noqa: E402
from hitai_poster import CX, CY, iso, shade, poly, box, sphere, m_top, m_left, m_right, star  # noqa: E402
from hitai_popup import TEE, callout, rail  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = ROOT / "marketing" / "posters" / "hitai-room"
INK, PAPER, ACCENT, MUTED, FIELD = "#141414", "#f4efe6", "#d8321f", "#7a756d", "#e4ddd0"
WOOD, FLOOR, WALL = "#d8c1a0", "#e9dcc3", "#f4efe6"
MONO = "'IBM Plex Mono',monospace"
SANS = "Archivo,sans-serif"
# the six studies as wall cards: (background, mark colour)
CARDS = [("#27d97a", INK), (PAPER, INK), (PAPER, ACCENT), (PAPER, ACCENT), (PAPER, ACCENT), (PAPER, ACCENT)]


def scene(motion):
    g = []
    a = (lambda cls: f' class="a {cls}"') if motion else (lambda cls: "")
    RW, RD, RH, T = 480, 400, 300, 10
    g.append(f'<g{a("floor")}>{box(0, 0, -14, RW, RD, 14, FLOOR, edge=False)}')
    for k in range(60, RW, 60):
        p0, p1 = iso(k, 0, 0), iso(k, RD, 0)
        g.append(f'<line x1="{p0[0]:.1f}" y1="{p0[1]:.1f}" x2="{p1[0]:.1f}" y2="{p1[1]:.1f}" stroke="{shade(FLOOR, .9)}" stroke-width="1.5"/>')
    g.append('</g>')
    # back wall with the poster cards and a shelf
    g.append(f'<g{a("wall1")}>{box(0, 0, 0, RW, T, RH, WALL, shadow=False)}'
             + poly([iso(0, T, RH), iso(RW, T, RH), iso(RW, T, 0), iso(0, T, 0)], "#efe9df"))
    face = m_left(0, T, RH)
    g.append(f'<g transform="{face}">')
    for i, (bg, mk) in enumerate(CARDS):
        u = 36 + i * 66
        cls = f' class="a card" style="animation-delay:{3.2 + i * .18:.2f}s"' if motion else ""
        g.append(f'<g{cls}><rect x="{u}" y="40" width="54" height="72" fill="{bg}" stroke="{INK}" stroke-width="1"/>'
                 f'<circle cx="{u + 27}" cy="70" r="12" fill="{mk}"/><rect x="{u + 8}" y="94" width="38" height="4" fill="{INK}"/>'
                 f'<circle cx="{u + 27}" cy="40" r="3" fill="{ACCENT}"/></g>')
    g.append(f'<text x="36" y="18" font-family="{MONO}" font-size="12" fill="{MUTED}">SIX STUDIES, DECEMBER 2026 · DRAFTS</text></g>')
    g.append(box(290, T, 170, 160, 36, 8, WOOD, shadow=False))                      # shelf
    for i, c in enumerate([INK, ACCENT, FIELD]):
        g.append(box(300 + i * 50, T + 4, 178, 40, 28, 30 + i * 6, c, shadow=False))
    g.append('</g>')
    # left wall with a window
    g.append(f'<g{a("wall2")}>{box(0, 0, 0, T, RD, RH, WALL, shadow=False)}'
             + poly([iso(T, 0, RH), iso(T, RD, RH), iso(T, RD, 0), iso(T, 0, 0)], FIELD))
    wf = m_right(T, RD, RH)
    g.append(f'<g transform="{wf}"><rect x="200" y="40" width="130" height="140" fill="{FIELD}" stroke="{INK}" stroke-width="3"/>'
             f'<line x1="265" y1="40" x2="265" y2="180" stroke="{INK}" stroke-width="3"/><line x1="200" y1="110" x2="330" y2="110" stroke="{INK}" stroke-width="3"/></g></g>')
    # desk with two screens and a chair
    g.append(f'<g{a("desk")}>{box(50, 50, 0, 230, 90, 72, WOOD)}')
    for i in range(2):
        sx = 70 + i * 110
        g.append(box(sx, 62, 72, 90, 6, 56, INK, shadow=False))
        g.append(f'<g transform="{m_left(sx, 68, 128)}"><rect x="4" y="4" width="82" height="48" fill="{FIELD}"/>'
                 f'<rect x="12" y="14" width="30" height="28" fill="{ACCENT if i == 0 else INK}"/><rect x="50" y="14" width="28" height="4" fill="{INK}"/><rect x="50" y="24" width="22" height="4" fill="{MUTED}"/></g>')
    g.append(f'<g transform="{m_top(50, 50, 72)}"><rect x="150" y="56" width="60" height="22" fill="{FIELD}"/></g>')      # keyboard
    g.append(f'{box(240, 160, 0, 44, 44, 40, INK)}{box(240, 160, 40, 44, 8, 48, INK, shadow=False)}</g>')               # chair
    # print table with a tee on it
    g.append(f'<g{a("table")}>{box(320, 60, 0, 140, 110, 64, FIELD)}'
             f'<g transform="{m_top(320, 60, 64)}"><g transform="translate(18,8) scale(1.5)"><path d="{TEE}" fill="{PAPER}" stroke="{INK}" stroke-width="1"/></g>'
             f'<g transform="translate(70,70)">{star(0, 0, 14, 10, 12, ACCENT)}</g></g></g>')
    # rail with tees
    g.append(f'<g{a("railg")}>{rail(70, 290, 200, 0, False, [INK, ACCENT, FIELD, INK, FIELD], "")}</g>')
    for px, py in [(260, 330), (420, 250), (40, 230)]:
        g.append(sphere(*iso(px, py, 0), 6, ACCENT, "ball" if motion else ""))

    calls = [("01", "THE WALL", 240, T, RH - 60, 60, -110), ("02", "DESK", 280, 95, 72, 110, 40),
             ("03", "PRINT TABLE", 460, 115, 64, 80, -10), ("04", "RAIL", 170, 300, 200, -120, 70),
             ("05", "SHELF", 450, T + 36, 178, 90, -70), ("06", "WINDOW", T, 250, 220, -70, -60)]
    for c in calls:
        g.append(callout(*c, motion))
    ext = []
    for n, label, x, y, z, dx, dy in calls:
        px, py = iso(x, y, z)
        wtext = 14 * (len(label) + 4) + 10
        ext.append((px + dx + (wtext if dx > 0 else -wtext), py + dy))
    pts = [iso(0, RD, -14), iso(RW, 0, -14), iso(0, 0, RH), iso(RW, RD, -14)] + ext
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return "".join(g), (min(xs), min(ys), max(xs), max(ys))


MOTION_CSS = """
.a{animation-duration:1s;animation-timing-function:cubic-bezier(.2,.8,.2,1);animation-fill-mode:both}
.floor{animation-name:fade;animation-duration:.6s}
.wall1{animation-name:rise;animation-delay:.5s}.wall2{animation-name:rise;animation-delay:.8s}
.desk{animation-name:dropin;animation-delay:1.5s}.table{animation-name:dropin;animation-delay:1.9s}.railg{animation-name:dropin;animation-delay:2.3s}
.card{animation-name:fade;animation-duration:.4s}
.ball{animation-name:bounce;animation-delay:4.4s}
.lbl{animation-name:fade;animation-delay:4.8s}
.band{animation:fade 1s both;animation-delay:5s}
@keyframes rise{from{transform:translateY(200px);opacity:0}40%{opacity:1}to{transform:none;opacity:1}}
@keyframes dropin{from{transform:translateY(-260px);opacity:0}30%{opacity:1}75%{transform:translateY(0)}88%{transform:translateY(-8px)}to{transform:none;opacity:1}}
@keyframes bounce{from{transform:translateY(-200px);opacity:0}60%{transform:translateY(0);opacity:1}78%{transform:translateY(-14px)}to{transform:none;opacity:1}}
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
    header = (f'<div class="hd" style="top:{pad + 44}px"><div>THE STUDIO,<br>CUT OPEN</div><div class="r">HITAI STUDIO<br>NEW YORK · 2026</div></div>'
              f'<div class="ft" style="bottom:{pad + 40}px"><span>01 THE WALL, SIX STUDIES &nbsp; 02 DESK &nbsp; 03 PRINT TABLE &nbsp; 04 RAIL &nbsp; 05 SHELF &nbsp; 06 WINDOW<br>A DRAWING, NOT A FLOOR PLAN · DESIGNED BY A MODEL · CLEARED BY A PERSON</span><span>DRAFT</span></div>')
    bands = ""
    if motion:
        bands = ('<div class="band top"><span>HITAI STUDIO</span><span>THE STUDIO, CUT OPEN</span></div>'
                 '<div class="band bottom"><span>DROP GRAPHICS · CAPSULES · POP-UPS</span><span>DRAFT</span></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>Hitai Studio room {'motion' if motion else 'poster'}</title>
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
