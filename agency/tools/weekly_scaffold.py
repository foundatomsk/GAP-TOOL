#!/usr/bin/env python3
"""Scaffold next week's review with the numbers read from the files.

    python3 tools/weekly_scaffold.py             # prints the skeleton for the coming ISO week
    python3 tools/weekly_scaffold.py --write     # writes goals/weekly/YYYY-WNN.md if it does not exist

The sections come from goals/weekly/README.md. The numbers table is filled from what can be read without
an API: pieces drawn (print files per piece), posts queued per account, leads by status, clients with a
folder, decisions logged; last week's column is copied from the previous review's "This week". Followers,
the drop list and anything that needs a login are left as "not readable" for a person to fill. The
Waiting on Leo list is carried over from the previous review, each line marked (carried), so the review
starts from what was still open rather than from memory. /weekly-review then writes the prose.
"""
import datetime as dt
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import status_report as sr  # noqa: E402

TODAY = dt.date.today()


def next_week_id(today=TODAY):
    # the review is written on a Monday for the week that starts; if today is not Monday, use the coming Monday
    monday = today + dt.timedelta(days=(7 - today.weekday()) % 7)
    y, w, _ = monday.isocalendar()
    return f"{y}-W{w:02d}", monday


def previous_review():
    files = sorted(glob.glob(os.path.join(ROOT, "goals", "weekly", "*-W*.md")))
    return files[-1] if files else None


def last_numbers(path):
    out = {}
    if not path:
        return out
    text = open(path, encoding="utf-8").read()
    sec = sr.section(text, "Numbers")
    for ln in sec:
        if ln.startswith("|") and not ln.startswith("|---") and not ln.startswith("| Goal"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if len(cells) >= 3:
                out[cells[0]] = cells[2]
    return out


def carried_waiting(path):
    if not path:
        return []
    text = open(path, encoding="utf-8").read()
    sec = sr.section(text, "Waiting on Leo")
    return [re.sub(r"^\d+\.\s*", "", ln).strip() for ln in sec if re.match(r"^\d+\.", ln.strip())]


def pieces_drawn():
    files = glob.glob(os.path.join(ROOT, "brands", "freeport", "print", "001-*.svg"))
    return len({os.path.basename(f)[:6] for f in files})


def numbers():
    total, _errors, by_status, by_account, _up = sr.queue()
    lead_rows, _due = sr.leads()
    touched = sum(n for st, n in lead_rows.items() if st in ("contacted", "replied", "call", "proposal", "won", "lost"))
    lead_status = ", ".join(f"{st} {n}" for st, n in sorted(lead_rows.items()))
    decisions = len([ln for ln in sr.read("goals/decisions.md").splitlines() if ln.startswith("- ")])
    return [
        ("Drop 001 pieces drawn / sampled / live", f"{pieces_drawn()} with print files / 0 / 0 (sampled and live: fill by hand)"),
        ("Freeport followers / drop list", "not readable (no account yet)"),
        ("Client engagements signed", f"{len(sr.clients())} folders; signed: fill by hand"),
        ("Leads touched / vetted", f"{touched} / {sum(lead_rows.values())} rows ({lead_status}; vetted: see the research files)"),
        ("Posts queued (studio / Freeport)", f"{by_account.get('studio', 0)} / {by_account.get('freeport', 0)}"
                                             f" ({by_status.get('approved', 0)} approved, {by_status.get('published', 0)} published)"),
        ("Decisions logged", str(decisions)),
    ]


def scaffold():
    week, monday = next_week_id()
    prev = previous_review()
    last = last_numbers(prev)
    rows = numbers()
    lines = [f"# Week {week}", "",
             f"*Scaffold written {TODAY:%-d %B %Y} by `tools/weekly_scaffold.py` for the week of {monday:%-d %B}; "
             f"numbers read from the files, prose to be written by `/weekly-review`.*", "",
             "## Shipped", "- ", "", "## Slipped (and why)", "- ", "", "## Waiting on Leo"]
    carried = carried_waiting(prev)
    for i, item in enumerate(carried, 1):
        lines.append(f"{i}. {item} (carried)")
    if not carried:
        lines.append("1. ")
    lines += ["", "## Targets for next week (three)", "1. ", "2. ", "3. ", "",
              "## Numbers (goal metrics this week vs last)", "| Goal | Last week | This week |", "|---|---|---|"]
    for goal, now in rows:
        lines.append(f"| {goal} | {last.get(goal, '—')} | {now} |")
    lines.append("")
    return week, "\n".join(lines)


def main():
    week, text = scaffold()
    if "--write" in sys.argv:
        path = os.path.join(ROOT, "goals", "weekly", week + ".md")
        if os.path.exists(path):
            sys.exit(f"{os.path.relpath(path, ROOT)} exists; not overwritten")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote", os.path.relpath(path, ROOT))
    else:
        print(text)


if __name__ == "__main__":
    main()
