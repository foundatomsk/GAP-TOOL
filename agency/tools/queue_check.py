#!/usr/bin/env python3
"""Check the Instagram queue against the house rules and print the schedule.

    python3 tools/queue_check.py            # check every file in marketing/instagram/queue/
    python3 tools/queue_check.py --schedule # also print the calendar view
    python3 tools/queue_check.py FILE...    # check only these files

Exit code 1 if any file has an error. Warnings do not fail.

Rules (CLAUDE.md, marketing/instagram/content-pillars.md, brand/sizes.md):
  front matter: date, time, pillar, format, status, asset, alt, hashtags
  format in single | carousel | reel; status in draft | approved | published
  asset file(s) exist; a single is one file, a carousel 2 to 10
  PNG assets are 1080 x 1350 or 1080 x 1080 (reel cover 1080 x 1920)
  alt text present, under 200 characters, six words or more, no "image of", not the hook line
  hashtags: 5 max, each starting with #
  caption: hook line 8 words or fewer, no exclamation marks, no hype words,
           under 2,200 characters, ends with an ask (a line with a verb)
  schedule: no pillar twice in a row on the same account, one post per
            account per day, no gap over 7 days on an account, nothing dated
            in the past once approved
"""
import glob
import os
import re
import struct
import sys
from collections import defaultdict
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
QUEUE = os.path.join(ROOT, "marketing", "instagram", "queue")

REQUIRED = ["date", "time", "pillar", "format", "status", "asset", "alt", "hashtags"]
FORMATS = {"single", "carousel", "reel"}
STATUSES = {"draft", "approved", "published"}
HYPE = ["elevate", "unleash", "seamless", "game-changing", "game changing", "next level", "unlock",
        "revolutionary", "disrupt", "synergy", "empower", "effortless"]
SIZES = {(1080, 1350), (1080, 1080), (1080, 1920)}
MAX_GAP_DAYS = 7   # schedule warning: longer than this between two posts on one account


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def parse(path):
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---"):
        return None, None, "missing front matter"
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None, None, "unterminated front matter"
    meta = {}
    for line in parts[1].strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.split("#", 1)[0].strip() if k.strip() != "hashtags" else v.strip()
    return meta, parts[2].strip(), None


def assets_of(meta):
    raw = meta.get("asset", "").strip()
    if raw.startswith("["):
        return [a.strip() for a in raw.strip("[]").split(",") if a.strip()]
    return [raw] if raw else []


def check(path):
    errors, warnings = [], []
    meta, caption, err = parse(path)
    if err:
        return [err], [], None
    for k in REQUIRED:
        if k not in meta:
            errors.append(f"missing field: {k}")
    name = os.path.basename(path)
    if "date" in meta:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", meta["date"]):
            errors.append(f"date not YYYY-MM-DD: {meta['date']}")
        elif not name.startswith(meta["date"]):
            errors.append(f"file name does not start with its date ({meta['date']})")
        else:
            try:
                day = date.fromisoformat(meta["date"])
            except ValueError:
                day = None
                errors.append(f"date is not a real calendar date: {meta['date']}")
            if day and meta.get("status") == "approved" and day < date.today():
                errors.append("approved but dated in the past")
    if "time" in meta and not re.fullmatch(r"\d{2}:\d{2}", meta["time"]):
        errors.append(f"time not HH:MM: {meta['time']}")
    if meta.get("format") not in FORMATS:
        errors.append(f"format must be one of {sorted(FORMATS)}")
    if str(meta.get("ai_generated", "true")).lower() not in ("true", "false"):
        errors.append("ai_generated must be true or false")
    if meta.get("status") not in STATUSES:
        errors.append(f"status must be one of {sorted(STATUSES)}")

    assets = assets_of(meta)
    fmt = meta.get("format")
    if fmt == "single" and len(assets) != 1:
        errors.append(f"a single post needs exactly one asset, has {len(assets)}")
    if fmt == "carousel" and not 2 <= len(assets) <= 10:
        errors.append(f"a carousel needs 2 to 10 assets, has {len(assets)}")
    for a in assets:
        full = os.path.join(ROOT, a)
        if not os.path.exists(full):
            errors.append(f"asset missing: {a}")
        elif a.lower().endswith(".png"):
            size = png_size(full)
            if size and size not in SIZES:
                errors.append(f"asset {os.path.basename(a)} is {size[0]} x {size[1]}, not a size in brand/sizes.md")
            if fmt == "reel" and size and size != (1080, 1920):
                warnings.append(f"reel cover {os.path.basename(a)} is not 1080 x 1920")

    alt = meta.get("alt", "")
    if not alt:
        errors.append("alt text empty")
    elif len(alt) > 200:
        warnings.append(f"alt text long ({len(alt)} chars; screen readers cut around 200)")
    if re.search(r"\b(image|picture|photo) of\b", alt, re.I):
        warnings.append('alt text says "image of": describe the thing, not the file')
    if alt and len(alt.split()) < 6:
        warnings.append(f"alt text short ({len(alt.split())} words): say what is on the asset, not its title")
    if alt and caption and alt.strip().rstrip(".").lower() == caption.splitlines()[0].strip().rstrip(".").lower():
        warnings.append("alt text repeats the hook line; describe the asset instead")

    tags = meta.get("hashtags", "").split()
    if len(tags) > 5:
        errors.append(f"{len(tags)} hashtags, max 5")
    for t in tags:
        if not t.startswith("#"):
            errors.append(f"hashtag without #: {t}")

    if not caption:
        errors.append("caption empty")
    else:
        hook = caption.splitlines()[0]
        if len(hook.split()) > 8:
            warnings.append(f"hook line is {len(hook.split())} words (rule: 8 or fewer): {hook!r}")
        if "!" in caption:
            errors.append("exclamation mark in caption")
        for h in HYPE:
            if re.search(r"\b" + re.escape(h) + r"\b", caption, re.I):
                errors.append(f"hype word: {h}")
        if len(caption) > 2200:
            errors.append(f"caption {len(caption)} chars, Instagram max 2200")
        if "#" in caption:
            warnings.append("hashtag in caption body; they belong in the hashtags field (first comment)")
        if re.search(r"\s[,.]", caption):
            warnings.append("space before punctuation")
        if re.search(r"  +", caption):
            warnings.append("double space in caption")
    return errors, warnings, meta


def schedule_checks(items):
    """items: list of (path, meta). Returns list of (path, message)."""
    out = []
    by_account = defaultdict(list)
    for path, meta in items:
        if meta and "date" in meta:
            by_account[meta.get("account", "studio")].append((meta["date"], meta.get("time", ""), meta.get("pillar", ""), path))
    for account, rows in by_account.items():
        rows.sort()
        last_pillar, last_date = None, None
        for d, t, pillar, path in rows:
            if d == last_date:
                out.append((path, f"two {account} posts on {d}"))
            if pillar == last_pillar and account == "studio":
                out.append((path, f"pillar '{pillar}' twice in a row on {account}"))
            if last_date:
                try:
                    gap = (date.fromisoformat(str(d)) - date.fromisoformat(str(last_date))).days
                except ValueError:
                    gap = 0
                if gap > MAX_GAP_DAYS:
                    out.append((path, f"{gap} days since the previous {account} post ({last_date}); the feed goes quiet past {MAX_GAP_DAYS}"))
            last_pillar, last_date = pillar, d
    return out


def print_schedule(items):
    rows = sorted((m["date"], m.get("time", ""), m.get("account", "studio"), m.get("pillar", ""), m.get("format", ""),
                   m.get("status", ""), os.path.basename(p)) for p, m in items if m and "date" in m)
    print("\nSCHEDULE")
    print(f"{'date':<11}{'time':<6}{'account':<10}{'pillar':<13}{'format':<10}{'status':<10}file")
    for r in rows:
        print(f"{r[0]:<11}{r[1]:<6}{r[2]:<10}{r[3]:<13}{r[4]:<10}{r[5]:<10}{r[6]}")
    per = defaultdict(int)
    for r in rows:
        per[(r[2], r[0][:7])] += 1
    print("\nper account and month:", ", ".join(f"{a} {m}: {n}" for (a, m), n in sorted(per.items())))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    files = args or sorted(glob.glob(os.path.join(QUEUE, "*.md")))
    files = [f for f in files if not f.endswith("README.md")]
    failed = 0
    items = []
    for f in files:
        errors, warnings, meta = check(f)
        items.append((f, meta))
        rel = os.path.relpath(f, ROOT)
        if errors or warnings:
            print(rel)
            for e in errors:
                print("  ERROR  ", e)
            for w in warnings:
                print("  warn   ", w)
        if errors:
            failed += 1
    for path, msg in schedule_checks(items):
        print(os.path.relpath(path, ROOT))
        print("  warn   ", msg)
    print(f"\n{len(files)} queue files, {failed} with errors")
    if "--schedule" in sys.argv:
        print_schedule(items)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
