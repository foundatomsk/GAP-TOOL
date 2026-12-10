#!/usr/bin/env python3
"""Today: what is due, in one screen. Run at the start of a session.

    python3 tools/today.py              # today
    python3 tools/today.py 2027-01-06   # any date
    python3 tools/today.py --week       # the next seven days of posts and production steps

Reads the Instagram queue (posts due today and tomorrow, and their status),
the stories schedule (marketing/instagram/stories.md, posted by hand),
pipeline/leads.md (rows whose Next is today or earlier, by status),
brands/freeport/production.md (calendar steps due this week), the routines
table (which routine runs today), and the blockers in CLAUDE.md. Prints only;
changes nothing. STATUS.md is the board; this is the day's list.
"""
import glob
import os
import re
import sys
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import queue_check  # noqa: E402
import status_report as sr  # noqa: E402

ROOT = sr.ROOT

WEEKDAY_ROUTINES = {0: ["Weekly review 08:45"], 1: ["Follow-ups 10:15"], 2: ["Streetwear scan 11:10"],
                    3: ["Follow-ups 10:15"], 4: ["Research digest 14:20"]}
MONTHDAY_ROUTINES = {1: "Store audit 09:30", 3: "Tee data re-tag 10:30", 15: "Goal check 09:30"}
MONTHS = {m: i for i, m in enumerate(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def queue_due(today, days=1):
    out = []
    for f in sorted(glob.glob(os.path.join(queue_check.QUEUE, "*.md"))):
        _e, _w, meta = queue_check.check(f)
        if not meta or not meta.get("date"):
            continue
        try:
            d = date.fromisoformat(meta["date"])
        except ValueError:
            continue
        if today <= d <= today + timedelta(days=days):
            out.append((d, meta.get("time", ""), meta.get("account", ""), meta.get("status", ""), os.path.basename(f)))
    return out


def stories_due(today, days=1):
    """Rows of marketing/instagram/stories.md dated today..today+days: (date, account, frame, sticker)."""
    path = os.path.join(ROOT, "marketing", "instagram", "stories.md")
    out = []
    if not os.path.exists(path):
        return out
    for ln in open(path, encoding="utf-8"):
        m = re.match(r"\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|", ln)
        if not m:
            continue
        try:
            d = date.fromisoformat(m.group(1))
        except ValueError:
            continue
        if today <= d <= today + timedelta(days=days):
            out.append((m.group(1), m.group(2), m.group(3), m.group(4)))
    return out


def token_expiry(today, days=10):
    """The Instagram token expiry written in marketing/instagram/credentials.md, if within `days` (or past)."""
    path = os.path.join(ROOT, "marketing", "instagram", "credentials.md")
    if not os.path.exists(path):
        return None
    for ln in open(path, encoding="utf-8"):
        m = re.search(r"expires:\s*(\d{4}-\d{2}-\d{2})", ln)
        if m:
            exp = date.fromisoformat(m.group(1))
            if exp - today <= timedelta(days=days):
                return exp
    return None


def leads_due(today):
    out = []
    path = os.path.join(ROOT, "pipeline", "leads.md")
    if not os.path.exists(path):
        return out
    for line in open(path, encoding="utf-8"):
        if not line.startswith("|") or line.startswith("| Lead") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 6:
            continue
        name, status, nxt = cells[0], cells[3], cells[5]
        if status in ("won", "lost", "parked") or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", nxt):
            continue
        try:
            if date.fromisoformat(nxt) <= today:
                out.append((nxt, status, name))
        except ValueError:
            continue
    return out


def production_due(today, label_dir):
    """Rows of the production calendar table whose 'By' date falls within the next 7 days."""
    out = []
    path = os.path.join(ROOT, "brands", label_dir, "production.md")
    if not os.path.exists(path):
        return out
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\|\s*\w{3}\s+(\d{1,2})\s+(\w{3})(?:\s+(\d{4}))?[^|]*\|\s*(.+?)\s*\|", line)
        if not m or m.group(2) not in MONTHS:
            continue
        day, mon = int(m.group(1)), MONTHS[m.group(2)]
        year = int(m.group(3)) if m.group(3) else (today.year if mon >= today.month else today.year + 1)
        try:
            d = date(year, mon, day)
        except ValueError:
            continue
        if today - timedelta(days=1) <= d <= today + timedelta(days=7):
            out.append((d, m.group(4)))
    return out


def week(today):
    end = today + timedelta(days=7)
    print(f"# Week ahead · {today.isoformat()} to {end.isoformat()}\n")
    print("## Posts")
    q = queue_due(today, 7)
    print("\n".join(f"- {d} {t} @{acct} [{status}] {name}" for d, t, acct, status, name in q) if q else "- none")
    for d, acct, frame, sticker in stories_due(today, 7):
        print(f"- {d} @{acct} story {frame} by hand (sticker: {sticker or 'none'})")
    print()
    labels = [os.path.basename(p) for p in sorted(glob.glob(os.path.join(ROOT, "brands", "*"))) if os.path.isdir(p)]
    for lab in labels:
        P = production_due(today, lab)
        if P:
            print(f"## {lab}: production steps")
            print("\n".join(f"- {d}: {step}" for d, step in sorted(P)) + "\n")
    L = leads_due(end)
    print("## Leads due by the end of the week")
    print("\n".join(f"- {n} ({s}, next {d})" for d, s, n in L) if L else "- none")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    today = date.fromisoformat(args[0]) if args else date.today()
    if "--week" in sys.argv:
        return week(today)
    print(f"# Today · {today.isoformat()} ({today.strftime('%A')})\n")
    routines = WEEKDAY_ROUTINES.get(today.weekday(), []) + ([MONTHDAY_ROUTINES[today.day]] if today.day in MONTHDAY_ROUTINES else [])
    print("## Routines today\n" + ("\n".join(f"- {r}" for r in routines) if routines else "- none") + "\n")
    q = queue_due(today)
    print("## Posts due today and tomorrow")
    if q:
        for d, t, acct, status, name in q:
            flag = "" if status == "approved" else "  <- not approved; it will not publish"
            print(f"- {d} {t} @{acct} [{status}] {name}{flag}")
    else:
        print("- none")
    for d, acct, frame, sticker in stories_due(today):
        print(f"- {d} @{acct} story {frame} by hand (sticker: {sticker or 'none'})")
    print()
    L = leads_due(today)
    print("## Leads with a next action due")
    print("\n".join(f"- {n} ({s}, next {d})" for d, s, n in L) if L else "- none")
    print()
    labels = [os.path.basename(p) for p in sorted(glob.glob(os.path.join(ROOT, "brands", "*"))) if os.path.isdir(p)]
    for lab in labels:
        P = production_due(today, lab)
        if P:
            print(f"## {lab}: production steps this week")
            print("\n".join(f"- {d}: {step}" for d, step in sorted(P)) + "\n")
    print("## Blockers")
    b = sr.blockers()
    exp = token_expiry(today)
    if exp:
        b = [f"Instagram token {'expired' if exp < today else 'expires'} {exp.isoformat()}: refresh it (marketing/instagram/credentials.md)"] + list(b)
    print("\n".join(f"- {x[:140]}" for x in b) if b else "- none")
    print("\nThen: run the routine, write the status line, `python3 tools/status_report.py`.")


if __name__ == "__main__":
    main()
