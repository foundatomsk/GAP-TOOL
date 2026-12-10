#!/usr/bin/env python3
"""Profile-grid preview: lays the Instagram queue out as each account's grid.

    python3 tools/grid_preview.py              # marketing/instagram/grid-studio.png, grid-freeport.png
    python3 tools/grid_preview.py --rows 5     # more rows (default 4)

Newest post top-left, three columns, 3:4 tiles (the profile grid's crop since
2025), the first slide of a carousel. Published posts (marketing/instagram/
published/) come after queued ones, so the preview shows the grid as it will
look once the queue has run. A tile is centre-cropped exactly as Instagram
crops it. Check it after reordering the queue; the feed is read as a grid
before any post is read on its own.
"""
import glob
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import queue_check  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
QUEUE = os.path.join(ROOT, "marketing", "instagram", "queue")
PUBLISHED = os.path.join(ROOT, "marketing", "instagram", "published")
OUT = os.path.join(ROOT, "marketing", "instagram")
TILE_W, TILE_H, GAP, COLS = 360, 480, 4, 3
PAPER, MUTE = "#F4EFE6", "#7A756D"


def posts():
    files = sorted(glob.glob(os.path.join(QUEUE, "*.md")) + glob.glob(os.path.join(PUBLISHED, "*.md")))
    out = []
    for f in files:
        _errs, _warns, meta = queue_check.check(f)
        if not meta:
            continue
        assets = queue_check.assets_of(meta)
        if not assets:
            continue
        out.append((meta.get("date", ""), meta.get("time", ""), meta.get("account", "studio"), assets[0],
                    meta.get("status", ""), os.path.basename(f)))
    out.sort(reverse=True)  # newest first, as the grid reads
    return out


def crop_3x4(path):
    im = Image.open(os.path.join(ROOT, path)).convert("RGB")
    w, h = im.size
    target = TILE_W / TILE_H
    if w / h > target:
        nw = int(h * target)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w / target)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize((TILE_W, TILE_H), Image.LANCZOS)


def build(account, rows):
    items = [p for p in posts() if p[2] == account][: rows * COLS]
    if not items:
        return None
    W = COLS * TILE_W + (COLS - 1) * GAP
    H = rows * TILE_H + (rows - 1) * GAP + 40
    sheet = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(sheet)
    for i, (date, _t, _a, asset, status, name) in enumerate(items):
        x = (i % COLS) * (TILE_W + GAP)
        y = 40 + (i // COLS) * (TILE_H + GAP)
        try:
            sheet.paste(crop_3x4(asset), (x, y))
        except OSError:
            d.rectangle((x, y, x + TILE_W, y + TILE_H), fill="#DDD")
        d.text((x + 8, y + 8), f"{date} · {status}", fill=MUTE)
    d.text((8, 12), f"@{account} · profile grid preview · newest top-left · 3:4 crop · {len(items)} posts", fill=MUTE)
    out = os.path.join(OUT, f"grid-{account}.png")
    sheet.save(out)
    return out, len(items)


def main():
    rows = int(sys.argv[sys.argv.index("--rows") + 1]) if "--rows" in sys.argv else 4
    accounts = sorted({p[2] for p in posts()})
    for a in accounts:
        r = build(a, rows)
        if r:
            print("wrote", os.path.relpath(r[0], ROOT), f"({r[1]} posts)")


if __name__ == "__main__":
    main()
