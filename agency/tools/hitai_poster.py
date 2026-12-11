#!/usr/bin/env python3
"""Hitai Studio poster and motion piece in the festival-identity style (flat colour blocks, stacked black type,
simple shapes, scattered dots). Inspired by the Victionary "Graphic Fest 2" cover Leo sent on 11 Dec 2026;
nothing from it is copied: our words, our shapes (tide arcs, a stair, a stamp sun), our proportions.

    python3 tools/hitai_poster.py            # HTML only
    python3 tools/hitai_poster.py --render   # + poster.png (2160 x 2880), motion.mp4 (6 s, 1080 x 1920) and its cover

Output: marketing/posters/hitai-fest/. The palette here is a departure from brand/palette.css on purpose (a poster
for the studio in a fair voice); the red is the studio accent family. Draft: the public name (Hitai Studio or
High Tide Studios) is still Leo's call, so the word is set from NAME below and the file regenerates.
"""
import os
import random
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.path.join(ROOT, "marketing", "posters", "hitai-fest")
NAME = ("HI", "TAI", "STU", "DIO")           # Hitai Studio, stacked in syllables; public name still Leo's call
GREEN, BLUE, PINK, YELLOW, GREY, INK, RED = "#27d97a", "#0b4bd8", "#ff63c9", "#ffe500", "#d9d9d9", "#111111", "#C4161C"
W, H = 1080, 1440                            # the poster grid, 3:4


def dots(n, w, h, colour, seed, r=9, top=0):
    rnd = random.Random(seed)
    return "".join(f'<circle cx="{rnd.randint(20, w - 20)}" cy="{rnd.randint(top + 20, h - 20)}" r="{r}" fill="{colour}"/>' for _ in range(n))


def sun(cx, cy, r, colour, teeth=16, cls=""):
    import math
    pts = []
    for i in range(teeth * 2):
        a = math.pi * i / teeth
        rr = r if i % 2 == 0 else r * 0.72
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon class="{cls}" points="{" ".join(pts)}" fill="{colour}"/>'


def octagon(cx, cy, r, colour, cls=""):
    import math
    pts = [f"{cx + r * math.cos(math.pi / 8 + i * math.pi / 4):.1f},{cy + r * math.sin(math.pi / 8 + i * math.pi / 4):.1f}" for i in range(8)]
    return f'<polygon class="{cls}" points="{" ".join(pts)}" fill="{colour}"/>'


def css(motion):
    anim = """
.w1{animation:rise 6s both} .w2{animation:rise 6s .25s both} .w3{animation:rise 6s .5s both}
.bar{animation:bar 6s both} .oct{animation:spin 6s both} .gear{animation:spin-back 6s both}
.stair{animation:stair 6s both} .burst{animation:pop 6s both}
.row{animation:slam 6s both} .row:nth-child(2){animation-delay:.12s} .row:nth-child(3){animation-delay:.24s} .row:nth-child(4){animation-delay:.36s}
.num{animation:drop 6s both} .dot{animation:blink 6s both} .cap{animation:fade 6s both}
@keyframes rise{0%,12%{transform:translateY(420px);opacity:0}30%,100%{transform:none;opacity:1}}
@keyframes bar{0%,20%{transform:rotate(-14deg) translateX(-900px)}42%,100%{transform:rotate(-14deg) translateX(0)}}
@keyframes spin{0%,10%{transform:rotate(-120deg) scale(.2);opacity:0}32%,100%{transform:none;opacity:1}}
@keyframes spin-back{0%,16%{transform:rotate(120deg) scale(.2);opacity:0}38%,100%{transform:none;opacity:1}}
@keyframes stair{0%,25%{transform:translate(-400px,400px)}48%,100%{transform:none}}
@keyframes pop{0%,30%{transform:scale(0)}40%{transform:scale(1.15)}48%,100%{transform:scale(1)}}
@keyframes slam{0%,6%{transform:translateX(-110%)}22%,100%{transform:none}}
@keyframes drop{0%,40%{transform:translateY(-120%)}55%{transform:translateY(6%)}62%,100%{transform:none}}
@keyframes blink{0%,50%{opacity:0}58%,100%{opacity:1}}
@keyframes fade{0%,45%{opacity:0}60%,100%{opacity:1}}
""" if motion else ""
    return f"""
@import url('https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@500;700&display=swap');
*{{box-sizing:border-box;margin:0}}
html,body{{background:{INK};overflow:hidden}}
.poster{{position:relative;width:{W}px;height:{H}px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:5fr 2fr 1fr 2fr;overflow:hidden;font-family:Archivo,Helvetica,Arial,sans-serif;color:{INK}}}
.cell{{position:relative;overflow:hidden}}
.name{{background:{GREEN};grid-row:1/3;padding:26px 0 0 18px;display:flex;flex-direction:column;justify-content:flex-start;gap:0}}
.row.wide{{letter-spacing:.22em}}
.row{{font-family:'Archivo Black',Archivo,sans-serif;font-size:214px;line-height:.8;letter-spacing:-.045em;white-space:nowrap;transform-origin:left}}
.row em{{font-style:normal;color:{INK}}}
.shapes{{background:{BLUE};grid-row:1/2}}
.shapes svg{{position:absolute;inset:0;width:100%;height:100%}}
.cap{{font-size:33px;line-height:1.05;font-weight:500;letter-spacing:-.01em}}
.cap.tr{{position:absolute;right:26px;top:24px;text-align:right;max-width:470px}}
.sub{{background:{PINK};grid-row:3/5;padding:22px 18px}}
.sub .blue{{position:absolute;left:0;right:0;bottom:0;height:62%;background:{BLUE}}}
.sub svg{{position:absolute;inset:0;width:100%;height:100%}}
.pub{{background:{GREY};grid-row:2/3;padding:14px 26px;display:flex;align-items:center;justify-content:flex-end;text-align:right}}
.pub .cap{{font-size:40px;line-height:1}}
.numcell{{background:{YELLOW};grid-row:3/5}}
.num{{position:absolute;right:-16px;bottom:-30px;text-align:right;font-family:'Archivo Black',Archivo,sans-serif;font-size:440px;line-height:1;letter-spacing:-.06em;transform-origin:center bottom}}
.bar{{transform-origin:center;transform:rotate(-14deg)}}
{anim}
"""


def poster_html(motion=False, band=False):
    # top-right: tide arcs (three pink waves stacked), grey octagon, green gear, yellow tilted bar, red dots
    shapes = (
        f'{octagon(100, 250, 72, GREY, "oct")}'
        f'{sun(440, 270, 104, GREEN, 18, "gear")}'
        f'<path class="w1" d="M30 640 C 170 520, 330 520, 470 640" fill="none" stroke="{PINK}" stroke-width="62" stroke-linecap="round"/>'
        f'<path class="w2" d="M70 520 C 200 410, 340 410, 470 520" fill="none" stroke="{PINK}" stroke-width="62" stroke-linecap="round"/>'
        f'<path class="w3" d="M150 410 C 250 330, 360 330, 460 410" fill="none" stroke="{PINK}" stroke-width="62" stroke-linecap="round"/>'
        f'<rect class="bar" x="40" y="720" width="500" height="110" fill="{YELLOW}"/>'
        f'<path d="M-20 880 C 160 700, 360 700, 560 870" fill="none" stroke="{GREEN}" stroke-width="12"/>'
        f'<g class="dot">{dots(12, 540, 720, RED, 7, top=150)}</g>'
    )
    sub = (
        f'<polygon class="stair" points="0,470 90,470 90,400 180,400 180,330 270,330 270,260 360,260 360,560 0,560" fill="{YELLOW}"/>'
        f'{sun(410, 150, 120, YELLOW, 20, "burst")}'
        f'<g class="dot">{dots(9, 540, 560, GREY, 11, 10)}</g>'
    )
    rows = "".join(f'<div class="row{" wide" if len(r) < 3 else ""}">{r}</div>' for r in NAME)
    grid = (f'<div class="poster">'
            f'<div class="cell name">{rows}</div>'
            f'<div class="cell shapes"><svg viewBox="0 0 540 880" preserveAspectRatio="none">{shapes}</svg>'
            f'<div class="cap tr">EXPERIENTIAL DESIGN &amp; CLOTHING GRAPHICS FOR INDEPENDENT BRANDS</div></div>'
            f'<div class="cell pub"><div class="cap">DESIGNED BY A MODEL<br>CLEARED BY A PERSON<br>NEW YORK · 40.7N 74.0W</div></div>'
            f'<div class="cell sub"><div class="blue"></div><svg viewBox="0 0 540 560" preserveAspectRatio="none">{sub}</svg>'
            f'<div class="cap" style="position:relative;max-width:300px">DROP GRAPHICS,<br>CAPSULES<br>&amp; POP-UPS<br>NEW YORK</div></div>'
            f'<div class="cell numcell"><div class="num">26</div></div>'
            f'</div>')
    if band:  # 1080 x 1920: the poster grid between two bands
        grid = (f'<div style="width:1080px;height:1920px;background:{INK};display:flex;flex-direction:column">'
                f'<div class="cap" style="height:240px;background:{GREEN};color:{INK};display:flex;align-items:center;justify-content:space-between;padding:0 40px;font-size:30px">'
                f'<span>HITAI STUDIO</span><span>NEW YORK · 2026</span></div>{grid}'
                f'<div class="cap" style="height:240px;background:{YELLOW};display:flex;align-items:center;justify-content:space-between;padding:0 40px;font-size:30px">'
                f'<span>DROP GRAPHICS · CAPSULES · POP-UPS</span><span>DRAFT</span></div></div>')
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Hitai Studio poster</title>'
            f'<style>{css(motion)}</style></head><body>{grid}</body></html>')


def main():
    os.makedirs(OUT, exist_ok=True)
    files = {"poster.html": poster_html(), "motion.html": poster_html(motion=True, band=True)}
    for name, html in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote", os.path.relpath(os.path.join(OUT, name), ROOT))
    if "--render" in sys.argv:
        subprocess.run(["node", os.path.join(HERE, "render_asset.js"), os.path.join(OUT, "poster.html"), os.path.join(OUT, "poster.png"), str(W), str(H)], check=True, stdout=subprocess.DEVNULL)
        subprocess.run(["node", os.path.join(HERE, "render_reel.js"), os.path.join(OUT, "motion.html"), os.path.join(OUT, "motion.mp4"), "6", "30", "1080", "1920"], check=True, stdout=subprocess.DEVNULL)
        print("rendered poster.png, motion.mp4, motion-cover.png")


if __name__ == "__main__":
    main()
