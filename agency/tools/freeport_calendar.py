#!/usr/bin/env python3
"""The Drop 001 production plan as one letter page to pin up.

    python3 tools/freeport_calendar.py     # brands/freeport/decks/production-calendar.html and .pdf

Reads the table in brands/freeport/production.md (By / Step / Who / Needs) and sets it in the label's
forms: a dated ledger, one ink, with the slip rule under it. Backticked file paths are shortened to their file name; the Markdown stays the source. Regenerate after any date moves.
"""
import os
import re
import subprocess

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import freeport_artwork as fa  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = fa.ROOT
SRC = os.path.join(ROOT, "brands", "freeport", "production.md")
OUT = os.path.join(ROOT, "brands", "freeport", "decks", "production-calendar")

CSS = f"""
@page {{ size: letter; margin: 0; }}
html, body {{ margin:0; background:#fff; }}
.page {{ width:8.5in; height:11in; box-sizing:border-box; padding:.55in .6in .5in; background:{fa.PAPER}; color:{fa.BLACK};
  font-family:{fa.MONO}; position:relative; overflow:hidden; }}
.head {{ display:flex; justify-content:space-between; align-items:flex-end; border-bottom:3pt solid {fa.RED}; padding-bottom:6pt; }}
.head h1 {{ margin:0; font:900 26pt/1 {fa.DISPLAY}; letter-spacing:-.02em; color:{fa.RED}; }}
.head .meta {{ text-align:right; font:500 8pt/1.5 {fa.MONO}; letter-spacing:.1em; text-transform:uppercase; color:{fa.RED}; }}
table {{ width:100%; border-collapse:collapse; margin-top:8pt; font:400 7.8pt/1.25 {fa.MONO}; }}
th {{ text-align:left; font:500 7.5pt/1 {fa.MONO}; letter-spacing:.12em; text-transform:uppercase; color:{fa.RED}; padding:4pt 6pt; border-bottom:1.5pt solid {fa.RED}; }}
td {{ padding:3.2pt 5pt; border-bottom:.6pt solid {fa.RED}; vertical-align:top; }}
td.by {{ white-space:nowrap; font-weight:500; width:1.05in; }}
td.who {{ width:1.1in; color:#5E5E58; }}
td.needs {{ width:1.6in; color:#5E5E58; }}
.slip {{ margin-top:8pt; font:400 7.6pt/1.35 {fa.MONO}; }}
.slip p {{ margin:0 0 3pt; }}
.slip b {{ display:block; font:500 7.5pt/1 {fa.MONO}; letter-spacing:.12em; text-transform:uppercase; color:{fa.RED}; margin-bottom:4pt; }}
.foot {{ position:absolute; left:.6in; right:.6in; bottom:.4in; display:flex; justify-content:space-between; font:500 7pt/1 {fa.MONO}; letter-spacing:.1em; text-transform:uppercase; color:{fa.RED}; border-top:1.5pt solid {fa.RED}; padding-top:5pt; }}
"""


def clean(cell):
    cell = re.sub(r"`([^`]*)`", lambda m: m.group(1).split("/")[-1].replace(".md", "").replace("tools/", ""), cell)
    cell = re.sub(r"\(\s*\)", "", cell)
    cell = re.sub(r"\s+", " ", cell).strip(" ;,")
    return cell.replace("&", "&amp;").replace("<", "&lt;")


def rows():
    out = []
    for ln in open(SRC, encoding="utf-8"):
        if not ln.startswith("|") or ln.startswith("|---") or ln.startswith("| By"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) >= 4:
            out.append([clean(c) for c in cells[:4]])
    return out


def slips():
    text = open(SRC, encoding="utf-8").read()
    m = re.search(r"## What slips what\n(.*?)(?=\n## |\Z)", text, re.S)
    if not m:
        return []
    items = re.findall(r"^- (.+?)(?=^- |\Z)", m.group(1), re.M | re.S)
    return [clean(re.sub(r"\*\*", "", i)) for i in items]


def build():
    tr = "".join(f'<tr><td class="by">{b}</td><td>{s}</td><td class="who">{w}</td><td class="needs">{n}</td></tr>' for b, s, w, n in rows())
    sl = "".join(f"<p>{x}</p>" for x in slips())
    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Production calendar</title>
<style><![CDATA[{fa.FONTS}]]></style><style>{CSS}</style></head><body><div class="page">
<div class="head"><h1>FREEPORT · DROP 001</h1><div class="meta">Production calendar · form FP-5<br>backwards from Thursday 11 February 2027</div></div>
<table><tr><th>By</th><th>Step</th><th>Who</th><th>Needs</th></tr>{tr}</table>
<div class="slip"><b>What slips what</b>{sl}</div>
<div class="foot"><span>Port of New York · 40.7N 74.0W</span><span>Source: brands/freeport/production.md · regenerate, do not edit</span></div>
</div></body></html>"""
    html = html.replace("<style><![CDATA[", "<style>").replace("]]></style>", "</style>", 1)
    html = fa.rename(html)
    with open(OUT + ".html", "w", encoding="utf-8") as fh:
        fh.write(html)
    subprocess.run(["node", os.path.join(HERE, "render_pdf.js"), OUT + ".html", OUT + ".pdf"], check=True, stdout=subprocess.DEVNULL)
    return OUT + ".html", OUT + ".pdf"


if __name__ == "__main__":
    for p in build():
        print("wrote", os.path.relpath(p, ROOT))
