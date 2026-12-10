#!/usr/bin/env python3
"""Generate the studio's first 12 Instagram posts: queue files + rendered assets.

    python3 tools/studio_posts.py           # queue files + HTML pages
    python3 tools/studio_posts.py --render  # also 1080 x 1350 PNGs (reel covers 1080 x 1920)

The list is section 5 of research/2026-12-10-ideation.md, in pillar rotation
(no pillar twice in a row). Layout and palette come from brand/post-template.html
("paper" direction). Captions follow CLAUDE.md: hook under eight words, one idea,
one ask, no hype, no exclamation marks. Everything is written as draft.

Outputs
  marketing/instagram/queue/YYYY-MM-DD-<slug>.md
  marketing/instagram/assets/<slug>.html / .png   (carousels: <slug>-N)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
QUEUE = os.path.join(ROOT, "marketing", "instagram", "queue")
ASSETS = os.path.join(ROOT, "marketing", "instagram", "assets")

W, H = 1080, 1350
TAGS = {
    "teach": "#smallbusinessdesign #branding #typography #designtips #shoplocal",
    "process": "#designprocess #illustrator #adobeillustrator #graphicdesign #designstudio",
    "work": "#branding #brandidentity #graphicdesign #smallbusiness #newyorkdesign",
    "studio": "#designstudio #newyork #graphicdesign #aidesign #studiolife",
    "offer": "#branding #smallbusiness #brandidentity #squarespace #shopify",
}

CSS = """
:root { --w:1080px; --h:1350px; --margin:90px; --ink:#141414; --paper:#f4efe6; --accent:#d8321f; --muted:#7a756d;
  --display:"Helvetica Neue",Helvetica,Arial,sans-serif; --text:Georgia,"Times New Roman",serif; --label:"SF Mono",Menlo,Consolas,monospace; }
html,body { margin:0; width:var(--w); height:var(--h); background:var(--paper); color:var(--ink); }
.post { position:relative; width:var(--w); height:var(--h); padding:var(--margin); box-sizing:border-box; display:flex; flex-direction:column; overflow:hidden; }
.label { font:500 22px/1 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); display:flex; justify-content:space-between; }
.hook { font:700 92px/1.02 var(--display); letter-spacing:-.02em; margin:36px 0 0; }
.hook.s { font-size:76px; }
.hook em { font-style:normal; color:var(--accent); }
.body { font:400 32px/1.35 var(--text); margin:36px 0 0; max-width:840px; }
.fig { margin:44px 0 0; }
.foot { position:absolute; left:var(--margin); right:var(--margin); bottom:var(--margin); display:flex; justify-content:space-between; align-items:flex-end; }
.foot .brand { font:700 26px/1 var(--display); letter-spacing:-.01em; }
.rule { position:absolute; left:var(--margin); right:var(--margin); bottom:calc(var(--margin) + 56px); height:3px; background:var(--accent); }
.cards { display:flex; gap:24px; }
.card { flex:1; aspect-ratio:1/1; display:flex; align-items:center; justify-content:center; font:700 44px/1.1 var(--display); text-align:center; padding:24px; box-sizing:border-box; }
.bad { background:#d9d9d9; color:#b8b8b8; }
.good { background:var(--paper); color:var(--ink); outline:3px solid var(--ink); outline-offset:-3px; }
.cap { font:500 20px/1.3 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); margin-top:14px; }
.list { margin:40px 0 0; padding:0; list-style:none; font:400 34px/1.3 var(--text); }
.list li { display:grid; grid-template-columns:130px 1fr; gap:16px; padding:22px 0; border-top:2px solid var(--ink); }
.list li:last-child { border-bottom:2px solid var(--ink); }
.list b { font:700 30px/1.3 var(--display); color:var(--accent); }
.big { font:700 200px/.9 var(--display); letter-spacing:-.05em; margin:40px 0 0; }
.big small { display:block; font:500 24px/1.3 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); margin-top:18px; }
.grid9 { display:grid; grid-template-columns:repeat(3,1fr); gap:14px; width:600px; }
.grid9 div { aspect-ratio:4/5; background:#e4ddd0; display:flex; align-items:center; justify-content:center; font:700 22px/1 var(--label); color:var(--muted); }
.grid9 .a { background:var(--ink); color:var(--paper); }
.grid9 .b { background:var(--accent); color:var(--paper); }
.listing { border:3px solid var(--ink); padding:30px; width:900px; box-sizing:border-box; font:400 22px/1.35 var(--text); }
.listing .ph { height:380px; background:#e4ddd0; display:flex; align-items:center; justify-content:center; font:500 18px/1 var(--label); color:var(--muted); letter-spacing:.08em; }
.listing h3 { margin:18px 0 6px; font:700 26px/1.15 var(--display); }
.listing .price { font:700 22px/1 var(--display); margin-top:10px; }
.wm { font:700 110px/1 var(--display); letter-spacing:-.04em; margin:0; }
.ser { font:400 110px/1 var(--text); letter-spacing:-.02em; margin:0; }
.mono { font:500 60px/1 var(--label); margin:0; }
.gap { display:flex; gap:0; align-items:flex-end; height:300px; margin-top:44px; }
.gap div { background:var(--ink); }
.gap .g { background:var(--accent); opacity:.35; }
.center { text-align:center; }
.offer { border:3px solid var(--ink); padding:40px 44px; margin-top:44px; }
.offer h2 { margin:0; font:700 56px/1 var(--display); letter-spacing:-.02em; }
.offer .price { font:700 56px/1 var(--display); color:var(--accent); margin-top:10px; }
.offer ul { margin:26px 0 0; padding:0; list-style:none; font:400 30px/1.4 var(--text); }
.offer li:before { content:"— "; color:var(--accent); }
.reel .post { height:1920px; padding-top:375px; }
.reel .foot { bottom:465px; }
.reel .rule { bottom:521px; }
.label { color:var(--ink); }
.post:not(:has(.hook)) > .label + * { margin-top:auto; }
.post:not(:has(.hook)) > :has(+ .rule) { margin-bottom:auto; }
"""

# Composition routes (design pass, 10 Dec 2026; research/2026-12-10-design-critique.md).
# The old frame stacked everything from the top and left the lower half empty.
# A, the default: hook at the top, everything else set from the foot rule upward, so the
#   frame is held at both ends and the gap between them is the pause before the point.
# B, kept for comparison (--route b): everything scaled up, the content group centred in
#   the space under the hook. Rendered to brand/samples/routes/studio-b/.
ROUTES = {
    "a": """
.post { padding-bottom:214px; }
.hook { font-size:104px; line-height:1; }
.hook.s { font-size:84px; }
.hook + * { margin-top:auto; }
.post > .hook:nth-last-child(3) { font-size:132px; margin-top:auto; margin-bottom:auto; }
.body { font-size:36px; line-height:1.32; }
.list { font-size:36px; }
.cap { font-size:22px; color:var(--ink); }
.offer h2 { font-size:68px; }
.offer .price { font-size:96px; letter-spacing:-.03em; margin-top:14px; }
.offer ul { font-size:32px; }
.reel .post { padding-bottom:620px; }
""",
    "b": """
.post { padding-bottom:200px; }
.hook { font-size:112px; line-height:.98; }
.hook.s { font-size:92px; }
.hook + * { margin-top:auto; }
.post > :has(+ .rule) { margin-bottom:auto; }
.post > .hook:nth-last-child(3) { font-size:150px; margin-top:auto; }
.body { font-size:38px; line-height:1.3; }
.list { font-size:38px; }
.list b { font-size:34px; }
.cap { font-size:24px; color:var(--ink); }
.offer h2 { font-size:76px; }
.offer .price { font-size:110px; letter-spacing:-.03em; margin-top:14px; }
.offer ul { font-size:36px; }
.cards .card { aspect-ratio:auto; height:330px; }
.reel .post { padding-bottom:560px; }
""",
}
ROUTE = sys.argv[sys.argv.index("--route") + 1] if "--route" in sys.argv else "a"


def page(label, body, count="", reel=False):
    cls = "reel" if reel else ""
    size = "html,body{height:1920px}" if reel else ""
    return f"""<!doctype html><html lang="en" data-theme="paper"><head><meta charset="utf-8"><title>{label}</title>
<style>{CSS}{ROUTES[ROUTE]}{size}</style></head><body class="{cls}"><div class="post">
<div class="label"><span>{label}</span><span>{count}</span></div>{body}
<div class="rule"></div><div class="foot"><div class="brand">HIGH TIDE STUDIOS</div><div class="label">New York</div></div>
</div></body></html>"""


def hook(t, small=False):
    return f'<h1 class="hook{" s" if small else ""}">{t}</h1>'


def body(t):
    return f'<p class="body">{t}</p>'


def posts():
    P = []
    # 1 Teach: contrast (already queued by hand; regenerated here for one source)
    P.append(dict(date="2027-01-06", slug="teach-contrast", pillar="teach", fmt="single",
        pages=[page("Teach · 01", hook("Your sign is fine.<br>The <em>contrast</em> is not.") +
            '<div class="fig cards"><div class="card bad">OPEN<br>DAILY</div><div class="card good">OPEN<br>DAILY</div></div>' +
            body("Grey on light grey reads fine on your screen and vanishes on the street. Dark ink on a warm paper tone fixes most of it without touching the logo."))],
        alt="Two versions of the same shop sign reading Open Daily, one grey on light grey, one near-black on cream with a dark outline.",
        caption="Your sign is fine. The contrast is not.\n\nGrey on light grey reads fine on your screen and vanishes on the street. Dark ink on a warm paper tone fixes most of it without touching the logo.\n\nSend me a photo of yours and I'll tell you in one line what I'd change."))

    # 2 Process: the Gap Tool reel (cover only; video to record)
    gap = '<div class="fig gap"><div style="width:220px;height:300px"></div><div class="g" style="width:80px;height:300px"></div><div style="width:300px;height:300px"></div><div class="g" style="width:80px;height:300px"></div><div style="width:220px;height:300px"></div></div>'
    P.append(dict(date="2027-01-08", slug="process-gap-tool", pillar="process", fmt="reel", reel=True,
        pages=[page("Process · 02", hook("InDesign has a <em>gap tool</em>.<br>Illustrator did not.") + gap +
            body("So we built one. Drag the space between objects and the neighbours resize. Fifteen seconds, no script."), reel=True)],
        alt="Five black blocks in a row with two red gaps between them, under the words InDesign has a gap tool, Illustrator did not.",
        caption="InDesign has a gap tool. Illustrator did not.\n\nSo we built one. Drag the space between two objects and the neighbours resize to keep the layout. Fifteen seconds, no script to run.\n\nWant it? Say so below."))

    # 3 Work: Extra Butter, the Metrocard Tee (from the studio's capabilities deck; text only until Leo clears photos)
    chest = ('<div class="fig" style="display:flex;justify-content:center"><svg width="520" height="420" viewBox="0 0 520 420">'
             '<path d="M150 40 L210 20 Q260 70 310 20 L370 40 L440 110 L390 160 L370 140 L370 400 L150 400 L150 140 L130 160 L80 110 Z" fill="none" stroke="#141414" stroke-width="4"/>'
             '<rect x="196" y="150" width="58" height="36" fill="#d8321f"/></svg></div>')
    P.append(dict(date="2027-01-11", slug="work-metrocard-tee", pillar="work", fmt="carousel",
        pages=[page("Work · 03", hook("A fare card,<br>printed <em>small</em>."), "1 / 3"),
               page("Work · 03 · Extra Butter", chest + body("The store's name set as a transit fare card, printed small on the chest. Tee and baby tee in navy, antique white and light blue. Summer 2026."), "2 / 3"),
               page("Work · 03 · the caption", '<p class="body" style="font-size:52px;line-height:1.2;margin-top:60px;max-width:900px">\u201cGonna tell our kids this was city currency.\u201d</p><div class="cap">Extra Butter, 17 August 2026</div>' +
                    body("A mundane object as structure, pushed to where people want to wear it. The method we use for every graphic."), "3 / 3")],
        alt="Three slides: the words A fare card, printed small; a line drawing of a tee with a small red rectangle at the chest; and the quote Gonna tell our kids this was city currency.",
        caption="A fare card, printed small.\n\nFor Extra Butter, New York: the store's name set as a transit fare card on the chest of a tee and a baby tee. Navy, antique white, light blue. Summer 2026.\n\nOne mundane object, treated as structure, is most of what a good drop graphic is.",
        note="client work on the studio feed: Leo confirms Extra Butter may be named and whether their product photo may replace the drawing\n"))

    # 4 Teach: one typeface
    P.append(dict(date="2027-01-13", slug="teach-one-typeface", pillar="teach", fmt="single",
        pages=[page("Teach · 04", hook("One typeface<br>is <em>enough</em>.") +
            '<ul class="list"><li><b>01</b>Pick one family with a bold and a regular.</li><li><b>02</b>Headlines bold, everything else regular.</li><li><b>03</b>Size and spacing do the rest.</li></ul>' +
            body("Two typefaces is a decision you have to make right. One is a decision you only make once."))],
        alt="The words One typeface is enough, then a three-step list on picking one family and using weight and size for hierarchy.",
        caption="One typeface is enough.\n\nPick one family with a bold and a regular. Headlines bold, everything else regular. Size and spacing do the rest. Two typefaces is a decision you have to make right; one is a decision you make once.\n\nReply with your brand's typeface and I'll say if it carries."))

    # 5 Studio: the repo
    P.append(dict(date="2027-01-15", slug="studio-the-folder", pillar="studio", fmt="single",
        pages=[page("Studio · 05", hook("Our whole studio<br>fits in a <em>folder</em>.", small=True) +
            '<pre class="fig" style="font:500 26px/1.5 var(--label);margin-top:40px">agency/\n  CLAUDE.md        the standing brief\n  brand/           colours, type, templates\n  clients/         one folder each\n  marketing/       the post queue\n  store/           catalog.yaml\n  research/        dated, with sources\n  goals/           quarter, weekly, decisions</pre>' +
            body("Designs, research and schedules are made by a model. A person approves everything that leaves the folder."))],
        alt="A folder tree listing the studio's files: brief, brand, clients, marketing, store, research, goals.",
        caption="Our whole studio fits in a folder.\n\nBrief, brand, clients, post queue, store catalog, research, goals: text files in one repository. A model designs, writes and schedules from them. A person approves everything that leaves.\n\nAsk us anything about how it runs."))

    # 6 Offer: Launch Kit
    P.append(dict(date="2027-01-18", slug="offer-launch-kit", pillar="offer", fmt="single",
        pages=[page("Offer · 06", hook("A store, a look,<br>twelve posts. <em>14 days.</em>", small=True) +
            '<div class="offer"><h2>Launch Kit</h2><div class="price">$4,500</div><ul><li>Wordmark, palette, type, one-page guide</li><li>Squarespace set-up, 12 products, photo template</li><li>12 posts, scheduled</li><li>One launch email</li></ul></div>')],
        alt="An offer card for the Launch Kit at 4,500 dollars listing the wordmark and guide, Squarespace set-up for twelve products, twelve posts and a launch email.",
        caption="A store, a look, twelve posts. Fourteen days.\n\nThe Launch Kit is everything a small brand needs to open: identity, a Squarespace store with twelve products, twelve scheduled posts and the launch email. Fixed price, fixed calendar.\n\nTwo slots in February. Link in bio."))

    # 7 Process: feed grid carousel
    def grid(pattern):
        cells = "".join(f'<div class="{c}">{i + 1:02d}</div>' for i, c in enumerate(pattern))
        return f'<div class="fig grid9">{cells}</div>'
    P.append(dict(date="2027-01-20", slug="process-feed-grid", pillar="process", fmt="carousel",
        pages=[page("Process · 07", hook("Plan the <em>grid</em>,<br>then the posts."), "1 / 3"),
               page("Process · 07", grid(["", "a", "", "a", "", "a", "", "a", ""]) + body("Alternate: text post, picture post. The feed reads as a pattern at a glance."), "2 / 3"),
               page("Process · 07", grid(["b", "", "", "", "b", "", "", "", "b"]) + body("Or a diagonal of one accent colour. Three accent posts in nine, never adjacent."), "3 / 3")],
        alt="Three slides: a headline, then two nine-post grids showing an alternating pattern and a diagonal accent pattern.",
        caption="Plan the grid, then the posts.\n\nNine posts show at once on a profile. Decide the pattern first: alternate text and picture, or one accent colour on a diagonal. Then write to the slots.\n\nSave this for your next content month."))

    # 8 Teach: three photos
    P.append(dict(date="2027-01-22", slug="teach-three-photos", pillar="teach", fmt="single",
        pages=[page("Teach · 08", hook("Every product page<br>needs <em>three</em> photos.", small=True) +
            '<ul class="list"><li><b>01</b>The object alone, on paper, straight on.</li><li><b>02</b>The object in a hand or on a body, for scale.</li><li><b>03</b>The detail that costs the money.</li></ul>' +
            body("Anything after three is a choice. Anything under three is a question the buyer has to ask."))],
        alt="The words Every product page needs three photos, then a list: the object alone, the object for scale, the detail that costs the money.",
        caption="Every product page needs three photos.\n\nThe object alone on paper, straight on. The object in a hand or on a body for scale. The detail that costs the money. Under three, the buyer has a question; over three is a choice.\n\nTag a shop that nails it."))

    # 9 Work: wordmark in five slides
    P.append(dict(date="2027-01-25", slug="process-wordmark-five-slides", pillar="process", fmt="carousel",
        pages=[page("Process · 09", hook("A wordmark,<br>brief to final.<br><em>Five</em> slides."), "1 / 5"),
               page("Process · 09 · brief", '<div class="fig"><p class="big">1979<small>The year it wants to look like</small></p></div>' + body("Brief: a bakery, two owners, open since 2019. Wants to look like it has been there since 1979."), "2 / 5"),
               page("Process · 09 · options", '<div class="fig"><p class="wm">MARLOW</p><p class="ser" style="margin-top:30px">Marlow</p><p class="mono" style="margin-top:40px">MARLOW BAKES</p></div>' + body("Three routes: grotesque caps, a serif, a mono. One of these is obviously theirs."), "3 / 5"),
               page("Process · 09 · final", '<div class="fig"><p class="ser" style="font-size:150px">Marlow</p><div class="cap">Est. 2019 · Greenpoint</div></div>' + body("The serif, tightened, with a line of mono underneath for the facts."), "4 / 5"),
               page("Process · 09 · in use", '<div class="fig cards"><div class="card good" style="font-family:var(--text);font-weight:400;font-size:60px">Marlow</div><div class="card" style="background:var(--ink);color:var(--paper);font-family:var(--text);font-weight:400;font-size:60px">Marlow</div></div>' + body("On paper and in reverse. Nothing else needed."), "5 / 5")],
        alt="Five slides: a headline, a one-line brief for a bakery, three wordmark routes in caps, serif and mono, the chosen serif wordmark, and the wordmark on light and dark.",
        caption="A wordmark, brief to final. Five slides.\n\nA bakery that wants to look forty years older than it is. Three routes, one obvious answer, one line of facts underneath. The bakery is a sample brief we wrote to show the method, not a client.\n\nBrand Sprint does this in seven days. Link in bio."))

    # 10 Studio: tool we use daily
    P.append(dict(date="2027-01-27", slug="studio-daily-tool", pillar="studio", fmt="single",
        pages=[page("Studio · 10", hook("The tool we<br>use <em>every</em> day.", small=True) + gap +
            body("Illustrator, plus the gap tool we wrote for it. Spacing is most of layout; this makes spacing a drag instead of arithmetic."))],
        alt="Five black blocks with two red gaps under the words The tool we use every day.",
        caption="The tool we use every day.\n\nIllustrator, plus the gap tool we wrote for it. Spacing is most of layout, and this turns spacing into a drag instead of arithmetic.\n\nAsk us for it."))

    # 11 Teach: stop centring
    P.append(dict(date="2027-01-29", slug="teach-stop-centring", pillar="teach", fmt="single",
        pages=[page("Teach · 11", hook("Stop <em>centring</em><br>everything.") +
            '<div class="fig cards"><div class="card bad center" style="font-size:28px;line-height:1.3">OPEN DAILY<br>8 TO 6<br>EST. 2019<br>COFFEE</div><div class="card good" style="font-size:28px;line-height:1.3;text-align:left;align-items:flex-start;justify-content:flex-start">OPEN DAILY<br>8 TO 6<br>EST. 2019<br>COFFEE</div></div>' +
            body("Centred text has no edge to read along. Set it left, line it up with something, and it looks designed."))],
        alt="Two cards with the same four lines of text, one centred in grey, one set left in black with a clear edge.",
        caption="Stop centring everything.\n\nCentred text has no edge for the eye to come back to. Set it left, line it up with one other thing on the page, and it reads as designed.\n\nTry it on your next story."))

    # 12 Offer: Brand Sprint
    P.append(dict(date="2027-02-01", slug="offer-brand-sprint", pillar="offer", fmt="single",
        pages=[page("Offer · 12", hook("A brand in<br><em>seven</em> days.") +
            '<div class="offer"><h2>Brand Sprint</h2><div class="price">$1,800</div><ul><li>One discovery call</li><li>Wordmark, palette, type</li><li>One-page guide</li><li>Three post templates</li></ul></div>')],
        alt="An offer card for the Brand Sprint at 1,800 dollars listing a discovery call, wordmark, palette and type, a one-page guide and three post templates.",
        caption="A brand in seven days.\n\nThe Brand Sprint: one call, then a wordmark, palette, type, a one-page guide and three post templates, in a week. Fixed price.\n\nThree slots in February. Link in bio."))
    # 13 Work: adidas x Runner's World, Clubhouse NYC (numbers from the studio's capabilities deck)
    P.append(dict(date="2027-02-03", slug="work-clubhouse-numbers", pillar="work", fmt="single",
        pages=[page("Work · 13", hook("Three days.<br><em>33,000</em> samples.", small=True) +
            '<ul class="list"><li><b>450+</b>guests a day</li><li><b>174</b>videos made in the booth</li><li><b>19,448</b>estimated social impressions</li></ul>' +
            body("adidas with Runner's World, Clubhouse NYC, 2023: talks, product trials, a locker wall and a video booth. We designed the space and everything in it."))],
        alt="A numbers card: three days, 33,000 samples; 450 plus guests a day; 174 videos made in the booth; 19,448 estimated social impressions; for the adidas and Runner's World Clubhouse in New York, 2023.",
        caption="Three days. 33,000 samples.\n\nadidas with Runner's World, Clubhouse NYC, 2023. Talks, product trials, a locker wall and a video booth; 450-plus guests a day, 174 videos made in the booth.\n\nA pop-up is a layout, fixtures, signage and one thing for people to do. We do the whole set.",
        note="client work on the studio feed: Leo confirms the numbers may be posted and whether event photos may be used\n"))

    # 14 Process: three questions before anything is printed
    P.append(dict(date="2027-02-10", slug="process-before-you-print", pillar="process", fmt="single",
        pages=[page("Process · 14", hook("Three questions<br>before you <em>print</em>.", small=True) +
            '<ul class="list"><li><b>01</b>How many inks? One is cheaper, and usually better.</li><li><b>02</b>Where exactly? Give the printer inches from the collar, not "chest".</li><li><b>03</b>What is it printed on? The blank decides the hand, the price and the sizes.</li></ul>' +
            body("Every drop graphic we deliver answers these on a one-page spec, so the printer never has to guess."))],
        alt="The words Three questions before you print, then a numbered list: how many inks, where exactly in inches, and which blank.",
        caption="Three questions before you print.\n\nHow many inks: one is cheaper and usually better. Where exactly: inches from the collar, not “chest”. What blank: it decides the hand, the price and the sizes.\n\nEvery graphic we deliver comes with that page. Ask for the template."))

    # 15 Teach: the bio is one sentence
    P.append(dict(date="2027-02-12", slug="teach-bio-one-sentence", pillar="teach", fmt="single",
        pages=[page("Teach · 15", hook("Your bio is<br>one <em>sentence</em>.") +
            '<div class="fig cards"><div class="card bad" style="font-size:26px;line-height:1.35;padding:30px">✨ Handmade with love ✨<br>Small batch • Local • Organic<br>DM for orders!!</div><div class="card good" style="font-size:26px;line-height:1.35;padding:30px;text-align:left;align-items:flex-start;justify-content:flex-start">Sourdough and coffee,<br>Park Slope.<br>Open 7 to 3, closed Monday.</div></div>' +
            body("What you sell, where you are, when you are open. Everything else goes in a post."))],
        alt="Two bio cards: one full of emoji and buzzwords, one that says sourdough and coffee, Park Slope, open 7 to 3, closed Monday.",
        caption="Your bio is one sentence.\n\nWhat you sell, where you are, when you are open. Everything else is a post, not a bio.\n\nPaste yours below and we will cut it to one line."))

    # 16 Studio: what a model drafted, what a person cut
    P.append(dict(date="2027-02-15", slug="studio-what-we-cut", pillar="studio", fmt="single",
        pages=[page("Studio · 16", hook("Drafted by a model.<br><em>Cut</em> by a person.", small=True) +
            '<ul class="list"><li><b>A</b>a client result we had not measured</li><li><b>B</b>a tee that heaped seven other brands’ logos</li><li><b>C</b>a name another label may already own</li></ul>' +
            body("Three things the model drafted this quarter and a person took out before they left the folder. The method is the point, and so is the cut."))],
        alt="The words Drafted by a model, cut by a person, then three things that were cut: an unmeasured client result, a tee heaping seven other brands' logos, a name another label may already own.",
        caption="Drafted by a model. Cut by a person.\n\nThree things that did not leave the folder this quarter: a client result we had not measured, a tee that heaped seven other brands’ logos, a name another label may already own.\n\nWe say how the work is made. Ask us anything about it."))

    # 17 Offer: a deck in three days
    P.append(dict(date="2027-02-17", slug="offer-deck", pillar="offer", fmt="single",
        pages=[page("Offer · 17", hook("A deck in<br><em>three</em> days.") +
            '<div class="offer"><h2>Deck</h2><div class="price">$600</div><ul><li>Proposal, pitch or case study</li><li>Your words, our layout</li><li>PDF and editable source</li><li>One round of changes</li></ul></div>')],
        alt="An offer card for a deck at 600 dollars: proposal, pitch or case study, your words and our layout, PDF and editable source, one round of changes.",
        caption="A deck in three days.\n\nA proposal, a pitch or a case study: your words, our layout, a PDF and the editable source, one round of changes. Fixed price.\n\nSend the brief; we send the first draft in three days."))

    # 18 Work: our own label (Freeport, Drop 001; posts only once the name has cleared)
    P.append(dict(date="2027-02-19", slug="work-our-own-label", pillar="work", fmt="carousel",
        pages=[page("Work · 18", hook("Our own label,<br>a week <em>out</em>.", small=True) +
                    body("Freeport, Drop 001: six pieces in one red ink, printed in New York, every reference declared on the label. Designed by a model, cleared by a person."), "1 / 2"),
               page("Work · 18 · Freeport", '<div class="fig" style="display:flex;justify-content:center;background:#F2F1EC"><img src="../../../brands/freeport/assets/products/001-03-back.png" style="height:640px"></div>' +
                    body("The Declaration tee, back: a twelve-inch customs form listing the whole drop. The same method we sell: a mundane object as structure."), "2 / 2")],
        alt="Two slides: the words Our own label, a week out; and the back of a white tee carrying a red customs declaration form.",
        caption="Our own label, a week out.\n\nFreeport, Drop 001 dropped last Thursday: six pieces, one red ink, printed in New York, every reference declared on the label. Designed by a model, cleared by a person.\n\nThe same method we sell to brands. Link in bio for what is left.",
        note="uses the Freeport name: hold until the name clears; replace the render with a sample photo\n"))
    # 23 Studio: what the model is not allowed to do (the about page's rules, in public words)
    P.append(dict(date="2027-02-24", slug="studio-not-allowed", pillar="studio", fmt="single",
        pages=[page("Studio · 23", hook("What the model is <em>not</em> allowed to do.") +
            '<ul class="list"><li><b>01</b>Pass a render off as a photograph.</li><li><b>02</b>Make a picture of a person.</li><li><b>03</b>Ship another company\'s mark without a legal path.</li><li><b>04</b>Post anything with a typo we noticed.</li></ul>' +
            body("A model drafts. A person decides what leaves, and signs it. The list is short because the rules are old."))],
        alt="The words What the model is not allowed to do, then four rules: no renders as photos, no pictures of people, no unlicensed marks, no typos.",
        caption="What the model is not allowed to do.\n\nPass a render off as a photograph. Make a picture of a person. Ship another company's mark without a legal path. Post anything with a typo we noticed.\n\nA person decides what leaves and signs it. Ask what else is on the list."))
    # 24 Studio: what the drop taught, two weeks on (counts filled from the store on 24 Feb; story 09 points here)
    P.append(dict(date="2027-02-25", slug="studio-what-a-drop-teaches", pillar="studio", fmt="single",
        pages=[page("Studio · 24", hook("What a drop <em>teaches</em>.") +
            '<ul class="list"><li><b>01</b>What sold: [piece], [n] of [n] by [date].</li><li><b>02</b>What the label did: [n] people read it back to us.</li><li><b>03</b>What we would change: [one line].</li></ul>' +
            body("Two weeks after our own label's first drop. A model counted, a person checked. The same three questions we ask after a client's launch."))],
        alt="The words What a drop teaches, then three numbered lines: what sold, what the label did, what we would change, with the counts left blank until the day.",
        caption="What a drop teaches.\n\nTwo weeks after our own label's first drop: what sold, what the label did, what we would change. [Three lines with the counts, filled on 24 February.]\n\nA model counted, a person checked. The same three questions we ask after a client's launch.",
        note="counts in brackets are filled from the store on 24 Feb; uses the Freeport name only if the name has cleared\n"))

    # March: eight studio posts, pillars rotated (teach, process, work, studio, teach, process, offer, work)
    # 25 Teach: alt text is a sentence
    P.append(dict(date="2027-03-01", slug="teach-alt-text-sentence", pillar="teach", fmt="single",
        pages=[page("Teach · 25", hook("Alt text is a<br><em>sentence</em>.") +
            '<div class="fig cards"><div class="card bad" style="font-size:26px;line-height:1.35;padding:30px">#tee #red #cotton #newyork #drop #streetwear #design #ootd</div><div class="card good" style="font-size:26px;line-height:1.35;padding:30px;text-align:left;align-items:flex-start;justify-content:flex-start">A red customs stamp on a white tee, chest, printed at actual size.</div></div>' +
            body("Say what is in the picture, for someone who cannot see it. Six words or more, no hashtags, no “image of”. It is read aloud, and it is read by search."))],
        alt="Two cards: one filled with hashtags, one with the sentence A red customs stamp on a white tee, chest, printed at actual size.",
        caption="Alt text is a sentence.\n\nSay what is in the picture for someone who cannot see it: six words or more, no hashtags, no “image of”. Screen readers read it aloud and search reads it too.\n\nEvery post we make ships with one. Paste yours below and we will rewrite it."))
    # 26 Process: contrast, measured
    P.append(dict(date="2027-03-03", slug="process-contrast-measured", pillar="process", fmt="single",
        pages=[page("Process · 26", hook("Contrast is a<br><em>number</em>.", small=True) +
            '<ul class="list"><li><b>4.5:1</b>body text on its background</li><li><b>3:1</b>large text, rules and buttons</li><li><b>16:1</b>our ink on our paper</li><li><b>4.0:1</b>our grey on our paper: large type only</li></ul>' +
            body("We measure every pair in a palette before it ships, and the sheet says which colour may sit on which. Our own grey failed small text, so it never sets small."))],
        alt="The words Contrast is a number, then four ratios: 4.5 to 1 for body text, 3 to 1 for large text and rules, 16 to 1 for the studio ink on paper, 4.0 to 1 for the grey, large type only.",
        caption="Contrast is a number.\n\n4.5:1 for body text, 3:1 for large type, rules and buttons. We measure every pair in a palette before it ships, and write down which colour may sit on which.\n\nOur own grey failed the small-text line. So it never sets small. Send two hex values and we will give you the ratio."))
    # 27 Work: the packaging we drew (Freeport; hold until the name clears)
    P.append(dict(date="2027-03-05", slug="work-packaging-forms", pillar="work", fmt="single",
        pages=[page("Work · 27", hook("The box is a<br><em>form</em> too.", small=True) +
            '<div class="fig" style="display:flex;justify-content:center;background:#F2F1EC"><img src="../../../brands/freeport/assets/packaging/contact-sheet.png" style="width:900px"></div>' +
            body("Swing tag, packing card, seal and size sticker for our own label: every piece of paper in the parcel is numbered and declared, in the same one red ink as the garment."))],
        alt="A contact sheet of five packaging pieces in red on paper: a swing tag, a packing card, a round seal sticker, a re-entered seal and a size sticker.",
        caption="The box is a form too.\n\nSwing tag, packing card, seal, size sticker: every piece of paper in the parcel is numbered like the garment and printed in the same one ink. The unboxing is the last page of the declaration.\n\nPackaging is part of every drop graphic we deliver. Ask for the kit.",
        note="uses the Freeport name and packaging: hold until the name clears; replace the renders with photos of the printed pieces\n"))
    # 28 Studio: one number from the tee data
    P.append(dict(date="2027-03-08", slug="studio-712-tees-one-number", pillar="studio", fmt="single",
        pages=[page("Studio · 28", hook("712 tees.<br>One <em>number</em>.", small=True) +
            '<ul class="list"><li><b>38%</b>print one colour</li><li><b>$65</b>the upper-quartile price</li><li><b>0</b>used a form, a stamp or a declaration as the graphic</li></ul>' +
            body("We tagged 712 graphic tees from 247 brands in December, from their product photos. The gap we found became our own label."))],
        alt="The words 712 tees, one number, then three lines: 38 percent print one colour, 65 dollars is the upper-quartile price, zero used a form, a stamp or a declaration as the graphic.",
        caption="712 tees. One number.\n\n38% print one colour. The upper quartile sells at $65. None used a form, a stamp or a declaration as the graphic.\n\nWe tag the market before we draw for it; a model counts, a person reads. We will do the same read for your category."))
    # 29 Teach: one window
    P.append(dict(date="2027-03-10", slug="teach-one-window", pillar="teach", fmt="single",
        pages=[page("Teach · 29", hook("Shoot everything<br>in one <em>window</em>.") +
            '<ul class="list"><li><b>01</b>Same window, same hour, every product</li><li><b>02</b>Lamps off: mixed light turns white to orange</li><li><b>03</b>One sheet of paper under it all</li></ul>' +
            body("Consistency reads as a brand before any logo does. Nine photos from one window look like a shop; nine from nine rooms look like a sale."))],
        alt="The words Shoot everything in one window, then three rules: same window and hour, lamps off, one sheet of paper under everything.",
        caption="Shoot everything in one window.\n\nSame window, same hour, lamps off, one sheet of paper under it all. Nine photos from one window look like a shop; nine from nine rooms look like a sale.\n\nThe cheapest brand rule there is."))
    # 30 Process: files named by date
    P.append(dict(date="2027-03-12", slug="process-named-by-date", pillar="process", fmt="single",
        pages=[page("Process · 30", hook("Every file starts<br>with a <em>date</em>.", small=True) +
            '<ul class="list"><li><b>01</b>2027-03-12-process-named-by-date.png</li><li><b>02</b>2027-01-22-001-03-label-macro-01.jpg</li><li><b>03</b>2026-12-10-tee-data.md</li></ul>' +
            body("Year, month, day, then what it is. Folders sort themselves, a post finds its photo, and a year later the question “which version” has an answer."))],
        alt="The words Every file starts with a date, then three file names beginning with dates in year-month-day order.",
        caption="Every file starts with a date.\n\nYear, month, day, then what it is. Folders sort themselves, a post finds its photo, and a year later “which version” has an answer.\n\nWe hand every client their files named this way. Steal it."))
    # 31 Offer: tooling
    P.append(dict(date="2027-03-15", slug="offer-tooling", pillar="offer", fmt="single",
        pages=[page("Offer · 31", hook("The boring part,<br><em>automated</em>.") +
            '<div class="offer"><h2>Tooling</h2><div class="price">from $900</div><ul><li>An Illustrator tool or script</li><li>Or a store that updates itself</li><li>Built from your repeated job</li><li>Source files are yours</li></ul></div>')],
        alt="An offer card for Tooling from 900 dollars: an Illustrator tool or script, or a store that updates itself, built from your repeated job, source files yours.",
        caption="The boring part, automated.\n\nAn Illustrator tool or script, or a store that updates itself from one file. Built from the job you repeat every week; the source is yours. The Gap Tool is the example.\n\nFrom $900, quoted on the job. Tell us the task you hate."))
    # 32 Work: the Gap Tool in a sentence
    P.append(dict(date="2027-03-17", slug="work-gap-tool-one-drag", pillar="work", fmt="single",
        pages=[page("Work · 32", hook("One drag moves<br>the <em>gap</em>.", small=True) + gap +
            body("Our Illustrator plug-in: drag the space between objects and both sides follow, like InDesign has done for years. Free, open source, built for our own layouts first."))],
        alt="Five black blocks in a row with two red gaps between them, under the words One drag moves the gap.",
        caption="One drag moves the gap.\n\nOur Illustrator plug-in: drag the space between objects and both sides follow, the way InDesign has done for years. Built for our own layouts, then released.\n\nLink in bio; the source is open."))

    return P


def queue_file(p, assets):
    asset = assets[0] if len(assets) == 1 else "[" + ", ".join(assets) + "]"
    note = "video: marketing/instagram/assets/2027-02-05-process-drag-the-space.mp4\nnote: the drawn demo stands in until a 15 s screen capture of the plug-in exists; this asset is the cover\n" if p.get("reel") else ""
    if p.get("note"):
        note += "note: " + p["note"]
    return (f"---\ndate: {p['date']}\ntime: 11:00\naccount: studio\npillar: {p['pillar']}\nformat: {p['fmt']}\nstatus: draft\n"
            f"asset: {asset}\nasset_url:\n{note}alt: {p['alt']}\nhashtags: {TAGS[p['pillar']]}\n---\n{p['caption']}\n")


def render(src, dst, w, h):
    subprocess.run(["node", os.path.join(HERE, "render_asset.js"), src, dst, str(w), str(h)], check=True, stdout=subprocess.DEVNULL)


def main():
    global ASSETS
    if ROUTE != "a":
        # A comparison route writes its slides to the samples folder and leaves the queue alone.
        ASSETS = os.path.join(ROOT, "brand", "samples", "routes", "studio-" + ROUTE)
    os.makedirs(QUEUE, exist_ok=True)
    os.makedirs(ASSETS, exist_ok=True)
    do_render = "--render" in sys.argv
    for p in posts():
        assets = []
        for i, html in enumerate(p["pages"]):
            name = p["slug"] if len(p["pages"]) == 1 else f"{p['slug']}-{i + 1}"
            name = f"{p['date']}-{name}"
            src = os.path.join(ASSETS, name + ".html")
            if ROUTE != "a":
                html = html.replace('src="../../../', 'src="../../../../')
            with open(src, "w", encoding="utf-8") as f:
                f.write(html)
            png = os.path.join(ASSETS, name + ".png")
            assets.append(os.path.relpath(png, ROOT))
            if do_render:
                h = 1920 if p.get("reel") else H
                render(src, png, W, h)
        if ROUTE == "a":
            with open(os.path.join(QUEUE, f"{p['date']}-{p['slug']}.md"), "w", encoding="utf-8") as f:
                f.write(queue_file(p, assets))
        print(p["date"], p["slug"], len(p["pages"]))
    if ROUTE != "a" and do_render:
        compare_sheet()


COMPARE = ["2027-01-06-teach-contrast", "2027-01-13-teach-one-typeface", "2027-01-18-offer-launch-kit",
           "2027-01-25-process-wordmark-five-slides-1", "2027-02-03-work-clubhouse-numbers", "2027-03-08-studio-712-tees-one-number"]


def compare_sheet():
    """Route A (top row, the default in marketing/instagram/assets/) over route B, at phone width (360 px)."""
    from PIL import Image, ImageDraw
    a_dir = os.path.join(ROOT, "marketing", "instagram", "assets")
    tw, th, gap = 360, 450, 16
    sheet = Image.new("RGB", (len(COMPARE) * (tw + gap) + gap, 2 * (th + gap + 30) + gap), "#cfc9bd")
    d = ImageDraw.Draw(sheet)
    for row, (folder, label) in enumerate(((a_dir, "A: anchored to the rule (default)"), (ASSETS, "B: scaled up, centred"))):
        y = gap + row * (th + gap + 30)
        d.text((gap, y), label, fill="#141414")
        for i, slug in enumerate(COMPARE):
            im = Image.open(os.path.join(folder, slug + ".png")).convert("RGB").resize((tw, th))
            sheet.paste(im, (gap + i * (tw + gap), y + 22))
    out = os.path.join(os.path.dirname(ASSETS), "studio-a-vs-b.png")
    sheet.save(out)
    print("wrote", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main()
