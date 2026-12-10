#!/usr/bin/env python3
"""Launch email template per client, from the client's brand.yaml (Launch Kit deliverable).

    python3 tools/client_email.py --client _sample-marlow-bakes            # HTML
    python3 tools/client_email.py --client _sample-marlow-bakes --render   # HTML + PNG preview

Writes clients/<slug>/deliverables/launch-email.html (600 px wide, table layout, inline styles,
system fonts: the shape email clients render) and, with --render, a PNG of it. Palette rows are
read by position (ink, paper, accent, muted, field), type rows by position (display, text, labels),
the sample lines of brand.yaml fill the slots. Bracketed text is for the client to replace; the
subject lines are in the HTML comment at the top. Nothing is sent by this tool.
"""
import os
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
W = 600


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;")


def build(facts):
    ink, paper, accent, muted, field = [row[1] for row in facts["palette"]]
    display, text, label = [row[2] for row in facts["type"]]
    name, line = esc(facts["name"]), esc(facts["line"])
    hook_line = esc(facts["type"][0][4])
    body_line = esc(facts["type"][1][4])
    label_line = esc(facts["type"][2][4])
    cell = f"font-family:{text}; font-size:17px; line-height:1.5; color:{ink};"
    lab = f"font-family:{label}; font-size:12px; letter-spacing:.08em; text-transform:uppercase; color:{muted};"
    return f"""<!doctype html>
<!--
  {name}: launch email, template. Subject lines (pick one, under 50 characters):
    1. {hook_line[:48]}
    2. We open [day]. Here is what is on the counter.
    3. [Name], [one fact], [one ask].
  Preheader: [one sentence that finishes the subject].
  Replace every bracket. One accent per email. Send a test to yourself first.
-->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>{name}: launch</title></head>
<body style="margin:0; padding:0; background:{field};">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{field};"><tr><td align="center" style="padding:32px 12px;">
<table role="presentation" width="{W}" cellpadding="0" cellspacing="0" style="width:{W}px; max-width:100%; background:{paper};">
  <tr><td style="padding:28px 40px 0;"><span style="{lab}">{line}</span></td></tr>
  <tr><td style="padding:20px 40px 0; font-family:{display}; font-size:40px; line-height:1.05; letter-spacing:-.01em; font-weight:700; color:{ink};">{hook_line}</td></tr>
  <tr><td style="padding:20px 40px 0; {cell}">{body_line} [Two more sentences: what is new, and the one thing to do about it.]</td></tr>
  <tr><td style="padding:28px 40px 0;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{field};"><tr>
      <td align="center" style="padding:120px 20px; {lab}">[photo 520 x 360: the product, daylight, no text on it]<br>alt: [what is in the picture, six words or more]</td>
    </tr></table></td></tr>
  <tr><td style="padding:28px 40px 0;">
    <table role="presentation" width="100%" cellpadding="0" cellspacing="0">
      <tr><td style="padding:14px 0; border-top:2px solid {ink}; {cell}">[Item one]</td><td align="right" style="padding:14px 0; border-top:2px solid {ink}; {lab}">[$00]</td></tr>
      <tr><td style="padding:14px 0; border-top:2px solid {ink}; {cell}">[Item two]</td><td align="right" style="padding:14px 0; border-top:2px solid {ink}; {lab}">[$00]</td></tr>
      <tr><td style="padding:14px 0; border-top:2px solid {ink}; border-bottom:2px solid {ink}; {cell}">[Item three]</td><td align="right" style="padding:14px 0; border-top:2px solid {ink}; border-bottom:2px solid {ink}; {lab}">[$00]</td></tr>
    </table></td></tr>
  <tr><td style="padding:32px 40px 0;">
    <table role="presentation" cellpadding="0" cellspacing="0"><tr>
      <td style="background:{accent}; padding:16px 28px;"><a href="[store link]" style="font-family:{label}; font-size:14px; letter-spacing:.06em; text-transform:uppercase; color:{paper}; text-decoration:none;">[Shop the first drop]</a></td>
    </tr></table></td></tr>
  <tr><td style="padding:28px 40px 0; {cell} color:{muted}; font-size:15px;">{label_line}</td></tr>
  <tr><td style="padding:24px 40px 36px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>
    <td style="border-top:3px solid {accent}; padding-top:16px; font-family:{display}; font-size:16px; font-weight:700; color:{ink};">{name}</td>
    <td align="right" style="border-top:3px solid {accent}; padding-top:16px; {lab}">[address] · <a href="[unsubscribe]" style="color:{muted};">unsubscribe</a></td>
  </tr></table></td></tr>
</table>
<table role="presentation" width="{W}" cellpadding="0" cellspacing="0" style="width:{W}px; max-width:100%;"><tr>
  <td style="padding:16px 40px; {lab}">You get this because you signed up at [where]. [Legal name and postal address go here: the law asks for both.]</td>
</tr></table>
</td></tr></table>
</body></html>
"""


def main():
    argv = sys.argv[1:]
    if "--client" not in argv or argv.index("--client") + 1 >= len(argv):
        print(__doc__)
        return 2
    slug = argv[argv.index("--client") + 1]
    folder = os.path.join(ROOT, "clients", slug)
    src = os.path.join(folder, "brand.yaml")
    if not os.path.exists(src):
        print(f"no brand.yaml for client {slug!r} (expected {os.path.relpath(src, ROOT)})")
        return 1
    facts = yaml.safe_load(open(src, encoding="utf-8")) or {}
    problems = []
    for key in ("name", "line"):
        if not facts.get(key):
            problems.append(f"{key} is empty")
    if len(facts.get("palette") or []) != 5:
        problems.append("palette needs five rows (ink, paper, accent, muted, field)")
    if len(facts.get("type") or []) != 3 or any(len(row) < 5 for row in facts.get("type") or []):
        problems.append("type needs three rows of five cells (name, note, family, weight, sample line)")
    if problems:
        print("brand.yaml is not ready: " + "; ".join(problems))
        return 1
    out = os.path.join(folder, "deliverables")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "launch-email.html")
    with open(path, "w", encoding="utf-8") as f:
        f.write(build(facts))
    print("wrote", os.path.relpath(path, ROOT))
    if "--render" in argv:
        subprocess.run(["node", os.path.join(HERE, "render_asset.js"), path, path[:-5] + ".png", str(W + 24), "1090"],
                       check=True, stdout=subprocess.DEVNULL)
        print("wrote", os.path.relpath(path[:-5] + ".png", ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
