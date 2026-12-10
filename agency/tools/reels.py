#!/usr/bin/env python3
"""Reels: short CSS-animated clips rendered to MP4 with tools/render_reel.js.

    python3 tools/reels.py            # write the HTML sources
    python3 tools/reels.py --render   # also render MP4 + 1080 x 1920 cover and write queue files

Ten reels (the four below, then one typeface, six pieces, contrast, three photos, one window, alt text), six seconds each, 1080 x 1920, silent (Leo adds sound in the
app if he wants it; the API publishes the file as is):

  freeport  "The stamp lands"   the declaration form fills in, the stamp drops,
                                the date appears                              brands/freeport/assets/reels/
  studio    "Drag the space"    two boxes, the Gap Tool moves the gap, then widens it   marketing/instagram/assets/
  freeport  "The ledger"        six declared objects fill a ledger with their coordinates
  studio    "One edge"          centred lines snap to a left edge against a red rule

Every animation is plain CSS with `both` fill, so the renderer can seek it
frame by frame. Queue files are drafts; nothing is published.
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeport_artwork as fa  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = fa.ROOT
QUEUE = os.path.join(ROOT, "marketing", "instagram", "queue")
W, H = 1080, 1920

FP_FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;900'
            '&family=IBM+Plex+Mono:wght@400;500&display=swap">')


def label_stamp_lands():
    rows = [("Port", "New York, NY"), ("Carrier", "Freeport · High Tide Studios"), ("Declarant", "A model"),
            ("Cleared by", "A person"), ("Date", "11 Feb 2027")]
    row_html = "".join(
        f'<div class="r" style="animation-delay:{0.3 + i * 0.35:.2f}s"><div>{k}</div><div>{v}</div></div>' for i, (k, v) in enumerate(rows))
    return f"""<!doctype html><html><head><meta charset="utf-8">{FP_FONTS}<style>
:root{{--ink:#161616;--paper:#F2F1EC;--mute:#5E5E58;--field:#E7E6DF;--red:#C4161C;
--display:Archivo,Inter,'Helvetica Neue',Arial,sans-serif;--mono:'IBM Plex Mono',Menlo,Consolas,monospace}}
html,body{{margin:0;width:{W}px;height:{H}px;background:var(--paper);color:var(--ink);overflow:hidden}}
.post{{position:relative;width:{W}px;height:{H}px;padding:110px 90px;box-sizing:border-box}}
.eyebrow{{font:500 24px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--mute);display:flex;justify-content:space-between}}
.name{{margin-top:60px;font:900 150px/.9 var(--display);letter-spacing:-.04em;color:var(--red);animation:fade 6s both}}
.sub{{font:500 28px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--red);margin-top:18px;animation:fade 6s both}}
.form{{margin-top:70px;border:3px solid var(--ink);font:400 30px/1.3 var(--mono)}}
.r{{display:grid;grid-template-columns:320px 1fr;border-bottom:3px solid var(--ink);animation:row 6s both}}
.r:last-child{{border-bottom:0}}
.r div{{padding:24px 26px}}
.r div:first-child{{border-right:3px solid var(--ink);background:var(--field);color:var(--mute);text-transform:uppercase;letter-spacing:.1em;font-size:22px}}
.stamp{{position:absolute;left:150px;top:1150px;width:780px;height:300px;border:12px solid var(--red);border-radius:22px;outline:5px solid var(--red);outline-offset:10px;
color:var(--red);text-align:center;box-sizing:border-box;padding-top:28px;animation:land 6s both;transform-origin:50% 50%}}
.stamp .t{{font:500 30px/1 var(--mono);letter-spacing:.2em}}
.stamp .b{{font:900 130px/1 var(--display);letter-spacing:-.02em;margin-top:14px}}
.stamp .d{{font:500 30px/1 var(--mono);letter-spacing:.2em;margin-top:14px}}
.ask{{position:absolute;left:90px;right:90px;top:1560px;font:700 54px/1.1 var(--display);animation:late 6s both}}
.ask span{{display:block;font:500 26px/1.3 var(--mono);color:var(--mute);margin-top:18px;text-transform:uppercase;letter-spacing:.12em}}
.foot{{position:absolute;left:90px;right:90px;bottom:90px;display:flex;justify-content:space-between;font:500 20px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
@keyframes fade{{0%{{opacity:0}}6%{{opacity:0}}14%{{opacity:1}}100%{{opacity:1}}}}
@keyframes row{{0%{{opacity:0;transform:translateX(-14px)}}5%{{opacity:1;transform:none}}100%{{opacity:1;transform:none}}}}
@keyframes land{{0%{{opacity:0;transform:rotate(-16deg) scale(1.9)}}48%{{opacity:0;transform:rotate(-16deg) scale(1.9)}}56%{{opacity:1;transform:rotate(-4deg) scale(1)}}58%{{transform:rotate(-4deg) scale(1.03)}}60%{{transform:rotate(-4deg) scale(1)}}100%{{opacity:1;transform:rotate(-4deg) scale(1)}}}}
@keyframes late{{0%{{opacity:0}}70%{{opacity:0}}78%{{opacity:1}}100%{{opacity:1}}}}
</style></head><body><div class="post">
<div class="eyebrow"><span>Freeport · Drop 001</span><span>Form FP-1</span></div>
<div class="name">FREEPORT</div><div class="sub">Customs declaration · Port of Entry</div>
<div class="form">{row_html}</div>
<div class="stamp"><div class="t">FREEPORT · NEW YORK</div><div class="b">CLEARED</div><div class="d">001 · 11 FEB 2027</div></div>
<div class="ask">Thursday 11 February, 11:00.<span>Six pieces · one ink · the list gets the link an hour early</span></div>
<div class="foot"><span>Freeport · New York</span><span>Designed by a model · cleared by a person</span></div>
</div></body></html>"""


def studio_drag_the_space():
    # two boxes, a gap; phase 1 the gap slides right (left box grows, right box shrinks); phase 2 the gap widens
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
:root{{--ink:#141414;--paper:#f4efe6;--accent:#d8321f;--mute:#7a756d;--field:#e4ddd0;
--display:'Helvetica Neue',Helvetica,Arial,sans-serif;--mono:'SF Mono',Menlo,Consolas,monospace}}
html,body{{margin:0;width:{W}px;height:{H}px;background:var(--paper);color:var(--ink);overflow:hidden}}
.post{{position:relative;width:{W}px;height:{H}px;padding:110px 90px;box-sizing:border-box}}
.label{{font:500 24px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
.hook{{margin-top:50px;font:700 104px/.98 var(--display);letter-spacing:-.03em}}
.hook em{{font-style:normal;color:var(--accent)}}
.stage{{position:absolute;left:90px;top:560px;width:900px;height:620px}}
.box{{position:absolute;top:60px;height:500px;background:var(--ink)}}
.a{{left:0;width:380px;animation:a 6s both}}
.b{{left:520px;width:380px;animation:b 6s both}}
.gap{{position:absolute;top:0;height:620px;left:380px;width:140px;background:#f0b7ad;opacity:.75;animation:g 6s both}}
.w{{position:absolute;top:0;left:380px;width:140px;text-align:center;font:500 26px/1 var(--mono);color:var(--accent);padding-top:14px;animation:g 6s both}}
.cursor{{position:absolute;top:290px;left:420px;width:0;height:0;animation:c 6s both}}
.cursor:before{{content:'';position:absolute;left:0;top:0;border-left:30px solid var(--accent);border-top:16px solid transparent;border-bottom:16px solid transparent;transform:rotate(-30deg)}}
.cap{{position:absolute;left:90px;right:90px;top:1260px;font:400 44px/1.35 Georgia,'Times New Roman',serif;animation:cap 6s both}}
.cap b{{display:block;font:500 24px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin-top:30px}}
.step{{position:absolute;left:90px;top:1180px;font:500 24px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--accent)}}
.s1{{animation:s1 6s both}}.s2{{animation:s2 6s both}}
.foot{{position:absolute;left:90px;right:90px;bottom:90px;display:flex;justify-content:space-between;font:500 20px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
.foot b{{color:var(--ink)}}
/* phase 1 (18% to 45%): gap slides +160px, A grows, B shrinks. phase 2 (58% to 85%): gap widens by 120px, both shrink. */
@keyframes a{{0%,18%{{width:380px}}45%,58%{{width:540px}}85%,100%{{width:480px}}}}
@keyframes b{{0%,18%{{left:520px;width:380px}}45%,58%{{left:680px;width:220px}}85%,100%{{left:740px;width:160px}}}}
@keyframes g{{0%,18%{{left:380px;width:140px}}45%,58%{{left:540px;width:140px}}85%,100%{{left:480px;width:260px}}}}
@keyframes c{{0%,10%{{left:420px;opacity:0}}18%{{left:420px;opacity:1}}45%,58%{{left:580px}}85%,100%{{left:640px;opacity:1}}}}
@keyframes s1{{0%,14%{{opacity:0}}18%,52%{{opacity:1}}56%,100%{{opacity:0}}}}
@keyframes s2{{0%,54%{{opacity:0}}58%,100%{{opacity:1}}}}
@keyframes cap{{0%,86%{{opacity:0}}92%,100%{{opacity:1}}}}
</style></head><body><div class="post">
<div class="label">Process · 03 · Gap Tool for Illustrator</div>
<div class="hook">Drag the <em>space</em>, not the boxes.</div>
<div class="stage"><div class="gap"></div><div class="w">gap</div><div class="box a"></div><div class="box b"></div><div class="cursor"></div></div>
<div class="step s1">Drag · the gap slides, the boxes resize</div>
<div class="step s2">Cmd + drag · the gap widens</div>
<div class="cap">InDesign has had this tool for years. Illustrator did not, so we built it.<b>Free when it ships · ask in the comments</b></div>
<div class="foot"><span><b>High Tide Studios</b></span><span>New York</span></div>
</div></body></html>"""


def label_coordinates():
    lines = [("Stud grid", "Billund", "55.7N 9.1E"), ("Thank-you bag", "Bronx", "40.8N 73.9W"),
             ("Wrapper fold", "Shinjuku", "35.7N 139.7E"), ("Danfo stripe", "Lagos", "6.5N 3.4E"),
             ("Cargo manifest", "Rotterdam", "51.9N 4.5E"), ("Customs stamp", "New York", "40.7N 74.0W")]
    rows = "".join(f'<div class="r" style="animation-delay:{0.4 + i * 0.55:.2f}s"><div>{i + 1:02d}</div><div>{a}</div><div>{b}</div><div>{c}</div></div>'
                   for i, (a, b, c) in enumerate(lines))
    return f"""<!doctype html><html><head><meta charset="utf-8">{FP_FONTS}<style>
:root{{--ink:#161616;--paper:#F2F1EC;--mute:#5E5E58;--field:#E7E6DF;--red:#C4161C;
--display:Archivo,Inter,'Helvetica Neue',Arial,sans-serif;--mono:'IBM Plex Mono',Menlo,Consolas,monospace}}
html,body{{margin:0;width:{W}px;height:{H}px;background:var(--paper);color:var(--ink);overflow:hidden}}
.post{{position:relative;width:{W}px;height:{H}px;padding:110px 90px;box-sizing:border-box}}
.eyebrow{{font:500 24px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--mute);display:flex;justify-content:space-between}}
.h{{margin-top:70px;font:900 118px/.92 var(--display);letter-spacing:-.04em;text-transform:uppercase}}
.h span{{color:var(--red)}}
.ledger{{margin-top:70px;border:3px solid var(--ink);font:400 30px/1.2 var(--mono)}}
.r{{display:grid;grid-template-columns:90px 1fr 280px 300px;border-bottom:3px solid var(--ink);animation:row 6s both}}
.r:last-child{{border-bottom:0}}
.r div{{padding:26px 22px;border-right:3px solid var(--ink)}}
.r div:last-child{{border-right:0;color:var(--red)}}
.r div:first-child{{color:var(--mute);background:var(--field)}}
.line{{position:absolute;left:90px;right:90px;top:1500px;font:700 56px/1.1 var(--display);animation:late 6s both}}
.line span{{display:block;font:500 26px/1.3 var(--mono);color:var(--mute);margin-top:18px;text-transform:uppercase;letter-spacing:.12em}}
.foot{{position:absolute;left:90px;right:90px;bottom:90px;display:flex;justify-content:space-between;font:500 20px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
@keyframes row{{0%{{opacity:0;transform:translateY(10px)}}6%{{opacity:1;transform:none}}100%{{opacity:1;transform:none}}}}
@keyframes late{{0%,72%{{opacity:0}}80%,100%{{opacity:1}}}}
</style></head><body><div class="post">
<div class="eyebrow"><span>Freeport · Declaration · Drop 001</span><span>Ledger</span></div>
<div class="h">Goods to <span>declare.</span></div>
<div class="ledger">{rows}</div>
<div class="line">Goods from everywhere, declared in New York.<span>Every reference on the label, with where it came from</span></div>
<div class="foot"><span>Freeport · New York</span><span>Designed by a model · cleared by a person</span></div>
</div></body></html>"""


def studio_one_edge():
    # four centred lines drift, then snap to one left edge as a red rule appears
    items = ["Open daily", "8 to 6", "Est. 2019", "Coffee, bread, the paper"]
    lines = "".join(f'<div class="t" style="animation-delay:{i * 0.08:.2f}s">{t}</div>' for i, t in enumerate(items))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
:root{{--ink:#141414;--paper:#f4efe6;--accent:#d8321f;--mute:#7a756d;--field:#e4ddd0;
--display:'Helvetica Neue',Helvetica,Arial,sans-serif;--mono:'SF Mono',Menlo,Consolas,monospace}}
html,body{{margin:0;width:{W}px;height:{H}px;background:var(--paper);color:var(--ink);overflow:hidden}}
.post{{position:relative;width:{W}px;height:{H}px;padding:110px 90px;box-sizing:border-box}}
.label{{font:500 24px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
.hook{{margin-top:50px;font:700 104px/.98 var(--display);letter-spacing:-.03em}}
.hook em{{font-style:normal;color:var(--accent)}}
.card{{position:absolute;left:90px;top:600px;width:900px;height:620px;background:#fff;border:2px solid var(--field);padding:70px 80px;box-sizing:border-box}}
.rule{{position:absolute;left:80px;top:60px;width:4px;height:500px;background:var(--accent);animation:rule 6s both;transform-origin:top}}
.t{{font:400 52px/1.5 Georgia,'Times New Roman',serif;width:100%;animation:snap 6s both}}
.cap{{position:absolute;left:90px;right:90px;top:1290px;font:400 44px/1.35 Georgia,'Times New Roman',serif;animation:cap 6s both}}
.cap b{{display:block;font:500 24px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin-top:30px}}
.foot{{position:absolute;left:90px;right:90px;bottom:90px;display:flex;justify-content:space-between;font:500 20px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
.foot b{{color:var(--ink)}}
@keyframes snap{{0%,40%{{text-align:center;color:var(--mute);padding-left:0}}52%,100%{{text-align:left;color:var(--ink);padding-left:30px}}}}
@keyframes rule{{0%,46%{{transform:scaleY(0)}}58%,100%{{transform:scaleY(1)}}}}
@keyframes cap{{0%,62%{{opacity:0}}70%,100%{{opacity:1}}}}
</style></head><body><div class="post">
<div class="label">Teach · 06</div>
<div class="hook">Give the eye <em>one edge.</em></div>
<div class="card"><div class="rule"></div>{lines}</div>
<div class="cap">Centred text has nowhere to return to. Set it left, line it up with one other thing, and it reads as designed.<b>One rule a week · for small shops</b></div>
<div class="foot"><span><b>High Tide Studios</b></span><span>New York</span></div>
</div></body></html>"""


def studio_one_typeface():
    # a sign set in two faces (serif headline, sans small print) cross-fades to one family in two weights
    card = lambda cls, h, b: (f'<div class="card {cls}"><div class="h">{h}</div><div class="b">OPEN DAILY 8 TO 6<br>EST. 2019<br>COFFEE, BREAD, THE PAPER</div></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{STUDIO_CSS.format(W=W, H=H)}
.card{{position:absolute;left:90px;top:600px;width:900px;height:620px;background:#fff;border:2px solid var(--field);padding:70px 80px;box-sizing:border-box}}
.card .h{{font-size:96px;line-height:1;letter-spacing:-.02em}}
.card .b{{margin-top:50px;font-size:34px;line-height:1.5;letter-spacing:.06em}}
.two .h{{font:400 96px/1 Georgia,'Times New Roman',serif;font-style:italic}}
.two .b{{font:400 34px/1.5 Arial,sans-serif}}
.one .h{{font:700 96px/1 var(--display)}}
.one .b{{font:400 34px/1.5 var(--display)}}
.two{{animation:out 6s both}} .one{{animation:in 6s both}}
.count{{position:absolute;left:90px;top:1230px;white-space:nowrap;font:500 24px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
.count i{{font-style:normal;color:var(--accent)}}
.count .a{{animation:out 6s both}} .count .z{{animation:in 6s both;position:absolute;left:0;top:0}}
@keyframes out{{0%,40%{{opacity:1}}52%,100%{{opacity:0}}}}
@keyframes in{{0%,40%{{opacity:0}}52%,100%{{opacity:1}}}}
</style></head><body><div class="post">
<div class="label">Teach · 04</div>
<div class="hook">One typeface<br>is <em>enough.</em></div>
{card("two", "Marlow Bakes", "")}{card("one", "Marlow Bakes", "")}
<div class="count"><span class="a">Two faces · <i>two decisions</i></span><span class="z">One family, two weights · <i>one decision</i></span></div>
<div class="cap">Headlines bold, everything else regular. Size and spacing do the rest.<b>One rule a week · for small shops</b></div>
<div class="foot"><span><b>High Tide Studios</b></span><span>New York</span></div>
</div></body></html>"""


def label_six_pieces():
    pieces = [("001-03", "Declaration tee", "001-03-front.png"), ("001-03", "Declaration tee, back", "001-03-back.png"),
              ("001-04", "Stud tee", "001-04-front.png"), ("001-05", "Manifest long sleeve", "001-05-front.png"),
              ("001-06", "Bonded hoodie", "001-06-front.png"), ("001", "Cleared", None)]
    rel = os.path.relpath(os.path.join(ROOT, "brands", "freeport", "assets", "products"), os.path.join(ROOT, "brands", "freeport", "assets", "reels"))
    frames, keys = "", ""
    n = len(pieces)
    for i, (no, name, img) in enumerate(pieces):
        body = (f'<img src="{rel}/{img}">' if img else '<div class="stampbox"><div class="t">FREEPORT · NEW YORK</div><div class="b">CLEARED</div><div class="d">001 · 11 FEB 2027</div></div>')
        frames += f'<div class="f" style="animation-name:k{i}">{body}<div class="cap">{no}<span>{name}</span></div></div>'
        a, b = 100 * i / n, 100 * (i + 1) / n
        on = f"{a:.2f}%,{b - 0.01:.2f}%{{opacity:1}}" if i < n - 1 else f"{a:.2f}%,100%{{opacity:1}}"
        off = f"0%,{a - 0.01:.2f}%{{opacity:0}}" if i > 0 else ""
        tail = f"{b:.2f}%,100%{{opacity:0}}" if i < n - 1 else ""
        keys += f"@keyframes k{i}{{{off}{on}{tail}}}"
    return f"""<!doctype html><html><head><meta charset="utf-8">{FP_FONTS}<style>
:root{{--ink:#161616;--paper:#F2F1EC;--mute:#5E5E58;--red:#C4161C;--display:Archivo,Inter,'Helvetica Neue',Arial,sans-serif;--mono:'IBM Plex Mono',Menlo,Consolas,monospace}}
html,body{{margin:0;width:{W}px;height:{H}px;background:var(--paper);color:var(--ink);overflow:hidden}}
.post{{position:relative;width:{W}px;height:{H}px}}
.eyebrow{{position:absolute;left:90px;right:90px;top:110px;font:500 24px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--mute);display:flex;justify-content:space-between}}
.f{{position:absolute;inset:0;opacity:0;animation:k0 6s step-end both}}
{keys}
.f img{{position:absolute;left:0;top:300px;width:1080px;height:1080px}}
.cap{{position:absolute;left:90px;right:90px;top:1440px;font:900 110px/.95 var(--display);letter-spacing:-.03em;color:var(--red)}}
.cap span{{display:block;font:500 30px/1.3 var(--mono);color:var(--ink);letter-spacing:.1em;text-transform:uppercase;margin-top:20px}}
.stampbox{{position:absolute;left:150px;top:640px;width:780px;height:320px;border:12px solid var(--red);border-radius:22px;outline:5px solid var(--red);outline-offset:10px;color:var(--red);text-align:center;box-sizing:border-box;padding-top:30px;transform:rotate(-4deg)}}
.stampbox .t{{font:500 30px/1 var(--mono);letter-spacing:.2em}}.stampbox .b{{font:900 140px/1 var(--display);margin-top:14px}}.stampbox .d{{font:500 30px/1 var(--mono);letter-spacing:.2em;margin-top:14px}}
.foot{{position:absolute;left:90px;right:90px;bottom:90px;display:flex;justify-content:space-between;font:500 20px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
</style></head><body><div class="post">
<div class="eyebrow"><span>Freeport · Cleared · Drop 001</span><span>Six pieces, six seconds</span></div>
{frames}
<div class="foot"><span>Freeport · New York</span><span>Designed by a model · cleared by a person</span></div>
</div></body></html>"""


STUDIO_CSS = """:root{{--ink:#141414;--paper:#f4efe6;--accent:#d8321f;--mute:#7a756d;--field:#e4ddd0;
--display:'Helvetica Neue',Helvetica,Arial,sans-serif;--mono:'SF Mono',Menlo,Consolas,monospace}}
html,body{{margin:0;width:{W}px;height:{H}px;background:var(--paper);color:var(--ink);overflow:hidden}}
.post{{position:relative;width:{W}px;height:{H}px;padding:110px 90px;box-sizing:border-box}}
.label{{font:500 24px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
.hook{{margin-top:50px;font:700 104px/.98 var(--display);letter-spacing:-.03em}}
.hook em{{font-style:normal;color:var(--accent)}}
.cap{{position:absolute;left:90px;right:90px;top:1290px;font:400 44px/1.35 Georgia,'Times New Roman',serif;animation:cap 6s both}}
.cap b{{display:block;font:500 24px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin-top:30px}}
.foot{{position:absolute;left:90px;right:90px;bottom:90px;display:flex;justify-content:space-between;font:500 20px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
.foot b{{color:var(--ink)}}
@keyframes cap{{0%,70%{{opacity:0}}78%,100%{{opacity:1}}}}"""


def studio_contrast():
    # a shop sign in grey on light grey; the ink darkens and the ground warms, and the sign reads
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{STUDIO_CSS.format(W=W, H=H)}
.sign{{position:absolute;left:90px;top:600px;width:900px;height:600px;display:flex;align-items:center;justify-content:center;text-align:center;
font:700 120px/1 var(--display);letter-spacing:-.02em;animation:ground 6s both}}
.sign span{{animation:ink 6s both;border:14px solid;padding:40px 60px;animation-name:ink}}
.meter{{position:absolute;left:90px;top:1230px;font:500 24px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
.meter i{{font-style:normal;color:var(--accent);animation:ratio 6s step-end both}}
@keyframes ground{{0%,30%{{background:#d9d6cf}}70%,100%{{background:#f4efe6}}}}
@keyframes ink{{0%,30%{{color:#a6a39c;border-color:#a6a39c}}70%,100%{{color:#141414;border-color:#141414}}}}
@keyframes ratio{{0%{{opacity:1}}100%{{opacity:1}}}}
</style></head><body><div class="post">
<div class="label">Teach · 01</div>
<div class="hook">Your sign is fine.<br>The <em>contrast</em> is not.</div>
<div class="sign"><span>OPEN<br>DAILY</span></div>
<div class="meter">Grey on grey reads on a screen. Dark ink on warm paper reads on the street.</div>
<div class="cap">Dark ink on a warm paper tone fixes most signs without touching the logo.<b>One rule a week · for small shops</b></div>
<div class="foot"><span><b>High Tide Studios</b></span><span>New York</span></div>
</div></body></html>"""


def studio_three_photos():
    # three frames arrive one by one: the object alone, the object for scale, the detail
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{STUDIO_CSS.format(W=W, H=H)}
.row{{position:absolute;left:90px;top:620px;width:900px;display:flex;gap:24px}}
.ph{{flex:1;aspect-ratio:3/4;background:#fff;border:2px solid var(--field);position:relative;animation:in 6s both;overflow:hidden}}
.ph .n{{position:absolute;left:16px;top:14px;font:500 22px/1 var(--mono);color:var(--accent)}}
.ph .t{{position:absolute;left:16px;right:16px;bottom:16px;font:500 20px/1.25 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--mute)}}
.cup{{position:absolute;left:50%;top:46%;width:120px;height:140px;margin:-70px 0 0 -60px;background:var(--ink);border-radius:8px 8px 40px 40px}}
.hand{{position:absolute;left:30%;top:60%;width:170px;height:200px;background:var(--field);border-radius:60px 60px 20px 20px;transform:rotate(-20deg)}}
.hand .cup{{left:60%;top:30%;width:90px;height:105px;margin:-52px 0 0 -45px}}
.detail{{position:absolute;left:-40%;top:-30%;width:180%;height:180%;background:var(--ink);border-radius:5% 5% 20% 20%}}
.detail i{{position:absolute;left:52%;top:62%;width:80px;height:6px;background:var(--accent)}}
@keyframes in{{0%{{opacity:0;transform:translateY(20px)}}8%{{opacity:1;transform:none}}100%{{opacity:1;transform:none}}}}
</style></head><body><div class="post">
<div class="label">Teach · 08</div>
<div class="hook">Every product page<br>needs <em>three</em> photos.</div>
<div class="row">
<div class="ph" style="animation-delay:.4s"><div class="n">01</div><div class="cup"></div><div class="t">Alone, on paper, straight on</div></div>
<div class="ph" style="animation-delay:1.8s"><div class="n">02</div><div class="hand"><div class="cup"></div></div><div class="t">In a hand, for scale</div></div>
<div class="ph" style="animation-delay:3.2s"><div class="n">03</div><div class="detail"><i></i></div><div class="t">The detail that costs the money</div></div>
</div>
<div class="cap">Under three, the buyer has a question. Over three is a choice.<b>One rule a week · for small shops</b></div>
<div class="foot"><span><b>High Tide Studios</b></span><span>New York</span></div>
</div></body></html>"""


def studio_one_window():
    # nine product squares lit from nine rooms (orange, blue, green casts) settle to one window: one tone, one shadow
    tiles = "".join(f'<div class="t t{i}"><i></i></div>' for i in range(9))
    casts = ["#e9c9a2", "#c9d6e6", "#cfe0c7", "#e6d2c0", "#d8d8d8", "#c4cfe0", "#e3cbb0", "#d0dccc", "#e0c7c7"]
    tile_css = "".join(f".t{i}{{animation:cast{i} 6s both}}@keyframes cast{i}{{0%,25%{{background:{c}}}70%,100%{{background:#f4efe6}}}}" for i, c in enumerate(casts))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{STUDIO_CSS.format(W=W, H=H)}
.grid{{position:absolute;left:90px;top:540px;width:660px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px}}
.t{{aspect-ratio:1;position:relative;border:2px solid #d9d2c4}}
.t i{{position:absolute;left:30%;top:28%;width:40%;height:44%;background:#141414;border-radius:6px;animation:shadow 6s both}}
{tile_css}
@keyframes shadow{{0%,25%{{box-shadow:18px -12px 0 #0003}}70%,100%{{box-shadow:10px 14px 0 #0002}}}}
.meter{{position:absolute;left:90px;top:1230px;font:500 24px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
.meter i{{font-style:normal;color:var(--accent);animation:ratio 6s step-end both}}
</style></head><body><div class="post">
<div class="label">Teach · 29</div>
<div class="hook">Shoot everything<br>in one <em>window</em>.</div>
<div class="grid">{tiles}</div>
<div class="meter">Nine rooms, nine casts. One window, one shop.</div>
<div class="cap">Same window, same hour, lamps off, one sheet of paper under it all.<b>One rule a week · for small shops</b></div>
<div class="foot"><span><b>High Tide Studios</b></span><span>New York</span></div>
</div></body></html>"""


def studio_alt_text():
    # a line of hashtags fades; a sentence types itself in, as the alt text a reader hears
    sentence = "A red customs stamp on a white tee, chest, printed at actual size."
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{STUDIO_CSS.format(W=W, H=H)}
.card{{position:absolute;left:90px;top:600px;width:900px;height:560px;border:4px solid var(--ink);padding:50px;box-sizing:border-box;background:#fff}}
.tags{{font:500 36px/1.5 var(--mono);color:#a6a39c;animation:tags 6s both}}
.alt{{margin-top:40px;font:400 52px/1.3 Georgia,'Times New Roman',serif;color:var(--ink);white-space:normal;overflow:hidden;max-height:0;animation:alt 6s both}}
.alt::after{{content:"";display:inline-block;width:6px;height:52px;background:var(--accent);vertical-align:-8px;margin-left:6px}}
@keyframes tags{{0%,25%{{opacity:1}}45%,100%{{opacity:.18}}}}
@keyframes alt{{0%,35%{{max-height:0}}85%,100%{{max-height:300px}}}}
.meter{{position:absolute;left:90px;top:1230px;font:500 24px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}}
</style></head><body><div class="post">
<div class="label">Teach · 25</div>
<div class="hook">Alt text is a<br><em>sentence</em>.</div>
<div class="card"><div class="tags">#tee #red #cotton #newyork #drop #streetwear #design</div><div class="alt">{sentence}</div></div>
<div class="meter">Read aloud by a screen reader. Read by search.</div>
<div class="cap">Say what is in the picture, six words or more, no hashtags, no “image of”.<b>One rule a week · for small shops</b></div>
<div class="foot"><span><b>High Tide Studios</b></span><span>New York</span></div>
</div></body></html>"""


REELS = [
    dict(account="freeport", slug="2027-02-06-freeport-bonded-the-stamp-lands", pillar="bonded",
         out_dir=os.path.join(ROOT, "brands", "freeport", "assets", "reels"), name="the-stamp-lands", html=label_stamp_lands,
         alt="A customs form fills in line by line on paper, a red CLEARED stamp lands at a tilt, then the drop date appears.",
         hashtags="#freeport #drop001 #customsdeclaration #oneink #newyork",
         caption="Paperwork, then the stamp.\n\nThe form fills in. The stamp lands. Thursday 11 February, 11:00 New York.\n\nThe list gets the link an hour early; link in bio.",
         note="Silent; Leo may add a sound in the app. Not posted until the name clears."),
    dict(account="studio", slug="2027-02-05-process-drag-the-space", pillar="process",
         out_dir=os.path.join(ROOT, "marketing", "instagram", "assets"), name="2027-02-05-process-drag-the-space", html=studio_drag_the_space,
         alt="Two black boxes with a pink highlighted gap between them. A cursor drags the gap right and the boxes resize, then widens it and both boxes shrink.",
         hashtags="#illustrator #adobeillustrator #indesign #designtools #layout",
         caption="Drag the space, not the boxes.\n\nInDesign has a gap tool. Illustrator did not. Ours moves the gap and resizes the neighbours, or widens it, in one drag.\n\nFree when it ships. Ask in the comments.",
         note="Studio reel 01; the demo is a drawing of the tool, not a screen recording. Replace with a real capture once the plug-in is built."),
    dict(account="freeport", slug="2027-01-30-freeport-declaration-the-ledger", pillar="declaration",
         out_dir=os.path.join(ROOT, "brands", "freeport", "assets", "reels"), name="the-ledger", html=label_coordinates,
         alt="A ledger on paper fills in six lines, each naming an object, a city and its coordinates in red: Billund, the Bronx, Shinjuku, Lagos, Rotterdam, New York.",
         hashtags="#freeport #declaration #coordinates #oneink #newyork",
         caption="Six lines, six ports.\n\nEvery reference on Drop 001, with where it came from and its coordinates. The label at the hem says the same.\n\nThe list is in the bio.",
         note="Silent. Not posted until the name clears."),
    dict(account="studio", slug="2027-02-08-teach-one-edge", pillar="teach",
         out_dir=os.path.join(ROOT, "marketing", "instagram", "assets"), name="2027-02-08-teach-one-edge", html=studio_one_edge,
         alt="Four lines of grey centred text on a white card drift, then snap to the left against a red vertical rule and turn black.",
         hashtags="#smallbusinessdesign #typography #designtips #shoplocal #layout",
         caption="Give the eye one edge.\n\nCentred text has nowhere to return to. Set it left, line it up with one other thing on the page, and it reads as designed.\n\nOne rule a week. Save this one.",
         note="Studio reel 02, the motion version of the 29 Jan teach post."),
    dict(account="freeport", slug="2027-02-13-freeport-cleared-six-pieces", pillar="cleared",
         out_dir=os.path.join(ROOT, "brands", "freeport", "assets", "reels"), name="six-pieces", html=label_six_pieces,
         alt="Five product renders of Drop 001, one per second: the Declaration tee front and back, the Stud tee, the Manifest long sleeve, the Bonded hoodie, then a red CLEARED stamp.",
         hashtags="#freeport #drop001 #cleared #oneink #newyork",
         caption="Six seconds, the whole drop.\n\nDrop 001 is out. One red ink, printed in New York, every reference declared at the hem. What is left is in the bio.",
         note="Renders stand in until sample photography; silent. Not posted until the name clears."),
    dict(account="studio", slug="2027-01-16-teach-contrast-reel", pillar="teach",
         out_dir=os.path.join(ROOT, "marketing", "instagram", "assets"), name="2027-01-16-teach-contrast-reel", html=studio_contrast,
         alt="A shop sign reading Open Daily in grey on light grey slowly turns to dark ink on warm paper and becomes readable.",
         hashtags="#smallbusinessdesign #signage #designtips #shoplocal #contrast",
         caption="Your sign is fine. The contrast is not.\n\nGrey on light grey reads on your screen and vanishes on the street. Dark ink on a warm paper tone fixes most signs without touching the logo.\n\nSend a photo of yours; one line back.",
         note="Studio reel 03, the motion version of the 6 Jan teach post."),
    dict(account="studio", slug="2027-02-26-teach-one-typeface-reel", pillar="teach",
         out_dir=os.path.join(ROOT, "marketing", "instagram", "assets"), name="2027-02-26-teach-one-typeface-reel", html=studio_one_typeface,
         alt="A bakery sign set in an italic serif over small sans print cross-fades to the same words in one bold and regular family; a counter reads two faces, then one family.",
         hashtags="#smallbusinessdesign #typography #designtips #shoplocal #branding",
         caption="One typeface is enough.\n\nPick one family with a bold and a regular. Headlines bold, everything else regular. Size and spacing do the rest. Two faces is a decision you have to get right; one is a decision you make once.\n\nReply with your brand's typeface; one line back on whether it carries.",
         note="Studio reel 05, the motion version of the 13 Jan teach post. Marlow Bakes is the studio's fictional sample bakery."),
    dict(account="studio", slug="2027-02-20-teach-three-photos-reel", pillar="teach",
         out_dir=os.path.join(ROOT, "marketing", "instagram", "assets"), name="2027-02-20-teach-three-photos-reel", html=studio_three_photos,
         alt="Three photo frames appear one after another: a cup alone on paper, the cup in a hand for scale, and a close crop of its detail with a red mark.",
         hashtags="#smallbusinessdesign #productphotography #ecommerce #designtips #shoplocal",
         caption="Every product page needs three photos.\n\nThe object alone on paper, straight on. The object in a hand for scale. The detail that costs the money. Under three, the buyer has a question; over three is a choice.\n\nTag a shop that nails it.",
         note="Studio reel 04, the motion version of the 22 Jan teach post; drawn placeholders, not photos."),
    dict(account="studio", slug="2027-03-19-teach-one-window-reel", pillar="teach",
         out_dir=os.path.join(ROOT, "marketing", "instagram", "assets"), name="2027-03-19-teach-one-window-reel", html=studio_one_window,
         alt="Nine small product squares, each tinted by a different room light with a different shadow, settle to the same warm tone and the same soft shadow under the words Shoot everything in one window.",
         hashtags="#smallbusinessdesign #productphotography #ecommerce #designtips #shoplocal",
         caption="Shoot everything in one window.\n\nSame window, same hour, lamps off, one sheet of paper under it all. Nine photos from one window look like a shop; nine from nine rooms look like a sale.\n\nThe cheapest brand rule there is. Save it.",
         note="Studio reel 06, the motion version of the 10 Mar teach post; drawn squares, not photos."),
    dict(account="studio", slug="2027-03-26-teach-alt-text-reel", pillar="teach",
         out_dir=os.path.join(ROOT, "marketing", "instagram", "assets"), name="2027-03-26-teach-alt-text-reel", html=studio_alt_text,
         alt="A line of hashtags fades to grey while a sentence appears below it on a white card: A red customs stamp on a white tee, chest, printed at actual size.",
         hashtags="#smallbusinessdesign #accessibility #alttext #designtips #shoplocal",
         caption="Alt text is a sentence.\n\nSay what is in the picture for someone who cannot see it: six words or more, no hashtags, no “image of”. Screen readers read it aloud; search reads it too.\n\nPaste yours below and we will rewrite it.",
         note="Studio reel 07, the motion version of the 1 Mar teach post."),
]


def queue_file(r, cover, video):
    path = os.path.join(QUEUE, r["slug"] + ".md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"""---
date: {r['slug'][:10]}
time: 11:00
account: {r['account']}
pillar: {r['pillar']}
format: reel
status: draft
asset: {os.path.relpath(cover, ROOT)}
video: {os.path.relpath(video, ROOT)}
asset_url:
note: {r['note']}
alt: {r['alt']}
hashtags: {r['hashtags']}
---
{r['caption']}
""")
    return path


def main():
    for r in REELS:
        os.makedirs(r["out_dir"], exist_ok=True)
        src = os.path.join(r["out_dir"], r["name"] + ".html")
        with open(src, "w", encoding="utf-8") as f:
            f.write(fa.rename(r["html"]()))
        print("wrote", os.path.relpath(src, ROOT))
        if "--render" not in sys.argv:
            continue
        mp4 = os.path.join(r["out_dir"], r["name"] + ".mp4")
        subprocess.run(["node", os.path.join(HERE, "render_reel.js"), src, mp4, "6", "30"], check=True)
        cover = mp4.replace(".mp4", "-cover.png")
        print("queue", os.path.relpath(queue_file(r, cover, mp4), ROOT))


if __name__ == "__main__":
    main()
