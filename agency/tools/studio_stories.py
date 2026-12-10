#!/usr/bin/env python3
"""Studio launch-week Instagram stories: six 1080 x 1920 frames, posted by hand.

    python3 tools/studio_stories.py            # HTML to marketing/instagram/assets/stories/
    python3 tools/studio_stories.py --render   # also the PNGs

Stories cannot be posted by API (brand/sizes.md), so these are files for
Leo's phone, for the account's first week (from 6 January 2027). The top
250 px and bottom 300 px stay clear for the story UI; a dashed box marks
where the link or question sticker goes in the app. Studio template and
voice: plain, specific, dry; the AI part said first.

Frames
  01-hello          who we are, the AI part in the first line
  02-how-a-job-runs the four steps
  03-two-routes     the rule: two routes, one taken through
  04-ask-us         the question sticker: send a photo of your sign
  05-the-folder     the studio fits in a folder (the 15 Jan post, as a story)
  06-three-jobs     drop graphic, capsule, pop-up; link sticker to the site
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import studio_posts as sp  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
OUT = os.path.join(ROOT, "marketing", "instagram", "assets", "stories")
W, H = 1080, 1920
SAFE_TOP, SAFE_BOTTOM = 250, 300
STICKER_TOP = H - SAFE_BOTTOM - 210   # the dashed box clears the rule line

CSS = sp.CSS + f"""
html,body {{ height:{H}px; }}
.post {{ height:{H}px; padding:{SAFE_TOP + 90}px 90px {SAFE_BOTTOM}px; }}
.foot {{ bottom:{SAFE_BOTTOM + 10}px; }}
.rule {{ bottom:{SAFE_BOTTOM + 66}px; }}
.sticker {{ position:absolute; left:90px; right:90px; height:110px; border:3px dashed var(--muted); border-radius:16px;
  display:flex; align-items:center; justify-content:center; font:500 22px/1 var(--label); letter-spacing:.08em;
  text-transform:uppercase; color:var(--muted); }}
.steps {{ margin:50px 0 0; padding:0; list-style:none; }}
.steps li {{ display:grid; grid-template-columns:110px 1fr; gap:16px; padding:26px 0; border-top:2px solid var(--ink); font:400 34px/1.3 var(--text); }}
.steps li:last-child {{ border-bottom:2px solid var(--ink); }}
.steps b {{ font:700 30px/1.3 var(--display); color:var(--accent); }}
.routes {{ display:flex; gap:24px; margin-top:50px; }}
.routes div {{ flex:1; aspect-ratio:3/4; border:3px solid var(--ink); display:flex; align-items:flex-end; padding:24px; box-sizing:border-box; font:700 40px/1.1 var(--display); }}
.routes div.x {{ color:var(--muted); border-color:var(--muted); border-style:dashed; }}
.tree {{ margin-top:50px; font:500 30px/1.5 var(--label); white-space:pre; }}
.tree b {{ color:var(--accent); font-weight:500; }}
"""


def frame(label, body, sticker=None, count=""):
    html = sp.page(label, body, count).replace(sp.CSS, CSS)
    # after the post's composition rules: content stops above the sticker box and the story UI
    html = html.replace("</style>", f".post {{ padding-bottom:{H - STICKER_TOP + 50}px; }} .reel .post {{ padding-bottom:{H - STICKER_TOP + 50}px; }} .hook {{ font-size:124px; }} .hook.s {{ font-size:100px; }}</style>", 1)
    if sticker:
        html = html.replace('<div class="rule">', f'<div class="sticker" style="top:{STICKER_TOP}px">{sticker}</div><div class="rule">', 1)
    return html


def frames():
    f = []
    f.append(("01-hello", frame("High Tide Studios · 01", sp.hook("A model drafts. A <em>person</em> decides.")
             + sp.body("A design studio in New York. The research, the options, the artwork and the copy are drafted by an AI model. What is shown, printed, sent or signed is decided by a person. Nothing leaves without that signature."),
             "Link sticker here · the about page")))
    f.append(("02-how-a-job-runs", frame("How a job runs · 02", sp.hook("Four steps.", small=True)
             + '<ol class="steps"><li><b>01</b>You send a brief. One page is enough.</li><li><b>02</b>A model reads it and the market, and draws two routes.</li><li><b>03</b>A person throws one out and takes the other through.</li><li><b>04</b>You get files a printer or a builder can use.</li></ol>')))
    f.append(("03-two-routes", frame("The rule · 03", sp.hook("Two routes. <em>One</em> taken through.", small=True)
             + '<div class="routes"><div class="x">Route A</div><div>Route B</div></div>'
             + sp.body("We always show two and say which we prefer and why. Then one is finished. Never three, never one."))))
    f.append(("04-ask-us", frame("Ask us · 04", sp.hook("Your sign is fine. The <em>contrast</em> is not.", small=True)
             + sp.body("Grey on light grey vanishes on the street. Send a photo of your sign and we will tell you in one line what we would change."),
             "Question sticker here · send a photo of your sign")))
    f.append(("05-the-folder", frame("The studio · 05", sp.hook("Our whole studio fits in a folder.", small=True)
             + '<pre class="tree">brief.md\nbrand/\nclients/\nmarketing/<b>instagram/queue/</b>\nstore/catalog.yaml\nresearch/\ngoals/</pre>'
             + sp.body("Text files in one repository. A model designs, writes and schedules from them. A person approves everything that leaves."))))
    f.append(("06-three-jobs", frame("Three jobs · 06", sp.hook("Drop graphic. Capsule. Pop-up.", small=True)
             + '<ol class="steps"><li><b>01</b>One to three graphics for a tee or hoodie, print-ready, with placement and ink.</li><li><b>02</b>A small collection that looks like one thing, plus the pictures that launch it.</li><li><b>03</b>A weekend shop or a booth, with one thing for people to do.</li></ol>',
             "Link sticker here · the services page")))
    # Drop week, February: the studio account points at its own label (the rules it sells, tested on itself).
    f.append(("07-our-label", frame("Our label · 07", sp.hook("The rules, tested on <em>ourselves</em>.", small=True)
             + sp.body("Today our own label opens its first drop: four pieces, one ink, every reference declared on the label. The same rules we sell to clients, run on our own money first."),
             "Link sticker here · the label's shop")))
    f.append(("08-customs-desk", frame("This weekend · 08", sp.hook("A desk, a stamp, a ledger.", small=True)
             + '<ol class="steps"><li><b>01</b>Tell the officer one thing you are wearing that came from somewhere else.</li><li><b>02</b>It goes in the ledger with its coordinates.</li><li><b>03</b>Your card is stamped. You keep it.</li></ol>'
             + sp.body("A pop-up with one thing to do. Address and hours on the label\'s account."),
             "Link sticker here · the label\'s account")))
    f.append(("09-what-we-learned", frame("Two weeks on · 09", sp.hook("What a drop <em>teaches</em>.", small=True)
             + sp.body("Three things we learned running our own drop, in one post on the feed: what sold, what the label did, what we would change. Numbers included; a model counted, a person checked."),
             "Link sticker here · the post")))
    return f


def main():
    os.makedirs(OUT, exist_ok=True)
    for slug, html in frames():
        src = os.path.join(OUT, slug + ".html")
        with open(src, "w", encoding="utf-8") as fh:
            fh.write(html)
        print("wrote", os.path.relpath(src, ROOT))
        if "--render" in sys.argv:
            sp.render(src, os.path.join(OUT, slug + ".png"), W, H)


if __name__ == "__main__":
    main()
