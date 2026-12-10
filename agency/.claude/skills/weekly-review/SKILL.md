---
name: weekly-review
description: Monday review: what shipped, what slipped, what waits on Leo, three targets for the week, goal numbers.
---

# /weekly-review

1. Run `python3 tools/weekly_scaffold.py --write`: it creates the week's file with the numbers read from the files and last week's Waiting on Leo list carried over. Then read `goals/current-quarter.md`, the previous file in `goals/weekly/`, every `clients/*/status.md`, `pipeline/leads.md`, the Instagram queue and `marketing/instagram/published/`.
2. Fill the scaffold (`goals/weekly/YYYY-WW.md`, sections per `goals/weekly/README.md`): shipped, slipped, prune the carried list to what is still open, targets, and the by-hand numbers.
3. Numbers: for each quarterly goal, this week vs last week. If a metric cannot be read (no API access yet), say so rather than guess.
4. Targets: three for the week, each tied to a goal, each with an owner (Leo or agency) and a day.
5. Flags: anything waiting on Leo for more than a week, any lead with no touch in 14 days, any client with no status line in 7 days.
6. Keep it under 400 words. Leo reads it on a phone.
7. Run `python3 tools/status_report.py` so `STATUS.md` carries the new Waiting on Leo list and targets.
8. Run `python3 tools/review_packet.py` and point Leo at `goals/packets/<date>/packet.pdf`.
