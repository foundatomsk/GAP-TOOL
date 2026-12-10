#!/usr/bin/env python3
"""Studio Instagram profile kit: avatar and story-highlight covers.

    python3 tools/studio_profile.py            # HTML to marketing/instagram/assets/profile/
    python3 tools/studio_profile.py --render   # also the PNGs

  profile/avatar.html/.png            1080 x 1080  the mark alone, centred on paper (brand.md: logo-mark for avatars)
  profile/highlight-<pillar>.html/.png 1080 x 1920  one cover per pillar: work, process, teach, offer, studio

Colours and type come from brand/palette.css (paper and ink, one accent). The bio
options and highlight names are in marketing/instagram/profile.md.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.path.join(ROOT, "marketing", "instagram", "assets", "profile")
MARK = os.path.join(ROOT, "brand", "logo-mark.svg")

PILLARS = [("work", "Work", "what we made and for whom"),
           ("process", "Process", "how a job runs, step by step"),
           ("teach", "Teach", "one rule a post"),
           ("offer", "Offers", "what we sell and what it costs"),
           ("studio", "Studio", "the room, the folder, the model and the person")]

CSS = """
:root { --ink:#141414; --paper:#f4efe6; --accent:#d8321f; --muted:#7a756d; --field:#e4ddd0;
  --display:"Helvetica Neue",Helvetica,Arial,sans-serif; --text:Georgia,"Times New Roman",serif; --label:"SF Mono",Menlo,Consolas,monospace; }
html,body { margin:0; background:var(--paper); color:var(--ink); font-family:var(--display); overflow:hidden; }
"""


def mark_svg(width):
    s = open(MARK, encoding="utf-8").read()
    s = s.split("<svg", 1)[1]
    s = "<svg" + s.replace('width="160" height="134"', f'width="{width}" height="{width * 134 / 160:.0f}"', 1)
    return s


def doc(title, w, h, css, body):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}'
            f'html,body{{width:{w}px;height:{h}px}}{css}</style></head><body>{body}</body></html>')


def avatar():
    # The mark at 440 px on paper; Instagram shows a 1:1 avatar as a circle, so the mark sits inside the inner 70%.
    body = f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{mark_svg(540)}</div>'
    return "avatar.html", doc("Avatar", 1080, 1080, "", body), 1080, 1080


def highlight(slug, word, line):
    # A highlight cover is shown as a circle about 80 px wide: one word, big, inside the centre 60%; the rest is paper.
    css = (".w{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:48px}"
           ".m{margin-bottom:40px}"
           ".t{font:700 190px/.9 var(--display);letter-spacing:-.04em;color:var(--ink)}"
           ".s{font:500 26px/1 var(--label);letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}")
    body = (f'<div class="w"><div class="m">{mark_svg(120)}</div><div class="t">{word}</div><div class="s">{line}</div></div>')
    return f"highlight-{slug}.html", doc("Highlight " + word, 1080, 1920, css, body), 1080, 1920


def render(src, dst, w, h):
    subprocess.run(["node", os.path.join(HERE, "render_asset.js"), src, dst, str(w), str(h)], check=True,
                   stdout=subprocess.DEVNULL)


def main():
    os.makedirs(OUT, exist_ok=True)
    jobs = [avatar()] + [highlight(*p) for p in PILLARS]
    for name, html, w, h in jobs:
        path = os.path.join(OUT, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote profile/" + name)
        if "--render" in sys.argv:
            render(path, path.replace(".html", ".png"), w, h)
            print("rendered", name.replace(".html", ".png"))


if __name__ == "__main__":
    main()
