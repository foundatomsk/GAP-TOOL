#!/usr/bin/env python3
"""A labelled sample frame per cleared lead, from its first-touch prep block.

    python3 tools/lead_mock.py "Thursday Bread Coffee"            # HTML to pipeline/mocks/<slug>.html
    python3 tools/lead_mock.py "Thursday Bread Coffee" --render   # and the PNG, 1080 x 1350
    python3 tools/lead_mock.py --list                             # the leads that have a block

Reads the lead's block in pipeline/first-touch-prep.md (Subject, Specific, Gap, Idea, Offer, Day-4 asset)
and draws one feed-sized frame in the studio's own palette: the subject as the hook, the idea and the gap as the body, a
well that names the day-4 asset the designer still has to make, and a SAMPLE band so it can never pass for
the lead's own post. It is the placeholder the outreach skill attaches on day 4 when no bespoke mock exists
yet; the bespoke mock replaces it. Nothing here is sent; /outreach drafts, Leo sends.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
PREP = os.path.join(ROOT, "pipeline", "first-touch-prep.md")
OUT = os.path.join(ROOT, "pipeline", "mocks")
W, H = 1080, 1350

CSS = """
:root { --ink:#141414; --paper:#f4efe6; --accent:#d8321f; --muted:#7a756d; --field:#e4ddd0;
  --display:"Helvetica Neue",Helvetica,Arial,sans-serif; --text:Georgia,"Times New Roman",serif; --label:"SF Mono",Menlo,Consolas,monospace; }
html,body { margin:0; width:1080px; height:1350px; background:var(--paper); color:var(--ink); overflow:hidden; }
.post { position:relative; width:1080px; height:1350px; padding:90px 90px 230px; box-sizing:border-box; display:flex; flex-direction:column; }
.band { position:absolute; left:0; right:0; top:0; height:54px; background:var(--accent); color:var(--paper); display:flex; align-items:center; justify-content:center;
  font:500 20px/1 var(--label); letter-spacing:.14em; text-transform:uppercase; }
.label { margin-top:30px; font:500 22px/1 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); }
.hook { font:700 76px/1.02 var(--display); letter-spacing:-.02em; margin:40px 0 0; overflow-wrap:anywhere; }
.hook.long { font-size:54px; }
.hook em { font-style:normal; color:var(--accent); }
.body { font:400 32px/1.35 var(--text); margin:36px 0 0; }
.well { flex:1; margin-top:40px; background:var(--field); border:3px dashed var(--muted); display:flex; align-items:center; justify-content:center; text-align:center; padding:40px; box-sizing:border-box;
  font:500 24px/1.5 var(--label); letter-spacing:.06em; text-transform:uppercase; color:var(--muted); }
.rule { position:absolute; left:90px; right:90px; bottom:160px; height:4px; background:var(--accent); }
.foot { position:absolute; left:90px; right:90px; bottom:90px; display:flex; justify-content:space-between; align-items:baseline; }
.foot b { font:700 26px/1 var(--display); }
.foot span { font:500 20px/1 var(--label); letter-spacing:.08em; text-transform:uppercase; color:var(--muted); }
"""


def blocks():
    text = open(PREP, encoding="utf-8").read()
    out = {}
    for m in re.finditer(r"^### (.+?)\n(.*?)(?=^### |\Z)", text, re.M | re.S):
        head, body = m.group(1).strip(), m.group(2)
        name = head.split("·")[0].strip()
        fields = {}
        for fm in re.finditer(r"^- \*\*(.+?):\*\*\s*(.+?)(?=^- \*\*|\Z)", body, re.M | re.S):
            fields[fm.group(1).strip().lower()] = " ".join(fm.group(2).split())
        out[name] = (head, fields)
    return out


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def frame(name, head, f):
    subject = f.get("subject", name).rstrip(".")
    words = subject.split()
    hook = " ".join(words[:-1]) + f" <em>{esc(words[-1])}</em>" if len(words) > 1 else esc(subject)
    where = head.split("·")[1].strip() if "·" in head else ""
    offer = f.get("offer", "").rstrip(".").split(",")[0].split(" (")[0]
    long = " long" if any(len(w) > 16 for w in words) else ""
    idea = f.get("idea", "")
    idea = idea[:1].upper() + idea[1:]
    body = (f'<div class="band">Sample · not for publication · unsent</div>'
            f'<div class="label">{esc(name)} · {esc(where)} · {esc(offer)}</div>'
            f'<h1 class="hook{long}">{hook}</h1>'
            f'<p class="body">{esc(idea)}</p>'
            f'<p class="body" style="color:var(--muted);margin-top:16px">{esc(f.get("gap", ""))}</p>'
            f'<div class="well">Day-4 asset, still to draw:<br>{esc(f.get("day-4 asset", "see the prep block"))}</div>'
            f'<div class="rule"></div><div class="foot"><b>High Tide Studios</b><span>a sample · nothing here is the shop\'s</span></div>')
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Sample · {esc(name)}</title><style>{CSS}</style></head>'
            f'<body><div class="post">{body}</div></body></html>')


def main():
    b = blocks()
    if "--list" in sys.argv or len(sys.argv) < 2:
        for n, (h, f) in b.items():
            print(f"{n:34} {f.get('offer', ''):14} {h.split('·')[-1].strip() if h.count('·') > 1 else ''}")
        return
    name = sys.argv[1]
    if name not in b:
        sys.exit(f"no block for {name!r}; python3 tools/lead_mock.py --list")
    head, f = b[name]
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, slug(name) + ".html")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(frame(name, head, f))
    print("wrote", os.path.relpath(path, ROOT))
    if "--render" in sys.argv:
        subprocess.run(["node", os.path.join(HERE, "render_asset.js"), path, path[:-5] + ".png", str(W), str(H)],
                       check=True, stdout=subprocess.DEVNULL)
        print("rendered", os.path.relpath(path[:-5] + ".png", ROOT))


if __name__ == "__main__":
    main()
