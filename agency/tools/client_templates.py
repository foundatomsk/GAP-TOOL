#!/usr/bin/env python3
"""Three Instagram post templates per client, from the client's brand.yaml (Brand Sprint deliverable).

    python3 tools/client_templates.py --client _sample-marlow-bakes            # HTML
    python3 tools/client_templates.py --client _sample-marlow-bakes --render   # HTML + PNG

Writes clients/<slug>/deliverables/templates/post-hook, post-photo, post-list (.html, .png at 1080 x 1350).
The templates follow brand/post-template.html: one accent per layout, text sets left, a rule in the
accent above the footer. Palette rows are read by position (ink, paper, accent, muted, field), type rows
by position (display, text, labels), the sample lines of brand.yaml fill the slots. The client edits the
text in the HTML and renders with tools/render_asset.js; nothing else needs touching.
"""
import os
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
W, H, M = 1080, 1350, 90


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;")


def css(facts):
    ink, paper, accent, muted, field = [row[1] for row in facts["palette"]]
    display, text, label = [row[2] for row in facts["type"]]
    return f"""
:root {{ --ink:{ink}; --paper:{paper}; --accent:{accent}; --muted:{muted}; --field:{field};
  --display:{display}; --text:{text}; --label:{label}; }}
html,body {{ margin:0; width:{W}px; height:{H}px; background:var(--paper); color:var(--ink); overflow:hidden; }}
.post {{ position:relative; width:{W}px; height:{H}px; padding:{M}px {M}px {M + 130}px; box-sizing:border-box; display:flex; flex-direction:column; }}
.label {{ font:500 22px/1 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); }}
.hook {{ font:700 96px/1.02 var(--display); letter-spacing:-.02em; margin:48px 0 0; }}
.hook em {{ font-style:normal; color:var(--accent); }}
.body {{ font:400 34px/1.35 var(--text); margin:40px 0 0; max-width:820px; }}
.well {{ flex:1; margin:40px 0; background:var(--field); display:flex; align-items:center; justify-content:center;
  font:500 22px/1.4 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); text-align:center; }}
.caption {{ font:400 30px/1.35 var(--text); margin:0; }}
.list {{ margin:48px 0 0; padding:0; list-style:none; }}
.list li {{ display:grid; grid-template-columns:1fr auto auto; column-gap:40px; align-items:baseline; padding:22px 0; border-top:2px solid var(--ink); font:400 36px/1.2 var(--text); }}
.list li:last-child {{ border-bottom:2px solid var(--ink); }}
.list li span {{ font:500 28px/1 var(--label); letter-spacing:.06em; color:var(--muted); }}
.list li b {{ font:700 36px/1.2 var(--display); }}
.rule {{ position:absolute; left:{M}px; right:{M}px; bottom:{M + 70}px; height:4px; background:var(--accent); }}
.foot {{ position:absolute; left:{M}px; right:{M}px; bottom:{M}px; display:flex; justify-content:space-between; align-items:baseline; }}
.foot b {{ font:700 26px/1 var(--display); }}
/* Composition A (design pass, 10 Dec 2026): the hook at the top, the rest set up from the rule; small labels in ink. */
.label {{ color:var(--ink); }}
.hook {{ font-size:104px; line-height:1; }}
.hook + * {{ margin-top:auto; }}
.body {{ font-size:36px; }}
"""


def page(facts, title, body):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{esc(facts["name"])} · {title}</title>'
            f'<style>{css(facts)}</style></head><body><div class="post">{body}'
            f'<div class="rule"></div><div class="foot"><b>{esc(facts["name"])}</b><span class="label">{esc(facts["line"])}</span></div>'
            f'</div></body></html>')


def hook(facts):
    d, t, l = facts["type"]
    words = d[4].split()
    last = words[-1] if words else ""
    first = " ".join(words[:-1])
    return page(facts, "hook", f'<div class="label">{esc(l[4])}</div>'
                               f'<h1 class="hook">{esc(first)} <em>{esc(last)}</em></h1>'
                               f'<p class="body">{esc(t[4])}</p>')


def photo(facts):
    d, t, l = facts["type"]
    return page(facts, "photo", f'<div class="label">{esc(l[4])}</div>'
                                f'<div class="well">Photo here<br>1080 wide, 3:4 or square<br>no text on the photo</div>'
                                f'<p class="caption">{esc(t[4])}</p>')


def listing(facts):
    d, t, l = facts["type"]
    rows = "".join(f'<li>{esc(a)}<span>{esc(b)}</span><b>{esc(c)}</b></li>' for a, b, c in
                   [("Item one", "detail", "$0"), ("Item two", "detail", "$0"), ("Item three", "detail", "$0"), ("Item four", "detail", "$0")])
    return page(facts, "list", f'<div class="label">{esc(l[4])}</div>'
                               f'<h1 class="hook" style="font-size:72px">{esc(d[4])}</h1>'
                               f'<ul class="list">{rows}</ul>')


def main():
    if "--client" not in sys.argv:
        sys.exit("usage: client_templates.py --client <slug> [--render]")
    slug = sys.argv[sys.argv.index("--client") + 1]
    spec = os.path.join(ROOT, "clients", slug, "brand.yaml")
    if not os.path.exists(spec):
        sys.exit(f"no {os.path.relpath(spec, ROOT)}")
    with open(spec, encoding="utf-8") as fh:
        facts = yaml.safe_load(fh)
    out = os.path.join(ROOT, "clients", slug, "deliverables", "templates")
    os.makedirs(out, exist_ok=True)
    for name, fn in [("post-hook", hook), ("post-photo", photo), ("post-list", listing)]:
        path = os.path.join(out, name + ".html")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(fn(facts))
        print("wrote", os.path.relpath(path, ROOT))
        if "--render" in sys.argv:
            subprocess.run(["node", os.path.join(HERE, "render_asset.js"), path, path[:-5] + ".png", str(W), str(H)],
                           check=True, stdout=subprocess.DEVNULL)


if __name__ == "__main__":
    main()
