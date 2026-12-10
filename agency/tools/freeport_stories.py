#!/usr/bin/env python3
"""Freeport drop-week Instagram stories: six 1080 x 1920 frames, posted by hand.

    python3 tools/freeport_stories.py            # writes HTML to brands/freeport/assets/stories/
    python3 tools/freeport_stories.py --render   # also renders the PNGs

Stories cannot be published through the API (brand/sizes.md), so these are
files for Leo's phone. The top 250 px and bottom 300 px are left clear for
the story UI (profile bar, reply box); nothing that matters sits there.
Link stickers and the countdown sticker are added in the app, in the areas
marked on each frame. One red ink on paper; the customs voice; nothing
with another company's mark.

Frames
  01-seven-days      a week out: the stamp counts down (also 03-three-days, 04-tomorrow)
  02-declaration     one reference, the form, "the list gets the link an hour early"
  05-today           drop day, 11:00: the four pieces and prices, link sticker area
  06-declared        after: the thank-you stamp and what is left (counts blank)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeport_artwork as fa  # noqa: E402
import freeport_posts as fp  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(ROOT, "brands", "freeport", "assets", "stories")
PRODUCTS = os.path.join(ROOT, "brands", "freeport", "assets", "products")
W, H = 1080, 1920
SAFE_TOP, SAFE_BOTTOM = 250, 300
STICKER_TOP = H - SAFE_BOTTOM - 160   # the dashed box sits just above the footer line

CSS = fp.CSS.replace(f"width:{fp.W}px; height:{fp.H}px", f"width:{W}px; height:{H}px") + f"""
.post {{ padding:{SAFE_TOP}px 90px {SAFE_BOTTOM}px; }}
.foot {{ bottom:{SAFE_BOTTOM + 10}px; }}
.stamp {{ bottom:{SAFE_BOTTOM + 200}px; }}
.sticker {{ position:absolute; left:90px; right:90px; height:110px; border:3px dashed var(--mute); border-radius:16px;
  display:flex; align-items:center; justify-content:center; font:500 22px/1 var(--mono); letter-spacing:.14em;
  text-transform:uppercase; color:var(--mute); }}
.bigstamp {{ margin-top:60px; }}
.bigstamp svg {{ display:block; width:100%; }}
.bigstamp.small {{ margin-top:30px; }}
.bigstamp.small svg {{ width:78%; margin:0 auto; }}
.list {{ margin-top:60px; border-top:2px solid var(--ink); font:400 30px/1.2 var(--mono); }}
.list .r {{ display:grid; grid-template-columns:120px 1fr 160px; padding:16px 0; border-bottom:2px solid var(--ink); }}
.list .r div:last-child {{ text-align:right; }}
.list .r.mute {{ color:var(--mute); }}
.pieces {{ margin-top:50px; display:grid; grid-template-columns:1fr 1fr; gap:20px; width:720px; }}
.pieces div {{ border:2px solid var(--ink); background:var(--paper); aspect-ratio:1; overflow:hidden; position:relative; }}
.pieces img {{ position:absolute; left:-10%; top:-10%; width:120%; height:120%; }}
/* Design pass, 10 Dec 2026: the frame is held at both ends; the stamp, the form, the pieces sit low where the thumb is. */
.post {{ padding-bottom:{SAFE_BOTTOM + 262}px; }}
.big {{ font-size:136px; }}
.bigstamp {{ margin-top:auto; margin-bottom:auto; }}
.bigstamp.small {{ margin-top:40px; margin-bottom:0; }}
.list, .pieces, .post > .big + .form {{ margin-top:auto; }}
.pieces {{ width:100%; }}
.pieces div {{ aspect-ratio:5/4; }}
.pieces img {{ left:0; top:-12%; width:100%; height:auto; }}
.pieces span {{ position:absolute; left:14px; bottom:12px; font:500 20px/1 var(--mono); letter-spacing:.12em; text-transform:uppercase; background:var(--paper); padding:6px 8px; border:2px solid var(--ink); }}
"""


def frame(title, body, stamp_text="Not yet cleared", eyebrow="Freeport · Drop 001", count="", sticker=None):
    html = fp.page(title, body, stamp_text, eyebrow, count).replace(fp.CSS, CSS)
    if sticker:
        label, top = sticker
        html = html.replace('<div class="foot">', f'<div class="sticker" style="top:{top}px">{label}</div><div class="foot">', 1)
    return html


def big_stamp(top, big, bottom, cls=""):
    return (f'<div class="bigstamp {cls}"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 360">'
            + fa.stamp(450, 180, 820, 300, top, big, bottom, fa.RED, -4, 0.95) + "</svg></div>")


def countdown(n, word, slug, when):
    body = (f'<h1 class="big">{word}</h1><p class="lede mute">Drop 001 · Port of Entry clears {when}. The list gets the link an hour early.</p>'
            + big_stamp("CLEARS · THURSDAY 11 FEB · 11:00", n, "NEW YORK · 40.7N 74.0W"))
    return slug, frame(f"Freeport story · {slug}", body, "Not yet cleared", "Freeport · Drop 001", "",
                       ("Countdown sticker here · 11 Feb 11:00", STICKER_TOP))


def declaration():
    rows = [("Object", "Customs stamp, double rule"), ("Origin", "New York"), ("Coordinates", "40.7N 74.0W"),
            ("Remarks", "Declared on the label, with the five others")]
    body = ('<h1 class="big mid">One object, declared</h1>' + fp.form(rows)
            + '<p class="ask">Every reference on every piece is on the label, with its origin.<span>Link sticker below · the list</span></p>')
    return "02-declaration", frame("Freeport story · declaration", body, "Not yet cleared", "Freeport · Declaration", "",
                                   ("Link sticker here · the list", STICKER_TOP))


def today():
    pieces = [("001-03", "Declaration Tee", "$62", "001-03-front.png"), ("001-04", "Stud Tee", "$64", "001-04-front.png"),
              ("001-05", "Manifest Long Sleeve", "$85", "001-05-front.png"), ("001-06", "Bonded Hoodie", "$150", "001-06-front.png")]
    grid = '<div class="pieces">' + "".join(
        f'<div><img src="{os.path.relpath(os.path.join(PRODUCTS, img), OUT)}"><span>{no} · {price}</span></div>' for no, _n, price, img in pieces) + "</div>"
    body = ('<h1 class="big mid">Cleared. 11:00.</h1><p class="lede mute">Four pieces, printed once. Runs of 100 to 150.</p>' + grid)
    return "05-today", frame("Freeport story · today", body, "Cleared", "Freeport · Drop 001 · Today", "",
                             ("Link sticker here · shop", STICKER_TOP))


def declared():
    rows = [("001-03", "Declaration Tee", "__ left"), ("001-04", "Stud Tee", "__ left"),
            ("001-05", "Manifest Long Sleeve", "__ left"), ("001-06", "Bonded Hoodie", "__ left")]
    lst = '<div class="list">' + "".join(f'<div class="r"><div>{a}</div><div>{b}</div><div>{c}</div></div>' for a, b, c in rows) + "</div>"
    body = ('<h1 class="big mid">Declared. Thank you.</h1><p class="lede mute">Counts on the day, from the store. Nothing is reprinted.</p>'
            + lst + big_stamp("DROP 001 · PORT OF ENTRY", "DECLARED", "NEW YORK · 40.7N 74.0W", "small"))
    return "06-declared", frame("Freeport story · declared", body, "", "Freeport · Drop 001 · After", "",
                                ("Link sticker here · what is left", STICKER_TOP))


def frames():
    return [countdown("7 DAYS", "Seven days", "01-seven-days", "Thursday 11 February at 11:00"),
            declaration(),
            countdown("3 DAYS", "Three days", "03-three-days", "Thursday at 11:00"),
            countdown("TOMORROW", "Tomorrow", "04-tomorrow", "tomorrow at 11:00"),
            today(), declared()]


def main():
    os.makedirs(OUT, exist_ok=True)
    for slug, html in frames():
        src = os.path.join(OUT, slug + ".html")
        with open(src, "w", encoding="utf-8") as f:
            f.write(html.replace("Freeport", fa.Name).replace("FREEPORT", fa.NAME))
        print("wrote", os.path.relpath(src, ROOT))
        if "--render" in sys.argv:
            fa.render(src, os.path.join(OUT, slug + ".png"), W, H)


if __name__ == "__main__":
    main()
