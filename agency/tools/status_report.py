#!/usr/bin/env python3
"""Build STATUS.md, the one-page "read me first" board for the agency folder.

Everything on the board is read from files that already exist, so it is never
edited by hand: run this after a session and commit the result.

    python3 tools/status_report.py            # writes agency/STATUS.md
    python3 tools/status_report.py --print    # prints instead of writing

Sources
  CLAUDE.md                     Known blockers
  goals/weekly/<latest>.md      Waiting on Leo, Targets for next week
  goals/current-quarter.md      goal headings and "Metric today" lines
  goals/decisions.md            latest decisions
  brands/*/status.md            last status line per label
  marketing/instagram/queue/    counts and the next posts (via queue_check)
  pipeline/leads.md             rows by status, rows due
  clients/                      client folders
  decks/, brands/*/decks/       decks present
  git log                       last commits in this folder
"""
import datetime as dt
import glob
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
import queue_check  # noqa: E402

TODAY = dt.date.today()


def read(rel):
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        return ""
    with open(p, encoding="utf-8") as f:
        return f.read()


def section(text, heading):
    """Lines under a markdown heading (any level) up to the next heading of the
    same or higher level."""
    lines = text.splitlines()
    out, level, on = [], None, False
    for ln in lines:
        m = re.match(r"^(#+)\s+(.*)", ln)
        if m:
            if on and len(m.group(1)) <= level:
                break
            if m.group(2).strip().lower().startswith(heading.lower()):
                on, level = True, len(m.group(1))
                continue
        elif on:
            out.append(ln)
    return out


def bullets(lines):
    items = []
    for ln in lines:
        m = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*)", ln)
        if m:
            items.append(m.group(1).strip())
        elif items and ln.startswith("  ") and ln.strip():
            items[-1] += " " + ln.strip()
    return items


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


# ---------------------------------------------------------------- sources

def blockers():
    return bullets(section(read("CLAUDE.md"), "Known blockers"))


def latest_weekly():
    files = sorted(f for f in glob.glob(os.path.join(ROOT, "goals", "weekly", "*.md"))
                   if re.fullmatch(r"\d{4}-W\d{2}\.md", os.path.basename(f)))
    return files[-1] if files else None


def waiting_on_leo():
    w = latest_weekly()
    if not w:
        return None, [], []
    text = read(rel(w))
    return rel(w), bullets(section(text, "Waiting on Leo")), bullets(section(text, "Targets"))


def goals():
    text = read("goals/current-quarter.md")
    out = []
    cur = None
    for ln in text.splitlines():
        m = re.match(r"^##\s+(\d+)\.\s+(.*)", ln)
        if m:
            cur = {"title": m.group(2).strip(), "today": ""}
            out.append(cur)
            continue
        if cur is not None:
            m = re.match(r"^\s*-\s*Metric today[^:]*:\s*(.*)", ln)
            if m:
                cur["today"] = m.group(1).strip()
    return out


def decisions(n=4):
    items = bullets(read("goals/decisions.md").splitlines())
    return items[-n:][::-1]   # newest first; the file is appended in date order


def brand_status():
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "brands", "*", "status.md"))):
        name = os.path.basename(os.path.dirname(p))
        items = bullets(read(rel(p)).splitlines())
        if items:
            out.append((name, items[-1], rel(p)))
    return out


def queue():
    files = sorted(glob.glob(os.path.join(queue_check.QUEUE, "*.md")))
    files = [f for f in files if not os.path.basename(f).startswith("_")]
    items, errors = [], 0
    for f in files:
        errs, _warns, meta = queue_check.check(f)
        errors += 1 if errs else 0
        if meta:
            items.append((meta, f))
    by_status, by_account = {}, {}
    for meta, _ in items:
        by_status[meta.get("status", "?")] = by_status.get(meta.get("status", "?"), 0) + 1
        by_account[meta.get("account", "?")] = by_account.get(meta.get("account", "?"), 0) + 1
    upcoming = []
    for meta, f in items:
        d = meta.get("date") or meta.get("publish_date") or meta.get("scheduled")
        try:
            day = dt.date.fromisoformat(str(d)[:10])
        except (TypeError, ValueError):
            continue
        if day >= TODAY and meta.get("status") != "published":
            upcoming.append((day, meta.get("time", ""), meta.get("account", ""),
                             meta.get("pillar", ""), meta.get("status", ""), os.path.basename(f)))
    upcoming.sort()
    return len(items), errors, by_status, by_account, upcoming[:6]


def leads():
    text = read("pipeline/leads.md")
    rows, due = {}, []
    for ln in text.splitlines():
        if not ln.startswith("|") or ln.startswith("|---") or ln.startswith("| Lead"):
            continue
        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cells) < 6:
            continue
        name, status, nxt = cells[0], cells[3], cells[5]
        rows[status] = rows.get(status, 0) + 1
        try:
            if dt.date.fromisoformat(nxt) <= TODAY:
                due.append(name)
        except ValueError:
            pass
    return rows, due


def clients():
    return sorted(d for d in os.listdir(os.path.join(ROOT, "clients"))
                  if os.path.isdir(os.path.join(ROOT, "clients", d)) and not d.startswith("_"))


def decks():
    out = []
    for d in sorted(glob.glob(os.path.join(ROOT, "decks", "*"))):
        if os.path.isdir(d):
            has_pdf = bool(glob.glob(os.path.join(d, "*.pdf")))
            out.append((rel(d), "PDF" if has_pdf else "HTML only"))
    for p in sorted(glob.glob(os.path.join(ROOT, "brands", "*", "decks", "*.pdf")) +
                    glob.glob(os.path.join(ROOT, "brands", "*", "decks", "*", "*.pdf")) +
                    glob.glob(os.path.join(ROOT, "brands", "*", "press", "kit", "*.pdf"))):
        out.append((rel(p), "PDF"))
    return out


def commits(n=8):
    try:
        out = subprocess.check_output(
            ["git", "log", f"-{n}", "--date=short", "--format=%ad %s", "--", "."],
            cwd=ROOT, text=True, stderr=subprocess.DEVNULL)
    except (OSError, subprocess.CalledProcessError):
        return []
    return [ln for ln in out.splitlines() if ln.strip()]


# ---------------------------------------------------------------- render

def render():
    L = []
    w = L.append
    w("# Status board")
    w("")
    w(f"Generated {TODAY.isoformat()} by `tools/status_report.py`. Do not edit; "
      "change the source files and run the script. Read this, then `CLAUDE.md`.")
    w("")

    bl = blockers()
    w("## Blockers")
    w("")
    if bl:
        for b in bl:
            w(f"- {b}")
    else:
        w("- None listed in `CLAUDE.md`.")
    w("")

    weekly, waiting, targets = waiting_on_leo()
    w("## Waiting on Leo")
    w("")
    if waiting:
        for i, item in enumerate(waiting, 1):
            w(f"{i}. {item}")
        w("")
        w(f"From `{weekly}`.")
    else:
        w("- Nothing recorded. Write the weekly review.")
    w("")

    if targets:
        w("## This week's targets")
        w("")
        for i, t in enumerate(targets, 1):
            w(f"{i}. {t}")
        w("")

    w("## Goals (current quarter)")
    w("")
    w("| Goal | Today |")
    w("|---|---|")
    for g in goals():
        w(f"| {g['title']} | {g['today'] or '_not measured_'} |")
    w("")
    w("Full text and lead measures: `goals/current-quarter.md`.")
    w("")

    w("## Labels")
    w("")
    for name, last, path in brand_status():
        w(f"- **{name}**: {last}")
        w(f"  (`{path}`)")
    if not brand_status():
        w("- No label status files.")
    w("")

    n, errors, by_status, by_account, upcoming = queue()
    w("## Instagram queue")
    w("")
    st = ", ".join(f"{k} {v}" for k, v in sorted(by_status.items()))
    ac = ", ".join(f"{k} {v}" for k, v in sorted(by_account.items()))
    w(f"- {n} queue files ({st}); by account: {ac}. "
      f"{'All pass' if errors == 0 else str(errors) + ' fail'} `tools/queue_check.py`.")
    w("- Nothing publishes without Leo's approval per post (`status: approved`).")
    if upcoming:
        w("")
        w("| Date | Account | Pillar | Status | File |")
        w("|---|---|---|---|---|")
        for day, t, acct, pillar, status, fn in upcoming:
            w(f"| {day} {t} | {acct} | {pillar} | {status} | `{fn}` |")
    w("")

    rows, due = leads()
    w("## Pipeline")
    w("")
    if rows:
        w("- Leads by status: " + ", ".join(f"{k} {v}" for k, v in sorted(rows.items())) + ".")
    else:
        w("- No leads.")
    if due:
        w(f"- Due for a touch today or earlier: {', '.join(due)}.")
    cl = clients()
    w(f"- Clients: {', '.join(cl) if cl else 'none yet'}.")
    w("")

    w("## Decks")
    w("")
    for path, kind in decks():
        w(f"- `{path}` ({kind})")
    w("")

    w("## Latest decisions")
    w("")
    for d in decisions():
        w(f"- {d}")
    w("")
    w("All of them: `goals/decisions.md`.")
    w("")

    c = commits()
    if c:
        w("## Recent commits (this folder)")
        w("")
        for ln in c:
            w(f"- {ln}")
        w("")

    return "\n".join(L).rstrip() + "\n"


def main():
    text = render()
    if "--print" in sys.argv:
        sys.stdout.write(text)
        return
    out = os.path.join(ROOT, "STATUS.md")
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {rel(out)} ({len(text.splitlines())} lines)")


if __name__ == "__main__":
    main()
