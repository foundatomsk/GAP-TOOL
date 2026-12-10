#!/usr/bin/env python3
"""Build a deck (HTML + PDF) from a YAML spec and the studio brand.

    python3 tools/deck_build.py decks/<folder>/deck.yaml          # writes deck.html next to it
    python3 tools/deck_build.py decks/<folder>/deck.yaml --pdf    # also deck.pdf via tools/render_pdf.js

Spec (see decks/2026-12-10-sample-proposal/deck.yaml):

    title: Marlow Bakes · Proposal
    client: Marlow Bakes
    date: 10 December 2026
    slides:
      - type: cover        # title, subtitle
      - type: statement    # headline, body
      - type: bullets      # headline, items[], body
      - type: three        # headline, cols[{label, text}]
      - type: table        # headline, head[], rows[[]]
      - type: price        # headline, price, included[], extra[], body
      - type: next         # headline, action, date
      - type: image        # headline, src (relative to the deck folder), caption

Slides are 1920 x 1080 (16:9). One idea per slide, headline states the point, body under 40 words
(the builder warns when a body runs over). Palette and type from brand/palette.css.
"""
import html
import os
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))

CSS = """
:root { --ink:#141414; --paper:#f4efe6; --accent:#d8321f; --muted:#7a756d; --field:#e4ddd0;
  --display:"Helvetica Neue",Helvetica,Arial,sans-serif; --text:Georgia,"Times New Roman",serif; --label:"SF Mono",Menlo,Consolas,monospace; }
@page { size: 1920px 1080px; margin: 0; }
html, body { margin:0; background:var(--paper); color:var(--ink); }
.slide { width:1920px; height:1079px; margin:0; box-sizing:border-box; padding:120px 140px; position:relative; page-break-after:always; overflow:hidden; display:flex; flex-direction:column; }
.slide:last-child { page-break-after:auto; }
.label { font:500 22px/1 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); display:flex; justify-content:space-between; }
h1 { margin:48px 0 0; font:700 112px/1 var(--display); letter-spacing:-.03em; max-width:1500px; }
h1 em, h2 em { font-style:normal; color:var(--accent); }
h2 { margin:40px 0 0; font:700 76px/1.02 var(--display); letter-spacing:-.025em; max-width:1560px; }
.sub { margin-top:36px; font:400 40px/1.3 var(--text); color:var(--muted); max-width:1300px; }
.body { margin-top:44px; font:400 38px/1.35 var(--text); max-width:1400px; }
.body.mt { margin-top:auto; padding-bottom:40px; }
ul.items { margin:48px 0 0; padding:0; list-style:none; font:400 40px/1.3 var(--text); max-width:1500px; }
ul.items li { display:grid; grid-template-columns:110px 1fr; gap:20px; padding:24px 0; border-top:2px solid var(--ink); }
ul.items li:last-child { border-bottom:2px solid var(--ink); }
ul.items b { font:700 30px/1.5 var(--display); color:var(--accent); }
.three { display:grid; grid-template-columns:repeat(3,1fr); gap:48px; margin-top:64px; }
.three div { border-top:3px solid var(--ink); padding-top:28px; }
.three .l { font:500 22px/1 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--accent); }
.three p { margin:20px 0 0; font:400 32px/1.35 var(--text); }
table { width:100%; border-collapse:collapse; margin-top:56px; font:400 32px/1.3 var(--text); }
th, td { text-align:left; padding:20px 24px; border-bottom:2px solid var(--ink); vertical-align:top; }
th { font:500 22px/1 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); border-bottom:3px solid var(--ink); }
.price { display:grid; grid-template-columns:1fr 1fr; gap:80px; margin-top:56px; }
.price .big { font:700 150px/1 var(--display); letter-spacing:-.04em; color:var(--accent); }
.price h3 { margin:0 0 16px; font:500 22px/1 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); }
.price ul { margin:0 0 40px; padding:0; list-style:none; font:400 32px/1.45 var(--text); }
.price li:before { content:"— "; color:var(--accent); }
.next { margin-top:auto; border:3px solid var(--ink); padding:56px 64px; display:flex; justify-content:space-between; align-items:center; }
.next .a { font:700 56px/1.1 var(--display); letter-spacing:-.02em; max-width:1100px; }
.next .d { font:500 28px/1 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--accent); white-space:nowrap; }
.img { margin-top:48px; flex:1; border:3px solid var(--ink); background:var(--field); overflow:hidden; display:flex; align-items:center; justify-content:center; }
.img img { max-width:100%; max-height:100%; display:block; }
.cap { margin-top:20px; font:500 22px/1.4 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); }
.rule { position:absolute; left:140px; right:140px; bottom:116px; height:3px; background:var(--accent); }
.foot { position:absolute; left:140px; right:140px; bottom:60px; display:flex; justify-content:space-between; align-items:flex-end; }
.foot .brand { font:700 26px/1 var(--display); letter-spacing:-.01em; }
.foot .mark { display:inline-block; width:40px; height:34px; margin-right:14px; vertical-align:-6px; }
.k-cover h1 { margin-top:auto; font-size:150px; }
"""

MARK = ('<svg class="mark" viewBox="0 0 160 134"><rect y="120" width="160" height="14" fill="#141414"/>'
        '<rect y="76" width="112" height="14" fill="#141414"/><rect y="32" width="64" height="14" fill="#d8321f"/></svg>')


def esc(s):
    """Escape text but allow *word* for the accent."""
    s = html.escape(str(s or ""))
    parts = s.split("*")
    out = []
    for i, p in enumerate(parts):
        out.append(f"<em>{p}</em>" if i % 2 else p)
    return "".join(out)


def slide(kind, inner, label, n, total):
    return (f'<section class="slide k-{kind}"><div class="label"><span>{esc(label)}</span><span>{n} / {total}</span></div>'
            f'{inner}<div class="rule"></div><div class="foot"><div class="brand">{MARK}HIGH TIDE STUDIOS</div>'
            f'<div class="label">New York</div></div></section>')


def build(spec, deck_dir):
    warnings = []
    slides = spec["slides"]
    total = len(slides)
    out = []
    label = spec.get("label") or f"{spec.get('client', '')} · {spec.get('kind', 'Proposal')} · {spec.get('date', '')}"
    for i, s in enumerate(slides, 1):
        t = s["type"]
        body = f'<p class="body">{esc(s["body"])}</p>' if s.get("body") else ""
        if s.get("body") and len(str(s["body"]).split()) > 40:
            warnings.append(f"slide {i}: body is {len(str(s['body']).split())} words (rule: under 40)")
        if t == "cover":
            inner = f'<h1>{esc(s.get("title", spec.get("title")))}</h1><p class="sub">{esc(s.get("subtitle", ""))}</p>'
        elif t == "statement":
            inner = f'<h2>{esc(s["headline"])}</h2>{body}'
        elif t == "bullets":
            items = "".join(f'<li><b>{j:02d}</b><span>{esc(it)}</span></li>' for j, it in enumerate(s["items"], 1))
            inner = f'<h2>{esc(s["headline"])}</h2><ul class="items">{items}</ul>{body}'
        elif t == "three":
            cols = "".join(f'<div><div class="l">{esc(c["label"])}</div><p>{esc(c["text"])}</p></div>' for c in s["cols"])
            inner = f'<h2>{esc(s["headline"])}</h2><div class="three">{cols}</div>{body}'
        elif t == "table":
            head = "".join(f"<th>{esc(h)}</th>" for h in s["head"])
            rows = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in s["rows"])
            inner = f'<h2>{esc(s["headline"])}</h2><table><tr>{head}</tr>{rows}</table>{body}'
        elif t == "price":
            inc = "".join(f"<li>{esc(x)}</li>" for x in s.get("included", []))
            ext = "".join(f"<li>{esc(x)}</li>" for x in s.get("extra", []))
            inner = (f'<h2>{esc(s["headline"])}</h2><div class="price"><div><div class="big">{esc(s["price"])}</div>'
                     f'<p class="body" style="margin-top:24px">{esc(s.get("body", ""))}</p></div>'
                     f'<div><h3>Included</h3><ul>{inc}</ul>' + (f'<h3>Extra</h3><ul>{ext}</ul>' if ext else "") + '</div></div>')
        elif t == "next":
            inner = (f'<h2>{esc(s["headline"])}</h2>{body}<div class="next"><div class="a">{esc(s["action"])}</div>'
                     f'<div class="d">{esc(s.get("date", ""))}</div></div>')
        elif t == "image":
            inner = (f'<h2>{esc(s["headline"])}</h2><div class="img"><img src="{html.escape(s["src"])}" alt=""></div>'
                     f'<div class="cap">{esc(s.get("caption", ""))}</div>')
        else:
            raise SystemExit(f"slide {i}: unknown type {t}")
        out.append(slide(t, inner, label, i, total))
    page = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(spec["title"])}</title>'
            f'<style>{CSS}</style></head><body>{"".join(out)}</body></html>')
    return page, warnings


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    spec_path = args[0]
    deck_dir = os.path.dirname(os.path.abspath(spec_path))
    with open(spec_path, encoding="utf-8") as f:
        spec = yaml.safe_load(f)
    page, warnings = build(spec, deck_dir)
    html_path = os.path.join(deck_dir, "deck.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(page)
    print("wrote", os.path.relpath(html_path, ROOT), f"({len(spec['slides'])} slides)")
    for w in warnings:
        print("warn", w)
    if "--pdf" in sys.argv:
        pdf = os.path.join(deck_dir, "deck.pdf")
        subprocess.run(["node", os.path.join(HERE, "render_pdf.js"), html_path, pdf, "1920px", "1080px"], check=True)


if __name__ == "__main__":
    main()
