#!/usr/bin/env python3
"""Freeport press kit: one PDF a writer can read, built from brands/freeport/press/.

    python3 tools/freeport_presskit.py          # brands/freeport/press/kit/press-kit.html and .pdf

Pages: cover, the release, the fact sheet, the pieces (product renders), the label and
print crops, contact. Text comes from release-drop-001.md and fact-sheet.md, so edit
those, not this. The name comes through freeport_artwork.rename like every other
generated file. Letter portrait, one ink, Freeport type.

It is a draft until the name clears: every page carries the stamp.
"""
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeport_artwork as fa  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = fa.ROOT
PRESS = os.path.join(ROOT, "brands", "freeport", "press")
KIT = os.path.join(PRESS, "kit")
PRODUCTS = os.path.join(ROOT, "brands", "freeport", "assets", "products")
PREVIEWS = os.path.join(ROOT, "brands", "freeport", "assets", "previews")

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;900&family=IBM+Plex+Mono:wght@400;500&display=swap');
@page { size: 8.5in 11in; margin: 0; }
:root { --ink:#161616; --red:#C4161C; --paper:#F2F1EC; --mute:#5E5E58; --rule:#C9C8C0; }
* { box-sizing:border-box; }
body { margin:0; background:var(--paper); color:var(--ink); font:10.5pt/1.45 'IBM Plex Mono', Menlo, Consolas, monospace; }
.page { width:8.5in; height:11in; padding:0.7in 0.75in 0.8in; position:relative; page-break-after:always; overflow:hidden; }
.page:last-child { page-break-after:auto; }
.head { display:flex; justify-content:space-between; align-items:baseline; border-bottom:3px solid var(--red); padding-bottom:6pt; margin-bottom:18pt; }
.head .n { font:900 22pt/1 Archivo, sans-serif; color:var(--red); letter-spacing:-.02em; }
.head .r { font-size:8pt; letter-spacing:.1em; text-transform:uppercase; color:var(--red); text-align:right; }
.foot { position:absolute; left:0.75in; right:0.75in; bottom:0.45in; display:flex; justify-content:space-between; font-size:7.5pt; letter-spacing:.08em; text-transform:uppercase; color:var(--mute); border-top:1px solid var(--rule); padding-top:5pt; }
h1 { font:900 56pt/0.95 Archivo, sans-serif; letter-spacing:-.03em; color:var(--red); margin:0 0 14pt; }
h2 { font:700 18pt/1.15 Archivo, sans-serif; letter-spacing:-.01em; margin:0 0 10pt; }
h3 { font:700 11pt/1.2 Archivo, sans-serif; margin:16pt 0 5pt; }
p { margin:0 0 8pt; }
p.hold { color:var(--mute); font-size:8.5pt; border-left:3px solid var(--red); padding-left:8pt; }
ul { margin:0 0 8pt 16pt; padding:0; } li { margin:0 0 4pt; }
table { border-collapse:collapse; width:100%; font-size:9.5pt; margin:0 0 10pt; }
td, th { border:1px solid var(--ink); padding:5pt 7pt; vertical-align:top; text-align:left; }
th { background:var(--ink); color:var(--paper); font-weight:500; letter-spacing:.08em; text-transform:uppercase; font-size:8pt; }
td:first-child { white-space:nowrap; font-weight:500; width:1.5in; }
.stamp { position:absolute; right:2.6in; top:0.42in; transform:rotate(-7deg); border:3px solid var(--red); outline:1.5px solid var(--red); outline-offset:3px; border-radius:6px; padding:5pt 12pt; color:var(--red); font:900 15pt/1.1 Archivo, sans-serif; text-align:center; letter-spacing:.02em; }
.stamp small { display:block; font:500 7pt/1.2 'IBM Plex Mono', monospace; letter-spacing:.14em; margin-top:2pt; }
.cover { background:var(--paper); }
.cover .big { position:absolute; left:0.75in; bottom:1.4in; right:0.75in; }
.cover .big h1 { font-size:96pt; margin:0 0 6pt; }
.cover .line { font-size:12pt; color:var(--ink); max-width:5.6in; }
.cover .meta { position:absolute; left:0.75in; top:0.7in; font-size:8.5pt; letter-spacing:.1em; text-transform:uppercase; color:var(--red); }
.grid { display:grid; grid-template-columns:1fr 1fr 1fr; gap:14pt; }
.grid.two { grid-template-columns:1fr 1fr; }
.fig img { width:100%; display:block; border:1px solid var(--rule); background:#fff; object-fit:contain; }
.crops .fig img { aspect-ratio:2.2; padding:6pt; }
.labels .fig img { aspect-ratio:0.73; }
.fig .cap { font-size:7.5pt; margin-top:4pt; color:var(--mute); letter-spacing:.04em; }
.fig .cap b { color:var(--ink); font-weight:500; }
.two-col { column-count:2; column-gap:22pt; font-size:9pt; }
.cover .stamp { top:1.1in; right:0.75in; }
.two-col h3 { break-after:avoid; }
"""


def md_inline(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\*(.+?)\*", r"<i>\1</i>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s


def md_to_html(text, skip_h1=True):
    """A small Markdown subset: headings, paragraphs, bullets, tables, hold notes (italic lines at the top)."""
    out, para, table, bullets = [], [], [], []
    def flush():
        nonlocal para, table, bullets
        if para:
            p = " ".join(para).strip()
            cls = ' class="hold"' if p.startswith("*") and p.endswith("*") else ""
            out.append(f"<p{cls}>{md_inline(p.strip('*') if cls else p)}</p>")
            para = []
        if table:
            rows = [r.strip().strip("|").split("|") for r in table if not re.match(r"^\|?\s*-", r)]
            if rows:
                head = rows[0]
                has_head = any(c.strip() for c in head)
                body = rows[1:] if has_head else rows
                h = "".join(f"<th>{md_inline(c.strip())}</th>" for c in head) if has_head else ""
                b = "".join("<tr>" + "".join(f"<td>{md_inline(c.strip())}</td>" for c in r) + "</tr>" for r in body)
                out.append(f"<table>{'<tr>' + h + '</tr>' if h else ''}{b}</table>")
            table = []
        if bullets:
            out.append("<ul>" + "".join(f"<li>{md_inline(b)}</li>" for b in bullets) + "</ul>")
            bullets = []
    for line in text.splitlines():
        s = line.rstrip()
        if s.startswith("|"):
            if para or bullets:
                flush()
            table.append(s)
            continue
        if s.startswith("- "):
            if para or table:
                flush()
            bullets.append(s[2:])
            continue
        if not s.strip() or s.strip() == "---":
            flush()
            continue
        m = re.match(r"^(#{1,3})\s+(.*)", s)
        if m:
            flush()
            level = len(m.group(1))
            if level == 1 and skip_h1:
                continue
            out.append(f"<h{level}>{md_inline(m.group(2))}</h{level}>")
            continue
        if table or bullets:
            flush()
        para.append(s)
    flush()
    return "\n".join(out)


def read(name):
    with open(os.path.join(PRESS, name), encoding="utf-8") as f:
        return f.read()


def fig(src, cap, sub=""):
    rel = os.path.relpath(src, KIT)
    return f'<div class="fig"><img src="{rel}"><div class="cap"><b>{cap}</b>{" · " + sub if sub else ""}</div></div>'


def page(body, foot_right, cls="", kind="Press kit"):
    stamp = '<div class="stamp">DRAFT<small>NAME UNDER SEARCH · NOT FOR RELEASE</small></div>'
    head = ('<div class="head"><div class="n">FREEPORT</div>'
            f'<div class="r">{kind} · Drop 001 · Port of Entry<br>Thursday 11 February 2027</div></div>') if cls != "cover" else ""
    return (f'<section class="page {cls}">{head}{stamp}{body}'
            f'<div class="foot"><span>Freeport · High Tide Studios · New York</span><span>{foot_right}</span></div></section>')


def build():
    os.makedirs(KIT, exist_ok=True)
    pages = []
    cover = ('<div class="meta">Press kit · draft, December 2026</div>'
             '<div class="big"><h1>FREEPORT</h1>'
             '<div class="line">Drop 001 · Port of Entry · six pieces, one red ink, printed in New York. '
             'Goods from everywhere, declared in New York.</div></div>')
    pages.append(page(cover, "Cover", "cover"))

    release = read("release-drop-001.md")
    pages.append(page(f'<h2>The release</h2><div class="two-col">{md_to_html(release)}</div>', "The release"))

    fact = read("fact-sheet.md")
    pages.append(page(f'<h2>Fact sheet</h2>{md_to_html(fact)}', "Fact sheet"))

    pieces = [("001-03-front.png", "001-03 Declaration tee", "front, stamp at the chest"),
              ("001-03-back.png", "001-03 Declaration tee", "back, the customs form"),
              ("001-04-front.png", "001-04 Stud tee", "front, puff print"),
              ("001-04-back.png", "001-04 Stud tee", "back"),
              ("001-05-front.png", "001-05 Manifest long sleeve", "front and sleeve"),
              ("001-06-front.png", "001-06 Bonded hoodie", "front")]
    grid = "".join(fig(os.path.join(PRODUCTS, f), c, s) for f, c, s in pieces)
    pages.append(page('<h2>The pieces</h2><p class="hold">Renders from the print files; sample photography follows in '
                      'January. 001-01 and 001-02 are held until a legal path is chosen and are not in this kit.</p>'
                      f'<div class="grid" style="gap:6pt">{grid}</div>', "The pieces"))

    crops = [("001-03-front-stamp.png", "Stamp", "3 in, left chest"),
             ("001-05-sleeve-manifest.png", "Manifest", "16 in, left sleeve"),
             ("001-04-stud-mark-chest.png", "Stud mark", "3.2 in, puff"),
             ("001-06-bonded-chest.png", "Bonded", "5.5 in, chest")]
    labels = [(f"label-declaration-{n}.png", f"Label {n}", "2 x 2.75 in, woven") for n in ["001-03", "001-04", "001-05", "001-06"]]
    pages.append(page('<h2>The label and the prints</h2>'
                      '<p>Every reference is declared at the hem with its origin and coordinates. One ink. Objects, never emblems.</p>'
                      f'<div class="grid crops" style="grid-template-columns:repeat(2,1fr)">{"".join(fig(os.path.join(PREVIEWS, f), c, s) for f, c, s in crops)}</div>'
                      '<h3>Woven labels</h3>'
                      f'<div class="grid labels" style="grid-template-columns:repeat(4,1fr)">{"".join(fig(os.path.join(PREVIEWS, f), c, s) for f, c, s in labels)}</div>',
                      "Label and prints"))

    contact = ('<h2>Contact and use</h2>'
               '<table><tr><td>Press contact</td><td>Leo Thompson, creative director, High Tide Studios · [email] · [phone, optional]</td></tr>'
               '<tr><td>Images</td><td>Folder link on request. File names carry the piece number. Caption: '
               '<i>Freeport, Drop 001 · Port of Entry · [piece] · render</i> until photos exist.</td></tr>'
               '<tr><td>Embargo</td><td>Thursday 11 February 2027, 09:00 New York</td></tr>'
               '<tr><td>Who made it</td><td>Designed by an AI model; cleared, produced and signed off by a person. Printed inside every neck.</td></tr>'
               '<tr><td>Not for publication</td><td>Spec sheets, the brief, print files, and the two held pieces.</td></tr></table>'
               '<p class="hold">Draft. The label name is under trademark search; nothing in this kit goes to a writer '
               'until it clears and Leo approves each page.</p>')
    pages.append(page(contact, "Contact"))

    html = ('<!doctype html><html><head><meta charset="utf-8"><title>Freeport press kit</title>'
            f'<style>{CSS}</style></head><body>{"".join(pages)}</body></html>')
    html_path = os.path.join(KIT, "press-kit.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(fa.rename(html))
    pdf_path = os.path.join(KIT, "press-kit.pdf")
    subprocess.run(["node", os.path.join(HERE, "render_pdf.js"), html_path, pdf_path], check=True, stdout=subprocess.DEVNULL)
    print("wrote", os.path.relpath(pdf_path, ROOT), f"({len(pages)} pages)")


if __name__ == "__main__":
    build()
