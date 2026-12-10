#!/usr/bin/env python3
"""Calendar preview: the Instagram queue as month grids, one row of months per account.

    python3 tools/calendar_preview.py            # marketing/instagram/calendar.png
    python3 tools/calendar_preview.py --text     # the same as a text table, no image

Each month is a seven-column grid. A day with a post shows the pillar in the
account's colour, a small square for a carousel, a triangle for a reel; drafts
are outlined, approved and published posts are filled. Read it for cadence:
gaps longer than a week, two teach posts in a row, both accounts on the same
day. The grid preview (grid_preview.py) shows how the feed looks; this shows
when it moves.
"""
import calendar
import datetime as dt
import glob
import os
import re
import sys
from collections import defaultdict

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import queue_check  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
QUEUE = os.path.join(ROOT, "marketing", "instagram", "queue")
PUBLISHED = os.path.join(ROOT, "marketing", "instagram", "published")
OUT = os.path.join(ROOT, "marketing", "instagram", "calendar.png")

PAPER, INK, MUTE, FIELD = "#F4EFE6", "#141414", "#7A756D", "#E4DDD0"
ACCOUNT_INK = {"studio": "#D8321F", "freeport": "#C4161C"}
CELL, HEAD, PAD = 78, 44, 24
FONT_DIRS = ["/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/truetype/liberation"]


def font(size, bold=False):
    names = (["DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"] if bold
             else ["DejaVuSans.ttf", "LiberationSans-Regular.ttf"])
    for d in FONT_DIRS:
        for n in names:
            p = os.path.join(d, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def posts():
    """[(date, account, pillar, format, status, basename)] for every queued or published post."""
    out = []
    for f in sorted(glob.glob(os.path.join(QUEUE, "*.md")) + glob.glob(os.path.join(PUBLISHED, "*.md"))):
        _e, _w, meta = queue_check.check(f)
        if not meta:
            continue
        try:
            d = dt.date.fromisoformat(str(meta.get("date", "")))
        except ValueError:
            continue
        out.append((d, meta.get("account", "studio"), meta.get("pillar", ""), meta.get("format", "single"),
                    meta.get("status", "draft"), os.path.basename(f)))
    return out


def stories():
    """{(date, account): n} hand-posted story frames from marketing/instagram/stories.md."""
    out = defaultdict(int)
    path = os.path.join(ROOT, "marketing", "instagram", "stories.md")
    if not os.path.exists(path):
        return out
    for ln in open(path, encoding="utf-8"):
        m = re.match(r"\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*([^|]+?)\s*\|", ln)
        if m:
            try:
                out[(dt.date.fromisoformat(m.group(1)), m.group(2).strip().lower())] += 1
            except ValueError:
                pass
    return out


def months_of(rows):
    ms = sorted({(d.year, d.month) for d, *_ in rows})
    if not ms:
        return []
    first, last = ms[0], ms[-1]
    out, y, m = [], first[0], first[1]
    while (y, m) <= last:
        out.append((y, m))
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return out


def text_table(rows):
    by_day = defaultdict(list)
    for d, acct, pillar, fmt, status, name in rows:
        by_day[d].append((acct, pillar, fmt, status))
    lines = []
    for y, m in months_of(rows):
        lines.append(f"{calendar.month_name[m]} {y}")
        for d in sorted(k for k in by_day if (k.year, k.month) == (y, m)):
            items = "; ".join(f"{a} {p} ({f}{'' if s == 'approved' else ', ' + s})" for a, p, f, s in by_day[d])
            lines.append(f"  {d:%a %d}  {items}")
        lines.append("")
    return "\n".join(lines).rstrip()


def draw_month(img, x0, y0, y, m, rows, acct, story_days=None):
    dr = ImageDraw.Draw(img)
    story_days = story_days or {}
    f_head, f_day, f_pill = font(18, True), font(13), font(11, True)
    dr.text((x0, y0), f"{calendar.month_name[m]} {y}", fill=INK, font=f_head)
    for i, wd in enumerate("M T W T F S S".split()):
        dr.text((x0 + i * CELL + CELL / 2 - 4, y0 + 26), wd, fill=MUTE, font=f_day)
    by_day = defaultdict(list)
    for d, a, pillar, fmt, status, _n in rows:
        if a == acct and (d.year, d.month) == (y, m):
            by_day[d.day].append((pillar, fmt, status))
    top = y0 + HEAD
    for week_i, week in enumerate(calendar.monthcalendar(y, m)):
        for col, day in enumerate(week):
            if day == 0:
                continue
            cx, cy = x0 + col * CELL, top + week_i * CELL
            dr.rectangle([cx, cy, cx + CELL - 3, cy + CELL - 3], fill=FIELD if col >= 5 else PAPER, outline="#D6CFC2")
            dr.text((cx + 5, cy + 3), str(day), fill=MUTE, font=f_day)
            n_st = story_days.get((dt.date(y, m, day), acct), 0)
            if n_st:
                # a small ring per story frame, top right of the cell: posted by hand, not by the API
                for k in range(min(n_st, 3)):
                    rx = cx + CELL - 14 - k * 9
                    dr.ellipse([rx, cy + 5, rx + 6, cy + 11], outline=ACCOUNT_INK.get(acct, INK), width=1)
            for k, (pillar, fmt, status) in enumerate(by_day.get(day, [])[:2]):
                col_ink = ACCOUNT_INK.get(acct, INK)
                filled = status in ("approved", "published")
                bx, by = cx + 5, cy + 22 + k * 18
                dr.rectangle([bx, by, bx + CELL - 13, by + 15], fill=col_ink if filled else PAPER,
                             outline=col_ink, width=1)
                dr.text((bx + 4, by + 2), pillar[:6], fill=PAPER if filled else col_ink, font=f_pill)
                mx = bx + CELL - 22
                if fmt == "carousel":
                    dr.rectangle([mx, by + 4, mx + 7, by + 11], fill=PAPER if filled else col_ink)
                elif fmt == "reel":
                    dr.polygon([(mx, by + 3), (mx + 8, by + 7.5), (mx, by + 12)], fill=PAPER if filled else col_ink)
    return top + 6 * CELL


def render(rows, out=OUT):
    months = months_of(rows)
    story_days = stories()
    accounts = [a for a in ("studio", "freeport") if any(r[1] == a for r in rows)]
    accounts += sorted({r[1] for r in rows} - set(accounts))
    mw = 7 * CELL + PAD
    block_h = HEAD + 6 * CELL + 40
    w = PAD * 2 + mw * len(months)
    h = PAD * 2 + 64 + block_h * len(accounts)
    img = Image.new("RGB", (w, h), PAPER)
    dr = ImageDraw.Draw(img)
    dr.text((PAD, PAD), "Instagram calendar", fill=INK, font=font(22, True))
    dr.text((PAD, PAD + 30), "outline draft, filled approved or published; square carousel, triangle reel; rings are story frames posted by hand", fill=MUTE, font=font(13))
    y = PAD + 64
    for acct in accounts:
        n = sum(1 for r in rows if r[1] == acct)
        dr.text((PAD, y), f"@{acct}  {n} posts", fill=ACCOUNT_INK.get(acct, INK), font=font(16, True))
        for i, (yy, mm) in enumerate(months):
            draw_month(img, PAD + i * mw, y + 28, yy, mm, rows, acct, story_days)
        y += block_h
    img.save(out)
    return out, len(rows), accounts, months


if __name__ == "__main__":
    rows = posts()
    if "--text" in sys.argv:
        print(text_table(rows))
    else:
        out, n, accts, months = render(rows)
        print(f"wrote {os.path.relpath(out, ROOT)}: {n} posts, {len(accts)} accounts, {len(months)} months")
