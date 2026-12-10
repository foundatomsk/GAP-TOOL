#!/usr/bin/env python3
"""Freeport Drop 001 campaign assets beyond the feed: account kit, holding page, launch email.

    python3 tools/freeport_campaign.py           # writes HTML sources
    python3 tools/freeport_campaign.py --render  # also renders PNGs

Outputs (marketing/campaigns/2027-02-drop-001/assets/)
  avatar.html/.png            1080 x 1080  Instagram avatar: the stamp on paper
  highlight-<beat>.html/.png  1080 x 1920  story highlight covers: Declaration, Bonded, Manifest, Cleared
  og.html/.png                1200 x 630   Open Graph image for the holding page and the shop
  email-header.html/.png      1200 x 400   launch email header
  holding-page.html           the drop-list holding page (Squarespace: paste as a code block; the form is
                              a Squarespace Newsletter Block placed where the comment says)
  launch-email.html           table-based email, inline styles, 600 px wide
Copy comes from brands/freeport/copy/. The label name comes from tools/freeport_artwork.py (NAME).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeport_artwork as fa  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.path.join(ROOT, "marketing", "campaigns", "2027-02-drop-001", "assets")
RED, INK, PAPER, MUTE, FIELD = fa.RED, fa.BLACK, fa.PAPER, "#5E5E58", "#E7E6DF"
FONT_LINK = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;900'
             '&family=IBM+Plex+Mono:wght@400;500&display=swap">')
BASE = f"""
:root {{ --paper:{PAPER}; --ink:{INK}; --mute:{MUTE}; --field:{FIELD}; --stamp:{RED};
  --display:"Archivo","Helvetica Neue",Helvetica,Arial,sans-serif; --mono:"IBM Plex Mono",Menlo,Consolas,monospace; }}
html,body {{ margin:0; background:var(--paper); color:var(--ink); font-family:var(--display); }}
"""


def doc(title, css, body, w, h):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>{FONT_LINK}'
            f'<style>{BASE}html,body{{width:{w}px;height:{h}px;overflow:hidden}}{css}</style></head><body>{body}</body></html>')


def stamp_svg(w, h, top, big, bottom, angle=-4, scale=1.0):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'<style><![CDATA[{fa.FONTS}]]></style>'
            + fa.stamp(w / 2, h / 2, w * 0.86, h * 0.72, top, big, bottom, RED, angle, scale) + "</svg>")


def write(name, html):
    path = os.path.join(OUT, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(fa.rename(html))
    return path


def avatar():
    body = f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{stamp_svg(1000, 480, "PORT OF ENTRY · NEW YORK", "FREEPORT", "DECLARED · 40.7N 74.0W", -6)}</div>'
    return write("avatar.html", doc("Avatar", "", body, 1080, 1080)), 1080, 1080


def highlight(beat, word):
    css = (".w{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px}"
           ".t{font:900 150px/.9 var(--display);letter-spacing:-.04em;text-transform:uppercase;color:var(--ink)}"
           ".s{font:500 30px/1 var(--mono);letter-spacing:.2em;text-transform:uppercase;color:var(--mute)}")
    body = f'<div class="w">{stamp_svg(760, 320, "FREEPORT · DROP 001", word, "NEW YORK", -5, 0.95)}<div class="s">{beat}</div></div>'
    return write(f"highlight-{beat.lower()}.html", doc("Highlight " + beat, css, body, 1080, 1920)), 1080, 1920


def og():
    css = (".w{position:absolute;inset:0;padding:70px 80px;box-sizing:border-box;display:flex;flex-direction:column}"
           ".e{font:500 22px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--mute);display:flex;justify-content:space-between}"
           ".h{margin-top:auto;font:900 96px/.92 var(--display);letter-spacing:-.04em;text-transform:uppercase;max-width:700px}"
           ".l{margin-top:22px;font:500 24px/1.4 var(--mono);color:var(--mute)}"
           ".st{position:absolute;right:80px;top:120px}")
    body = (f'<div class="w"><div class="e"><span>Freeport · New York</span><span>Drop 001 · Port of Entry · 11 Feb 2027</span></div>'
            f'<div class="st">{stamp_svg(360, 165, "NEW YORK", "FREEPORT", "DECLARED", -6, 0.95)}</div>'
            f'<div class="h">Goods from everywhere,<br>declared in New York.</div>'
            f'<div class="l">Six pieces · one ink · every reference on the label · designed by a model, cleared by a person</div></div>')
    return write("og.html", doc("OG", css, body, 1200, 630)), 1200, 630


def email_header():
    css = (".w{position:absolute;inset:0;padding:50px 60px;box-sizing:border-box;display:flex;align-items:center;justify-content:space-between}"
           ".h{font:900 92px/.92 var(--display);letter-spacing:-.04em;text-transform:uppercase}"
           ".h small{display:block;font:500 22px/1.5 var(--mono);letter-spacing:.14em;color:var(--mute);margin-top:18px}")
    body = (f'<div class="w"><div class="h">Port of entry<small>Drop 001 · six pieces · one ink · 11 February 2027</small></div>'
            f'{stamp_svg(380, 180, "FREEPORT · NEW YORK", "CLEARED", "001 · FEB 2027", -5, 0.95)}</div>')
    return write("email-header.html", doc("Email header", css, body, 1200, 400)), 1200, 400


def holding_page():
    css = """
html,body{width:auto;height:auto;overflow:auto}
.page{max-width:1080px;margin:0 auto;padding:64px 32px 96px;box-sizing:border-box}
.e{font:500 15px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--mute);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px}
h1{margin:56px 0 0;font:900 clamp(56px,10vw,132px)/.92 var(--display);letter-spacing:-.04em;text-transform:uppercase}
.lede{margin:32px 0 0;font:500 clamp(20px,2.4vw,28px)/1.35 var(--display);max-width:760px;color:var(--ink)}
.form{margin:48px 0 0;border:2px solid var(--ink);display:grid;grid-template-columns:240px 1fr;font:400 18px/1.4 var(--mono)}
.form div{padding:16px 20px;border-bottom:2px solid var(--ink)}
.form div:nth-child(odd){border-right:2px solid var(--ink);background:var(--field);color:var(--mute);text-transform:uppercase;letter-spacing:.1em;font-size:14px}
.form div:nth-last-child(-n+2){border-bottom:0}
.list{margin:56px 0 0;border:3px solid var(--stamp);padding:36px 40px;max-width:640px}
.list h2{margin:0;font:900 36px/1 var(--display);text-transform:uppercase;letter-spacing:-.02em}
.list p{margin:14px 0 24px;font:400 18px/1.5 var(--mono);color:var(--mute)}
.list .ph{border:2px dashed var(--mute);padding:22px;font:500 14px/1.5 var(--mono);color:var(--mute);text-transform:uppercase;letter-spacing:.1em}
.foot{margin-top:80px;padding-top:20px;border-top:2px solid var(--ink);font:500 14px/1.6 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px}
@media (max-width:640px){.form{grid-template-columns:1fr}.form div:nth-child(odd){border-right:0}}
"""
    body = f"""<div class="page">
<div class="e"><span>Freeport · New York</span><span>Drop 001 · Port of Entry · opens 11 February 2027, 11:00</span></div>
<h1>Goods from everywhere, declared in New York.</h1>
<p class="lede">Six pieces, one red ink, printed in New York. Every reference on every piece is listed on a woven label at the hem, with where it came from.</p>
<div class="form">
  <div>Port</div><div>New York, NY</div>
  <div>Carrier</div><div>Freeport · High Tide Studios</div>
  <div>Declarant</div><div>A model</div>
  <div>Cleared by</div><div>A person</div>
  <div>Opens</div><div>Thursday 11 February 2027, 11:00 New York</div>
</div>
<div class="list">
  <h2>The list hears first.</h2>
  <p>One email an hour before the shop opens, with the link. Nothing else, ever.</p>
  <!-- Squarespace: replace this placeholder with a Newsletter Block connected to the "Freeport drop list" mailing list.
       Field: email only. Button text: "Join the list". Disclaimer text: "One email, an hour early." -->
  <div class="ph">Newsletter block goes here · email only · button: Join the list</div>
</div>
<div class="foot"><span>Designed by a model · Cleared by a person</span><span>Printed in New York</span></div>
</div>"""
    return write("holding-page.html", doc("Freeport · Port of Entry", css, body, 1080, 1400)), 1080, 1400


def launch_email():
    # Table-based, inline styles, 600 px: the only layout that survives mail clients.
    pieces = [("001-03", "Declaration tee", "$62"), ("001-04", "Stud tee", "$64"),
              ("001-05", "Manifest long sleeve", "$85"), ("001-06", "Bonded hoodie", "$150")]
    rows = "".join(
        f'<tr><td style="padding:10px 0;border-top:1px solid {INK};font:14px/1.4 Menlo,Consolas,monospace;color:{INK}">{no}</td>'
        f'<td style="padding:10px 0;border-top:1px solid {INK};font:14px/1.4 Menlo,Consolas,monospace;color:{INK}">{name}</td>'
        f'<td align="right" style="padding:10px 0;border-top:1px solid {INK};font:14px/1.4 Menlo,Consolas,monospace;color:{INK}">{price}</td></tr>'
        for no, name, price in pieces)
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Port of entry · six pieces · one ink</title></head>
<body style="margin:0;background:{PAPER}">
<!-- Preheader --><div style="display:none;max-height:0;overflow:hidden">Drop 001 is cleared. Shop opens Thursday 11:00 New York.</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{PAPER}"><tr><td align="center" style="padding:32px 16px">
<table role="presentation" width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%">
  <tr><td><img src="email-header.png" width="600" alt="Port of entry. Drop 001, six pieces, one ink, 11 February 2027." style="display:block;width:100%;height:auto;border:0"></td></tr>
  <tr><td style="padding:32px 0 0;font:700 28px/1.15 'Helvetica Neue',Helvetica,Arial,sans-serif;color:{INK}">Drop 001 is cleared.</td></tr>
  <tr><td style="padding:16px 0 0;font:17px/1.5 'Helvetica Neue',Helvetica,Arial,sans-serif;color:{INK}">Six pieces, one red ink, printed in New York. Every reference on every piece is listed on a woven label at the hem, with where it came from.</td></tr>
  <tr><td style="padding:24px 0 0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0">{rows}
    <tr><td colspan="3" style="border-top:1px solid {INK}"></td></tr></table></td></tr>
  <tr><td style="padding:20px 0 0;font:14px/1.5 Menlo,Consolas,monospace;color:{MUTE}">Runs are 100 to 150 a piece. The shop opens Thursday 11 February at 11:00 New York time. This email is your hour early.</td></tr>
  <tr><td style="padding:28px 0 0"><a href="https://hightidestudios.com/freeport" style="display:inline-block;background:{RED};color:{PAPER};font:700 16px/1 'Helvetica Neue',Helvetica,Arial,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:16px 24px;text-decoration:none;border-radius:4px">Enter the port</a></td></tr>
  <tr><td style="padding:36px 0 0;font:12px/1.6 Menlo,Consolas,monospace;color:{MUTE};text-transform:uppercase;letter-spacing:.1em">Designed by a model · Cleared by a person<br>Freeport · goods from everywhere, declared in New York<br><a href="{{{{unsubscribe}}}}" style="color:{MUTE}">Unsubscribe</a></td></tr>
</table></td></tr></table></body></html>"""
    return write("launch-email.html", html), 600, 900


def main():
    os.makedirs(OUT, exist_ok=True)
    jobs = [avatar(), og(), email_header(), holding_page(), launch_email()]
    for beat, word in [("Declaration", "DECLARED"), ("Bonded", "BONDED"), ("Manifest", "MANIFEST"), ("Cleared", "CLEARED")]:
        jobs.append(highlight(beat, word))
    for path, w, h in jobs:
        print("wrote", os.path.relpath(path, ROOT))
        if "--render" in sys.argv:
            fa.render(path, path.replace(".html", ".png"), w, h)


if __name__ == "__main__":
    main()
