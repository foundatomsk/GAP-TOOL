#!/usr/bin/env python3
"""Generate the Freeport Drop 001 Instagram run-up: queue files + rendered assets.

    python3 tools/freeport_posts.py           # writes queue files and HTML pages
    python3 tools/freeport_posts.py --render  # also renders 1080 x 1350 PNGs

Beats (marketing/instagram/content-pillars.md): Declaration (one reference per
post, no garment), Bonded (crops of pieces waiting to clear), Manifest (the
drop-list ask), Cleared (the full pieces on drop day). One red ink on paper.
No flags, scripts, skylines. Captions in the customs voice: hook under eight
words, one idea, one ask.

Outputs
  marketing/instagram/queue/YYYY-MM-DD-freeport-<slug>.md   (status: draft)
  brands/freeport/assets/posts/<slug>.html, <slug>.png       (carousels: <slug>-N)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeport_artwork as fa  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
QUEUE = os.path.join(ROOT, "marketing", "instagram", "queue")
POSTS = os.path.join(ROOT, "brands", "freeport", "assets", "posts")
PRINT = os.path.join(ROOT, "brands", "freeport", "print")
MOCKUPS = os.path.join(ROOT, "brands", "freeport", "assets", "mockups")
PREVIEWS = os.path.join(ROOT, "brands", "freeport", "assets", "previews")

RED, INK, PAPER, MUTE, FIELD, RULE = fa.RED, fa.BLACK, fa.PAPER, "#5E5E58", "#E7E6DF", "#C9C8C0"
W, H = 1080, 1350
HASHTAGS = "#freeport #newyork #streetwear #declaration #portofentry"
DROP_DAY = "Thursday 11 February, 11:00 New York"

CSS = f"""
:root {{ --paper:{PAPER}; --ink:{INK}; --mute:{MUTE}; --rule:{RULE}; --field:{FIELD}; --stamp:{RED};
  --display:"Archivo","Helvetica Neue",Helvetica,Arial,sans-serif; --mono:"IBM Plex Mono","SF Mono",Menlo,Consolas,monospace; }}
html,body {{ margin:0; width:{W}px; height:{H}px; background:var(--paper); color:var(--ink); }}
.post {{ position:relative; width:{W}px; height:{H}px; padding:90px; box-sizing:border-box; display:flex; flex-direction:column; overflow:hidden; }}
.eyebrow {{ font:500 22px/1 var(--mono); letter-spacing:.14em; text-transform:uppercase; color:var(--mute); display:flex; justify-content:space-between; }}
.form {{ margin-top:36px; border:2px solid var(--ink); display:grid; grid-template-columns:300px 1fr; font:400 26px/1.3 var(--mono); }}
.form div {{ padding:18px 22px; border-bottom:2px solid var(--ink); }}
.form div:nth-child(odd) {{ border-right:2px solid var(--ink); color:var(--mute); text-transform:uppercase; letter-spacing:.1em; font-size:20px; background:var(--field); }}
.form div:nth-last-child(-n+2) {{ border-bottom:0; }}
.object {{ margin:48px 0 0; font:900 112px/.95 var(--display); letter-spacing:-.03em; text-transform:uppercase; }}
.object.small {{ font-size:84px; }}
.object small {{ display:block; font:500 29px/1.3 var(--display); letter-spacing:0; text-transform:none; color:var(--mute); margin-top:20px; max-width:860px; }}
.figure {{ margin-top:40px; border:2px solid var(--ink); background:var(--paper); overflow:hidden; }}
.figure svg {{ display:block; width:100%; height:100%; }}
.big {{ margin:40px 0 0; font:900 150px/.9 var(--display); letter-spacing:-.04em; text-transform:uppercase; }}
.big.mid {{ font-size:118px; }}
.lede {{ margin-top:28px; font:500 34px/1.3 var(--display); color:var(--ink); max-width:880px; }}
.lede.mute {{ color:var(--mute); }}
.table {{ margin-top:44px; border:2px solid var(--ink); font:400 27px/1.25 var(--mono); }}
.table .r {{ display:grid; grid-template-columns:150px 1fr 230px; border-bottom:2px solid var(--ink); }}
.table .r:last-child {{ border-bottom:0; }}
.table .r div {{ padding:16px 20px; border-right:2px solid var(--ink); }}
.table .r div:last-child {{ border-right:0; text-align:right; }}
.table .h div {{ background:var(--ink); color:var(--paper); font-size:20px; letter-spacing:.1em; text-transform:uppercase; }}
.ask {{ margin-top:48px; font:700 40px/1.15 var(--display); max-width:880px; }}
.ask span {{ display:block; font:500 24px/1.3 var(--mono); color:var(--mute); margin-top:14px; text-transform:uppercase; letter-spacing:.1em; }}
.stamp {{ position:absolute; right:90px; bottom:150px; font:500 24px/1 var(--mono); letter-spacing:.16em; text-transform:uppercase; color:var(--stamp); border:3px solid var(--stamp); border-radius:8px; padding:14px 18px; transform:rotate(-4deg); background:var(--paper); }}
.foot {{ position:absolute; left:90px; right:90px; bottom:90px; display:flex; justify-content:space-between; font:500 19px/1 var(--mono); letter-spacing:.1em; text-transform:uppercase; color:var(--mute); white-space:nowrap; }}
.foot b {{ color:var(--ink); font-weight:700; }}
.crop {{ margin-top:40px; border:2px solid var(--ink); background:var(--paper); position:relative; overflow:hidden; }}
.crop img {{ position:absolute; }}
.crop .tag {{ position:absolute; left:20px; top:18px; font:500 20px/1 var(--mono); letter-spacing:.14em; text-transform:uppercase; color:var(--mute); background:var(--paper); padding:8px 10px; border:2px solid var(--ink); }}
.full {{ position:absolute; inset:0; }}
.full .im {{ position:absolute; left:0; top:0; width:1080px; height:1080px; overflow:hidden; }}
.full img {{ position:absolute; left:-50px; top:-70px; width:1180px; height:1180px; }}
.full .cap {{ position:absolute; left:90px; right:90px; top:1110px; font:900 64px/.95 var(--display); letter-spacing:-.03em; text-transform:uppercase; }}
.full .cap small {{ display:block; font:500 24px/1.3 var(--mono); color:var(--mute); letter-spacing:.1em; margin-top:16px; }}
.count {{ font:500 22px/1 var(--mono); color:var(--mute); letter-spacing:.14em; }}
.full .detail {{ position:absolute; left:60px; top:60px; width:330px; height:330px; background:var(--paper); border:2px solid var(--ink); }}
.full .detail img {{ position:absolute; left:20px; top:20px; width:290px; height:270px; object-fit:contain; }}
.full .detail span {{ position:absolute; left:-2px; bottom:-2px; font:500 18px/1 var(--mono); letter-spacing:.12em; text-transform:uppercase; background:var(--ink); color:var(--paper); padding:7px 9px; }}
/* Design pass, 10 Dec 2026: the content fills the frame down to the stamp, and the stamp lands on the paper it clears. */
.post {{ padding-bottom:196px; }}
.stamp {{ font-size:28px; padding:16px 22px; bottom:128px; z-index:2; }}
.post > .figure:has(+ .stamp), .post > .crop:has(+ .stamp) {{ flex:1 1 auto; height:auto !important; min-height:240px; }}
.post > .big + .lede + .table, .post > .big + .lede + .figure {{ margin-top:auto; }}
.post > .big + .lede + .table ~ .ask {{ margin-bottom:24px; }}
.cover-art {{ margin-top:40px; flex:1 1 auto; min-height:300px; border:2px solid var(--ink); position:relative; overflow:hidden; background:var(--paper); }}
.cover-art img {{ position:absolute; }}
.cover-art .tag {{ position:absolute; left:20px; top:18px; font:500 20px/1 var(--mono); letter-spacing:.14em; text-transform:uppercase; color:var(--ink); background:var(--paper); padding:8px 10px; border:2px solid var(--ink); }}
.cover-grid {{ margin-top:auto; display:grid; grid-template-columns:1fr 1fr; gap:16px; }}
.cover-grid div {{ border:2px solid var(--ink); aspect-ratio:5/4; overflow:hidden; position:relative; }}
.cover-grid img {{ width:100%; height:100%; object-fit:cover; display:block; }}
.cover-grid span {{ position:absolute; left:10px; bottom:10px; font:500 18px/1 var(--mono); letter-spacing:.12em; background:var(--paper); border:2px solid var(--ink); padding:6px 8px; }}
.cover-stamp {{ margin-top:auto; margin-bottom:auto; }}
.cover-stamp svg {{ display:block; width:100%; height:auto; overflow:visible; }}
.big.huge {{ font-size:160px; line-height:.88; }}
.post:has(.cover-stamp) .stamp {{ display:none; }}
"""

FONT_LINK = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;900'
             '&family=IBM+Plex+Mono:wght@400;500&display=swap">')


def page(title, body, stamp_text="Not yet cleared", eyebrow="Freeport · Declaration · Drop 001", count=""):
    eb = f'<div class="eyebrow"><span>{eyebrow}</span><span class="count">{count}</span></div>'
    stamp = f'<div class="stamp">{stamp_text}</div>' if stamp_text else ""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>{FONT_LINK}
<style>{CSS}</style></head><body><div class="post">{eb}{body}{stamp}
<div class="foot"><span><b>Freeport</b> · New York</span><span>Designed by a model · Cleared by a person</span></div>
</div></body></html>""".replace("FREEPORT", fa.NAME).replace("Freeport", fa.Name)


def form(rows):
    return '<div class="form">' + "".join(f"<div>{k}</div><div>{v}</div>" for k, v in rows) + "</div>"


def figure(svg_body, vw, vh, height):
    return (f'<div class="figure" style="height:{height}px"><svg xmlns="http://www.w3.org/2000/svg" '
            f'viewBox="0 0 {vw} {vh}" preserveAspectRatio="xMidYMid meet">{svg_body}</svg></div>')


# ------------------------------------------------------------------ figures (red structure on paper)

def fig_thank_you():
    g = []
    for i in range(7):
        x = i * 128.5
        if i:
            g.append(fa.line(x, 0, x, 220, INK, 2))
        g.append(f'<text transform="translate({x + 76} 110) rotate(-90)" font-family="{fa.DISPLAY}" font-size="30" '
                 f'font-weight="700" fill="{RED}" letter-spacing="1" text-anchor="middle">THANK YOU</text>')
    return figure("\n".join(g), 900, 220, 220)


def fig_stud():
    body, ph = fa.stud_mark(190, 28, 520, RED, label=True)
    return figure(body, 900, 360, 360)


def fig_fold():
    # Rice-ball wrapper fold: triangle, wrapper band, numbered pull tabs. Structure, not a snack.
    g = []
    g.append(f'<path d="M 450 24 L 760 300 L 140 300 Z" fill="none" stroke="{RED}" stroke-width="7" stroke-linejoin="round"/>')
    # wrapper band across the lower half
    g.append(f'<path d="M 232 218 L 668 218 L 760 300 L 140 300 Z" fill="{RED}" opacity="0.14"/>')
    g.append(fa.line(232, 218, 668, 218, RED, 5))
    # fold lines, dashed, from the apex region to the band
    for x1, x2 in ((450, 450), (450, 330), (450, 570)):
        g.append(f'<line x1="{x1}" y1="120" x2="{x2}" y2="218" stroke="{RED}" stroke-width="4" stroke-dasharray="12 10"/>')
    # pull tabs 1 2 3
    for i, (x, y) in enumerate(((450, 40), (120, 300), (780, 300))):
        g.append(f'<circle cx="{x}" cy="{y}" r="28" fill="{PAPER}" stroke="{RED}" stroke-width="5"/>')
        g.append(fa.text(x, y + 11, str(i + 1), 30, 700, fa.MONO, RED, "middle"))
    g.append(fa.text(450, 350, "PULL 1 · PEEL 2 · PEEL 3 · THE FILM COMES OFF, THE SEAWEED STAYS", 19, 500, fa.MONO, RED, "middle", 2))
    return figure("\n".join(g), 900, 370, 370)


def fig_stripe():
    # Danfo stripe order, as bands with their widths. Ink stands for the dark stripe; paper for the yellow.
    g = []
    bands = [("YELLOW", 70, False), ("BLACK", 34, True), ("YELLOW", 22, False), ("BLACK", 34, True), ("YELLOW", 120, False)]
    y = 20
    for name, h, dark in bands:
        if dark:
            g.append(f'<rect x="120" y="{y}" width="660" height="{h}" fill="{RED}"/>')
        g.append(fa.text(96, y + h / 2 + 7, name, 18, 500, fa.MONO, RED, "end", 2))
        g.append(fa.text(804, y + h / 2 + 7, f"{h / 10:.1f}", 18, 500, fa.MONO, RED, "start", 1))
        y += h
    g.append(f'<rect x="120" y="20" width="660" height="{y - 20}" fill="none" stroke="{RED}" stroke-width="5"/>')
    g.append(fa.text(450, y + 42, "STRIPE ORDER, TOP TO BOTTOM · UNITS ARE RATIOS, NOT INCHES", 19, 500, fa.MONO, RED, "middle", 2))
    return figure("\n".join(g), 900, y + 70, 360)


def fig_bands(bands, note, scale=4):
    # a stripe order for Drop 002 as bands in millimetres (the same numbers as tools/freeport_drop002.py ORDERS),
    # drawn at `scale` px per mm: ink for the dark band, paper for the light
    g = []
    y = 20
    for mm, dark in bands:
        h = mm * scale
        if dark:
            g.append(f'<rect x="120" y="{y}" width="660" height="{h}" fill="{RED}"/>')
        if h >= 14:  # a band thinner than the type carries no label; the note gives the order
            g.append(fa.text(96, y + h / 2 + 7, "DARK" if dark else "LIGHT", 18, 500, fa.MONO, RED, "end", 2))
            g.append(fa.text(804, y + h / 2 + 7, f"{mm:g} mm", 18, 500, fa.MONO, RED, "start", 1))
        y += h
    g.append(f'<rect x="120" y="20" width="660" height="{y - 20}" fill="none" stroke="{RED}" stroke-width="5"/>')
    g.append(fa.text(450, y + 42, note, 19, 500, fa.MONO, RED, "middle", 2))
    return figure("\n".join(g), 900, y + 70, 360)


def fig_stamp():
    return figure(fa.stamp(450, 150, 640, 230, "PORT OF ENTRY · DROP 001", "FREEPORT", "NEW YORK · 40.7N 74.0W", RED, -4, 0.95),
                  900, 300, 300)


def fig_manifest():
    g = []
    cols = [30, 150, 540, 700]
    y = 40
    for cx, h in zip(cols, ["NO.", "DESCRIPTION", "PORT", "QTY"]):
        g.append(fa.text(cx, y, h, 17, 500, fa.MONO, RED, "start", 2))
    g.append(fa.line(30, 54, 870, 54, RED, 3))
    for no, name, kg, port in fa.PIECES:
        y += 44
        for cx, v in zip(cols, [no, name.upper(), port.upper(), "100–150"]):
            g.append(fa.text(cx, y, v, 22, 400, fa.MONO, RED))
        g.append(f'<rect x="846" y="{y - 18}" width="22" height="22" fill="none" stroke="{RED}" stroke-width="3"/>')
    g.append(fa.line(30, y + 26, 870, y + 26, RED, 3))
    g.append(fa.text(30, y + 60, "TOTAL GROSS 1.99 KG PER SET · 6 LINES · 1 INK · NOTHING UNDECLARED", 17, 500, fa.MONO, RED, "start", 2))
    return figure("\n".join(g), 900, y + 84, 330)


# ------------------------------------------------------------------ page builders

def declaration(rows, title, sub, fig, small=False):
    cls = "object small" if small else "object"
    return form(rows) + f'<h1 class="{cls}">{title}<small>{sub}</small></h1>' + fig


def manifest_page(headline, lede, ask, ask_sub, table=True, extra=""):
    rows = extra
    if table:
        rows = ('<div class="table"><div class="r h"><div>No.</div><div>Piece</div><div>Run / colour</div></div>' +
                "".join(f'<div class="r"><div>{no}</div><div>{name}</div><div>{run}</div></div>' for no, name, run in [
                    ("001-03", "Declaration tee", "100"), ("001-04", "Stud tee", "100"),
                    ("001-05", "Manifest long sleeve", "100"), ("001-06", "Bonded hoodie", "150")]) + "</div>")
    return (f'<h1 class="big mid">{headline}</h1><p class="lede mute">{lede}</p>{rows}'
            f'<div class="ask">{ask}<span>{ask_sub}</span></div>')


def crop_slide(src, left, top, width, tag, height=820, intro="", rot=0):
    img = f'<img src="{src}" style="left:{left}px;top:{top}px;width:{width}px;transform:rotate({rot}deg);transform-origin:0 0">'
    return intro + f'<div class="crop" style="height:{height}px">{img}<div class="tag">{tag}</div></div>'


# Carousel covers, two routes (research/2026-12-10-design-critique.md). The cover is the grid tile, so it shows the goods.
# A, the default: headline and lede, then a window onto what the carousel holds, the stamp landing on its corner.
# B (--route b): the headline set huge and the carousel's stamp drawn large under it, no picture.
ROUTE = sys.argv[sys.argv.index("--route") + 1] if "--route" in sys.argv else "a"
ROUTE_OUT = os.path.join(ROOT, "brands", "freeport", "assets", "routes", "covers-b")


def cover_slide(headline, lede, art="", word="", top=""):
    if ROUTE == "b":
        g = fa.stamp(450, 190, 860, 330, top or "FREEPORT · DROP 001 · NEW YORK", word or headline.rstrip(".").upper(),
                     {"CLEARED": "40.7N 74.0W · 11 FEB 2027", "DECLARED": "EVERY REFERENCE · WITH ITS ORIGIN"}.get(word, "40.7N 74.0W · HELD UNTIL CLEARED"), RED, -4)
        svg = f'<div class="cover-stamp"><svg viewBox="0 0 900 380" xmlns="http://www.w3.org/2000/svg">{g}</svg></div>'
        return f'<h1 class="big huge">{headline}</h1><p class="lede mute">{lede}</p>{svg}'
    return f'<h1 class="big">{headline}</h1><p class="lede mute">{lede}</p>{art}'


def cover_window(src, left, top, width, tag, rot=0):
    img = f'<img src="{src}" style="left:{left}px;top:{top}px;width:{width}px;transform:rotate({rot}deg);transform-origin:0 0">'
    return f'<div class="cover-art">{img}<div class="tag">{tag}</div></div>'


def cover_grid(items):
    return '<div class="cover-grid">' + "".join(f'<div><img src="{src}"><span>{tag}</span></div>' for src, tag in items) + "</div>"


def full_slide(src, cap, sub, detail=None):
    # The garment at true size, and (design pass) a framed detail of the print, as a product page pairs them.
    d = (f'<div class="detail"><img src="{detail[0]}"><span>{detail[1]}</span></div>') if detail else ""
    return f'<div class="full"><div class="im"><img src="{src}"></div>{d}<div class="cap">{cap}<small>{sub}</small></div></div>'


# ------------------------------------------------------------------ the run-up

def rel(p):
    return os.path.relpath(p, POSTS)


def posts():
    P = []
    mock = lambda n: rel(os.path.join(MOCKUPS, n))
    prev = lambda n: rel(os.path.join(PREVIEWS, n))
    prod = lambda n: rel(os.path.join(ROOT, "brands", "freeport", "assets", "products", n))

    P.append(dict(date="2027-01-13", slug="declaration-thank-you", beat="declaration", fmt="single",
        pages=[page("Declaration: thank you", declaration(
            [("Goods to declare", "\"Thank you\" bag rhythm"), ("Origin", "Bronx, New York"), ("Coordinates", "40.8N 73.9W"), ("Entered as", "Repeat, seven lines, one ink")],
            "Thank you", "The bodega bag says it five times and means it once. The rhythm is the design. It arrives as structure, not as a bag.", fig_thank_you()))],
        alt="A customs form on paper declaring one item, a \"thank you\" bag rhythm from the Bronx, with its coordinates and a row of seven THANK YOU marks in red ink.",
        caption="Goods to declare: a thank-you, five times.\n\nThe bodega bag says it five times and means it once. We took the rhythm, not the bag. Origin Bronx, 40.8N 73.9W. Entered as structure, one ink.\n\nDrop 001 clears in February. The list is in the bio."))

    P.append(dict(date="2027-01-15", slug="declaration-stud-grid", beat="declaration", fmt="single",
        pages=[page("Declaration: stud grid", declaration(
            [("Goods to declare", "Stud grid, 2×4 module"), ("Origin", "Billund, Denmark"), ("Coordinates", "55.7N 9.1E"), ("Entered as", "Grid, own proportions, puff ink")],
            "Stud grid", "Eight studs, two rows of four. The proportions are ours; the idea is from Billund and says so. It arrives as a grid, not as a toy.", fig_stud()))],
        alt="A customs form on paper declaring a stud grid from Billund, with a drawing of a 2 by 4 plate of eight round studs in red ink and a ledger line giving its coordinates.",
        caption="Goods to declare: eight studs.\n\nTwo rows of four, in our own proportions. The idea is from Billund, 55.7N 9.1E, and the label says so. Entered as a grid, not a toy.\n\nDrop 001 clears in February. The list is in the bio."))

    P.append(dict(date="2027-01-18", slug="declaration-wrapper-fold", beat="declaration", fmt="single",
        pages=[page("Declaration: wrapper fold", declaration(
            [("Goods to declare", "Rice-ball wrapper fold"), ("Origin", "Shinjuku, Tokyo"), ("Coordinates", "35.7N 139.7E"), ("Entered as", "Fold sequence, three pulls")],
            "Wrapper fold", "Pull one, peel two, peel three. The film leaves and the seaweed stays dry. We took the sequence, not the snack.", fig_fold(), small=True))],
        alt="A customs form on paper declaring a rice-ball wrapper fold from Shinjuku, with a red line drawing of a triangle, a wrapper band and three numbered pull tabs.",
        caption="Goods to declare: a fold in three pulls.\n\nThe convenience-store wrapper keeps the seaweed dry until you want it. Shinjuku, 35.7N 139.7E. Entered as a sequence, one ink.\n\nDrop 001 clears in February. The list is in the bio."))

    P.append(dict(date="2027-01-20", slug="manifest-the-list", beat="manifest", fmt="single",
        pages=[page("Manifest: the list", manifest_page("Six pieces. One ink.", "Drop 001, Port of Entry. Runs of 100 to 150. Printed in New York.",
            "The list hears first. Link in bio.", "Manifest · drop 001 · February 2027"), "Held until cleared", "Freeport · Manifest · Drop 001")],
        alt="A manifest on paper listing four pieces of Drop 001 with run sizes, headed Six pieces, one ink, with a red Held until cleared stamp.",
        caption="Six pieces, one ink, printed once.\n\nDrop 001 is Port of Entry: four tees, a long sleeve, a hoodie, printed in New York in one red ink. Every reference on every piece is on the label.\n\nThe list hears first. Link in bio."))

    P.append(dict(date="2027-01-22", slug="declaration-danfo-stripe", beat="declaration", fmt="single",
        pages=[page("Declaration: danfo stripe", declaration(
            [("Goods to declare", "Danfo stripe, yellow on black"), ("Origin", "Lagos, Nigeria"), ("Coordinates", "6.5N 3.4E"), ("Entered as", "Stripe order, ratios only")],
            "Stripe order", "The minibus is yellow with two black bands. We kept the order and the ratios and left the yellow in Lagos. One ink does the bands.", fig_stripe()))],
        alt="A customs form on paper declaring a danfo stripe order from Lagos, with a red diagram of five horizontal bands and their width ratios.",
        caption="Goods to declare: a stripe order.\n\nYellow, black, yellow, black, yellow. The Lagos minibus wears it; we entered the ratios, not the colour. 6.5N 3.4E. One ink.\n\nDrop 001 clears in February. The list is in the bio."))

    P.append(dict(date="2027-01-25", slug="bonded-ink-and-label", beat="bonded", fmt="carousel",
        pages=[page("Bonded: ink and label", cover_slide("Bonded.", "Goods held in the warehouse until duty is paid. Three things from the drop, not yet cleared.", cover_window(prev("001-06-bonded-chest.png"), 40, 120, 980, "001-06 · chest · stamp red"), "BONDED"), "Held until cleared", "Freeport · Bonded · Drop 001", "1 / 3"),
               page("Bonded: the ink", crop_slide(prev("001-06-bonded-chest.png"), 90, 190, 740, "Ink · stamp red · 186 C"), "Held until cleared", "Freeport · Bonded · Drop 001", "2 / 3"),
               page("Bonded: the label", crop_slide(prev("label-declaration-001-03.png"), 150, 20, 600, "Label · woven · left hem"), "Held until cleared", "Freeport · Bonded · Drop 001", "3 / 3")],
        alt="Three slides on paper: the word Bonded, a crop of a red customs stamp reading Bonded, and a crop of a woven declaration label listing references with coordinates.",
        caption="Held until cleared.\n\nOne ink for the whole drop: stamp red. One label for every piece: woven, at the hem, listing every reference and where it came from.\n\nThe list hears first. Link in bio."))

    P.append(dict(date="2027-01-27", slug="declaration-customs-stamp", beat="declaration", fmt="single",
        pages=[page("Declaration: customs stamp", declaration(
            [("Goods to declare", "Customs stamp, double rule"), ("Origin", "New York, New York"), ("Coordinates", "40.7N 74.0W"), ("Entered as", "Stamp, tilted four degrees")],
            "The stamp", "The one reference from home. A double rule, a small line, a big word, a small line. Tilted four degrees because a person hit it.", fig_stamp()))],
        alt="A customs form on paper declaring a customs stamp from New York, with a large red double-ruled FREEPORT stamp tilted four degrees.",
        caption="Goods to declare: a stamp from downstairs.\n\nDouble rule, small line, big word, small line. Tilted four degrees because a person hit it. New York, 40.7N 74.0W.\n\nDrop 001 clears in February. The list is in the bio."))

    P.append(dict(date="2027-01-29", slug="bonded-stud-and-form", beat="bonded", fmt="carousel",
        pages=[page("Bonded: two crops", cover_slide("Still bonded.", "Two pieces waiting to clear. Crops only; the full garments on drop day.", cover_window(prev("001-04-stud-mark-chest.png"), -40, 40, 1100, "001-04 · chest · puff ink"), "BONDED"), "Held until cleared", "Freeport · Bonded · Drop 001", "1 / 3"),
               page("Bonded: stud", crop_slide(prev("001-04-stud-mark-chest.png"), 0, 100, 896, "001-04 · chest · puff ink"), "Held until cleared", "Freeport · Bonded · Drop 001", "2 / 3"),
               page("Bonded: form", crop_slide(prev("001-03-back-declaration.png"), -60, -90, 1020, "001-03 · back · form FP-1"), "Held until cleared", "Freeport · Bonded · Drop 001", "3 / 3")],
        alt="Three slides on paper: the words Still bonded, a close crop of a red stud grid print, and a close crop of a red customs declaration form.",
        caption="Still bonded.\n\nA stud grid you can run a thumb over, and a declaration form twelve inches tall. Crops only until the eleventh.\n\nThe list hears first. Link in bio."))

    P.append(dict(date="2027-02-01", slug="declaration-cargo-manifest", beat="declaration", fmt="single",
        pages=[page("Declaration: cargo manifest", declaration(
            [("Goods to declare", "Cargo manifest, tabular"), ("Origin", "Rotterdam, Netherlands"), ("Coordinates", "51.9N 4.5E"), ("Entered as", "Table, six lines, tick boxes")],
            "The manifest", "The biggest port in Europe runs on a table. Number, description, weight, port, quantity, a tick. We took the table.", fig_manifest(), small=True))],
        alt="A customs form on paper declaring a cargo manifest from Rotterdam, with a red six-line table of the drop's pieces, ports and quantities, each with a tick box.",
        caption="Goods to declare: a table.\n\nRotterdam moves fifteen million containers a year on a form like this. Six lines, weights, ports, a tick box each. 51.9N 4.5E. Entered as a table.\n\nDrop 001 clears in February. The list is in the bio."))

    P.append(dict(date="2027-02-03", slug="manifest-ten-days", beat="manifest", fmt="single",
        pages=[page("Manifest: ten days", manifest_page("Clears in eight days.", DROP_DAY + ". Runs of 100 to 150, no restock.",
            "The list gets the link an hour early.", "Manifest · drop 001 · 11 Feb 2027"), "Held until cleared", "Freeport · Manifest · Drop 001")],
        alt="A manifest on paper headed Clears in eight days, listing four pieces of Drop 001 with run sizes and the drop time.",
        caption="Clears in eight days.\n\nThursday 11 February, 11:00 New York. Runs of 100 to 150 a piece, printed once, no restock.\n\nThe list gets the link an hour early. Link in bio."))

    P.append(dict(date="2027-02-05", slug="bonded-sleeve-and-hood", beat="bonded", fmt="carousel",
        pages=[page("Bonded: last two", cover_slide("Last two bonded.", "The long sleeve and the hoodie. Crops; the full pieces clear on the eleventh.", cover_window(prod("001-06-front.png"), -1450, -1300, 3800, "001-06 · chest · bonded"), "BONDED"), "Held until cleared", "Freeport · Bonded · Drop 001", "1 / 3"),
               page("Bonded: sleeve", crop_slide(prev("001-05-sleeve-manifest.png"), 693, -150, 2600, "001-05 · left sleeve · manifest", rot=90), "Held until cleared", "Freeport · Bonded · Drop 001", "2 / 3"),
               page("Bonded: hood", crop_slide(prod("001-06-front.png"), -1050, -860, 3000, "001-06 · chest · bonded"), "Held until cleared", "Freeport · Bonded · Drop 001", "3 / 3")],
        alt="Three slides on paper: the words Last two bonded, a crop of a red cargo manifest printed along a sleeve, and a crop of a black hoodie with a red Bonded stamp.",
        caption="Last two bonded.\n\nA manifest down the left sleeve, shoulder to cuff. A five-inch stamp on fourteen-ounce fleece. The quiet piece and the long one.\n\nThe list hears first. Link in bio."))

    P.append(dict(date="2027-02-08", slug="manifest-thursday", beat="manifest", fmt="single",
        pages=[page("Manifest: Thursday", manifest_page("Thursday, 11:00.", "Drop 001 opens " + DROP_DAY + ". Six pieces, one ink, every reference declared.",
            "Set an alarm or join the list.", "Manifest · drop 001 · 11 Feb 2027", table=False, extra=fig_stamp()), "Held until cleared", "Freeport · Manifest · Drop 001")],
        alt="A page on paper headed Thursday 11:00 with the drop time and a large red FREEPORT customs stamp.",
        caption="Thursday, 11:00.\n\nDrop 001 opens 11 February, 11:00 New York. Six pieces, one ink, every reference declared on the label.\n\nSet an alarm or join the list. Link in bio."))

    P.append(dict(date="2027-02-10", slug="manifest-tomorrow", beat="manifest", fmt="single",
        pages=[page("Manifest: tomorrow", manifest_page("Tomorrow.", "11:00 New York. The list gets the link at 10:00.",
            "Last call for the list.", "Manifest · drop 001 · 11 Feb 2027"), "Clears tomorrow", "Freeport · Manifest · Drop 001")],
        alt="A manifest on paper headed Tomorrow, listing four pieces of Drop 001 with run sizes, stamped Clears tomorrow in red.",
        caption="Tomorrow.\n\n11:00 New York. The list gets the link at 10:00. Runs of 100 to 150, printed once.\n\nLast call for the list. Link in bio."))

    cleared = [("001-03-front.png", "Declaration tee", "001-03 · $62 · white, black", ("001-03-front-stamp.png", "Chest · 3 in")),
               ("001-03-back.png", "Declaration tee, back", "001-03 · form FP-1 · 10 × 12 in", ("001-03-back-declaration.png", "Back · 10 × 12 in")),
               ("001-04-front.png", "Stud tee", "001-04 · $64 · off-white, olive", ("001-04-stud-mark-chest.png", "Chest · 3 in · puff")),
               ("001-05-front.png", "Manifest long sleeve", "001-05 · $85 · heather, black", ("001-05-chest-hit.png", "Chest · 2.2 in")),
               ("001-06-front.png", "Bonded hoodie", "001-06 · $150 · black, sand", ("001-06-bonded-chest.png", "Chest · 5 in"))]
    pages = [page("Cleared", cover_slide("Cleared.", "Drop 001, Port of Entry. Six pieces, one ink, every reference declared. Shop open.", cover_grid([(prod("001-03-front.png"), "001-03"), (prod("001-04-front.png"), "001-04"), (prod("001-05-front.png"), "001-05"), (prod("001-06-front.png"), "001-06")]), "CLEARED"), "Cleared", "Freeport · Cleared · Drop 001", f"1 / {len(cleared) + 1}")]
    for i, (img, cap, sub, (det, dlabel)) in enumerate(cleared):
        pages.append(page("Cleared: " + cap, full_slide(mock(img), cap, sub, (prev(det), dlabel)), "", "", ""))
    P.append(dict(date="2027-02-11", slug="cleared-drop-001", beat="cleared", fmt="carousel", time="11:00", pages=pages,
        alt="The word Cleared on paper, then each piece of Drop 001 flat: white tees with red prints, a heather long sleeve with a sleeve manifest, a black hoodie with a red Bonded stamp, each with a framed close-up of its print.",
        caption="Cleared.\n\nDrop 001, Port of Entry. Six pieces, one ink, printed in New York. Every reference on every piece is on the label, with where it came from.\n\nShop open. Link in bio."))

    # ---- after the drop: three sell-through posts (stock numbers are placeholders for Leo to fill)
    P.append(dict(date="2027-02-12", slug="declaration-thank-you-declared", beat="declaration", fmt="single", pages=[
        page("Declaration: thank you", declaration([("Item", "Thank you, seven times"), ("Origin", "Bronx, New York"), ("Coordinates", "40.8N 73.9W"), ("Status", "Declared")],
             "Thank you.", "Drop 001 opened yesterday at 11:00.", fig_thank_you()), stamp_text="Declared")],
        alt="A customs form on paper declaring seven thank-yous from the Bronx, with a row of seven THANK YOU marks in red ink and a red Declared stamp.",
        caption="Thank you.\n\nDrop 001 opened yesterday at 11:00. Runs are printed once; what is left is in the shop.\n\nLink in bio."))
    P.append(dict(date="2027-02-18", slug="bonded-the-label-read", beat="bonded", fmt="carousel", pages=[
        page("Bonded: the label, read", cover_slide("The label, read.", "Every reference on the piece, with where it came from. Woven at the left hem.", cover_window(prev("label-declaration-001-04.png"), 160, 20, 580, "001-04 · label · left hem"), "DECLARED"),
             "Declared", "Freeport · Bonded · Drop 001", "1 / 3"),
        page("Bonded: 001-03 label", crop_slide(prev("label-declaration-001-03.png"), 150, 20, 600, "001-03 · Declaration tee · label"), "Declared", "Freeport · Bonded · Drop 001", "2 / 3"),
        page("Bonded: 001-04 label", crop_slide(prev("label-declaration-001-04.png"), 150, 20, 600, "001-04 · Stud tee · label"), "Declared", "Freeport · Bonded · Drop 001", "3 / 3")],
        alt="Three slides: the words The label, read; then two woven declaration labels listing each piece's references with origins and coordinates.",
        caption="The label, read.\n\nEvery reference on the piece is listed at the hem with its origin and coordinates. Nothing borrowed goes undeclared.\n\nPhotos of the woven label replace these renders once stock is in."))
    P.append(dict(date="2027-02-25", slug="manifest-what-is-left", beat="manifest", fmt="single", pages=[
        page("Manifest: what is left", manifest_page("Printed once.", "Two weeks in. What is left of Drop 001, by piece.",
             "Runs are not reprinted.", "Manifest · Drop 001 · 25 Feb 2027", table=False,
             extra='<div class="table"><div class="r h"><div>No.</div><div>Piece</div><div>Left / run</div></div>' +
                   "".join(f'<div class="r"><div>{no}</div><div>{name}</div><div>__ / {run}</div></div>' for no, name, run in [
                       ("001-03", "Declaration tee", "100"), ("001-04", "Stud tee", "100"),
                       ("001-05", "Manifest long sleeve", "100"), ("001-06", "Bonded hoodie", "150")]) + "</div>"),
             stamp_text="Declared", eyebrow="Freeport · Manifest · Drop 001")],
        alt="A manifest on paper listing the four pieces of Drop 001 with blank left-of-run counts, headed Printed once.",
        caption="Printed once.\n\nTwo weeks in. The counts above are what is left of Drop 001, by piece; nothing is reprinted.\n\nLink in bio.",
        note="fill the Left / run counts from the store on 24 Feb before approval; regenerate with the numbers"))
    # Drop 002, Bonded: four declarations for March, one reference each, no garment shown (hold: name, and Leo's yes to draw)
    D2 = "Freeport · Declaration · Drop 002"
    hold2 = "Drop 002 reference (widths are the spec's in tools/freeport_drop002.py, by eye until measured); hold until the name clears and Leo says yes to draw Drop 002 (brands/freeport/drop-002.md). Drop 002's ink is ledger blue: switch the figure once that palette is set"
    P.append(dict(date="2027-03-04", slug="declaration-awning-stripe", beat="declaration", fmt="single", pages=[
        page("Declaration: awning stripe", declaration(
            [("Goods to declare", "Bodega awning stripe order"), ("Origin", "Jackson Heights, Queens"), ("Coordinates", "40.7N 73.9W"), ("Entered as", "Rib order, knitted, collar and cuff")],
            "Awning stripe", "One wide band, then three narrow, read from the street. The order is the design; the awning stays on the shop.",
            fig_bands([(18, True), (6, False), (6, True), (6, False)], "STRIPE ORDER, TOP TO BOTTOM · MILLIMETRES, BY EYE UNTIL MEASURED")), eyebrow=D2)],
        alt="A customs form on paper declaring a bodega awning stripe order from Jackson Heights, with a drawing of four bands, one wide and three narrow, and their widths in millimetres in red ink.",
        caption="Goods to declare: an awning, by its stripes.\n\nOne wide band, then three narrow, read from the street. Jackson Heights, 40.7N 73.9W. Entered as a rib order, knitted into a collar and a cuff, not printed.\n\nDrop 002 is Bonded. The list hears first; link in bio.", note=hold2))
    P.append(dict(date="2027-03-11", slug="declaration-tube-sock", beat="declaration", fmt="single", pages=[
        page("Declaration: tube sock", declaration(
            [("Goods to declare", "Tube-sock top, three-band order"), ("Origin", "The Bronx, New York"), ("Coordinates", "40.8N 73.9W"), ("Entered as", "Cuff rib, knitted, three bands")],
            "Tube sock", "Three equal bands at the top, the gaps narrower than the bands. Forty years on every court. We took the order, not the sock.",
            fig_bands([(10, False), (5, True), (4, False), (5, True), (4, False), (5, True), (10, False)], "BAND ORDER, TOP TO BOTTOM · MILLIMETRES, BY EYE UNTIL MEASURED")), eyebrow=D2)],
        alt="A customs form on paper declaring a tube-sock three-band order from the Bronx, with a drawing of three equal bands and their gaps, widths in millimetres, in red ink.",
        caption="Goods to declare: three bands at the top.\n\nThe tube sock's stripe order: three equal bands, the gaps narrower. The Bronx, 40.8N 73.9W. Entered as a knitted cuff, not a sock.\n\nDrop 002 is Bonded. The list hears first; link in bio.", note=hold2))
    P.append(dict(date="2027-03-18", slug="declaration-lashing-strap", beat="declaration", fmt="single", pages=[
        page("Declaration: lashing strap", declaration(
            [("Goods to declare", "Cargo lashing strap, stitch pattern"), ("Origin", "Rotterdam, Netherlands"), ("Coordinates", "51.9N 4.5E"), ("Entered as", "Placket and collar tipping, stitched")],
            "Lashing strap", "The stitch lines down a strap that holds a container to a deck, read as a stripe order around its wide centre. We took the stitching, not the strap.",
            fig_bands([(3, False), (1.5, True), (3, False), (1.5, True), (3, False), (12, True), (3, False), (1.5, True), (3, False), (1.5, True), (3, False)], "ACROSS THE WEBBING, MM · 3 1.5 3 1.5 3 12 3 1.5 3 1.5 3", scale=6), small=True), eyebrow=D2)],
        alt="A customs form on paper declaring a cargo lashing strap's stitch pattern from Rotterdam, with a drawing of eleven bands, four thin lines each side of a wide centre, widths in millimetres, in red ink.",
        caption="Goods to declare: the stitching on a strap that holds a container.\n\nFour thin lines each side of a wide centre, Rotterdam, 51.9N 4.5E. Entered as the tipping on a placket and a collar, not as a strap.\n\nDrop 002 is Bonded. The list hears first; link in bio.", note=hold2))
    P.append(dict(date="2027-03-25", slug="declaration-barrier-tape", beat="declaration", fmt="single", pages=[
        page("Declaration: barrier tape", declaration(
            [("Goods to declare", "Bonded-warehouse barrier tape, two bands"), ("Origin", "Newark, New Jersey"), ("Coordinates", "40.7N 74.2W"), ("Entered as", "Hem and cuff rib, two-band order")],
            "Barrier tape", "Two bands, equal, repeated to the end of the roll. The tape says do not cross; the rib says the goods are held.",
            fig_bands([(12, True), (12, False), (12, True), (12, False), (12, True), (12, False)], "TWO-BAND ORDER · 12 AND 12 · REPEATS TO THE END OF THE ROLL", scale=3)), eyebrow=D2)],
        alt="A customs form on paper declaring a bonded-warehouse barrier tape from Newark, with a drawing of six equal alternating bands, twelve millimetres each, in red ink.",
        caption="Goods to declare: a tape that says do not cross.\n\nTwo equal bands, repeated to the end of the roll. Newark, 40.7N 74.2W. Entered as the rib at a hem and a cuff: the goods are held.\n\nDrop 002 is Bonded, May 2027. The list hears first; link in bio.", note=hold2))
    return P


# ------------------------------------------------------------------ output

def queue_file(p, assets):
    asset = assets[0] if len(assets) == 1 else "[" + ", ".join(assets) + "]"
    body = (f"---\ndate: {p['date']}\ntime: {p.get('time', '11:00')}\naccount: freeport\npillar: {p['beat']}\n"
            f"format: {p['fmt']}\nstatus: draft\nasset: {asset}\nasset_url:\n"
            + (f"note: {p['note']}\n" if p.get("note") else "")
            + f"alt: {p['alt']}\nhashtags: {HASHTAGS}\n---\n{p['caption']}\n")
    return body.replace("Freeport", fa.Name).replace("#freeport", "#" + fa.Name.lower().replace(" ", ""))


def main():
    os.makedirs(QUEUE, exist_ok=True)
    os.makedirs(POSTS, exist_ok=True)
    do_render = "--render" in sys.argv
    if ROUTE != "a":
        # A comparison route: only the carousel covers, written beside the live ones' folder; the queue is left alone.
        os.makedirs(ROUTE_OUT, exist_ok=True)
        for p in posts():
            if p["fmt"] != "carousel":
                continue
            html = p["pages"][0].replace('src="../', 'src="../../')
            src = os.path.join(ROUTE_OUT, p["slug"] + "-1.html")
            with open(src, "w", encoding="utf-8") as f:
                f.write(html)
            if do_render:
                fa.render(src, src.replace(".html", ".png"), W, H)
            print("route", ROUTE, p["slug"])
        return
    for p in posts():
        assets = []
        for i, html in enumerate(p["pages"]):
            name = p["slug"] if len(p["pages"]) == 1 else f"{p['slug']}-{i + 1}"
            src = os.path.join(POSTS, name + ".html")
            with open(src, "w", encoding="utf-8") as f:
                f.write(html)
            png = os.path.join(POSTS, name + ".png")
            assets.append(os.path.relpath(png, ROOT))
            if do_render:
                fa.render(src, png, W, H)
        qf = os.path.join(QUEUE, f"{p['date']}-freeport-{p['slug']}.md")
        with open(qf, "w", encoding="utf-8") as f:
            f.write(queue_file(p, assets))
        print(p["date"], p["slug"], f"{len(p['pages'])} page(s)")


if __name__ == "__main__":
    main()
