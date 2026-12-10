# Routines

Scheduled sessions that keep the agency moving without anyone typing. Each
starts fresh, reads `CLAUDE.md`, does one job, writes its output to the repo,
and surfaces only what needs a decision. Set them up once the agency has its
own repository; the prompts below are the ones to paste in.

Times are suggestions in Leo's local time; pick a timezone when creating them. Every routine starts with `python3 tools/today.py`, which names the routine, the posts and leads due, and the blockers.

| Routine | When | Job | Output |
|---|---|---|---|
| Weekly review | Monday 08:45 | `/weekly-review`, then `python3 tools/status_report.py` and `python3 tools/review_packet.py`; `sh ../check.sh agency` from the repository root must pass first (queue, prose, paths, tools) | `goals/weekly/YYYY-WW.md`, next week's targets, `STATUS.md`, `goals/packets/<date>/packet.pdf` |
| Content queue (run `python3 tools/queue_check.py --schedule` first, `python3 tools/grid_preview.py` and `python3 tools/calendar_preview.py` after any reorder) | Daily 09:10 | check the Instagram queue, draft the next 3 days if thin; remind Leo of story frames due by hand (`marketing/instagram/stories.md`) | files in `marketing/instagram/queue/` |
| Follow-ups | Tue & Thu 10:15 | leads whose next action is due | Gmail drafts, `pipeline/leads.md` updated |
| Research digest | Friday 14:20 | trends, competitors, platform changes | `research/YYYY-MM-DD-digest.md` |
| Store audit | 1st of month 09:30 | catalog vs. Squarespace, stock, stale listings | `store/audit-YYYY-MM.md`, proposed sync |
| Goal check | 15th of month 09:30 | progress on the quarter's three goals | section appended to `goals/current-quarter.md` |
| Streetwear scan | Wednesday 11:10 | Highsnobiety, Complex, brand sites: drops, collabs, anything near Freeport's lane | `research/YYYY-MM-DD-streetwear.md`, Freeport status line |
| Tee data re-tag | 3rd of month 10:30 | re-tag the Tee Design Breakdown in the dashboard, export to `research/data/tees-<month>.csv`, run `python3 tools/tee_data.py <new> --diff <previous>` | dated research file with the diff table; updated table in `brands/freeport/brief.md` |
| Package re-time | after each client job closes | hours per step from the job's `status.md` against `goals/package-hours.md`; a package under $60 an hour gets a decision line | measured column in `goals/package-hours.md` |
| Palette change | whenever a colour or type value changes | `python3 tools/contrast.py --table`, update `brand/contrast.md`, regenerate the templates and posts that use the colour | `brand/contrast.md`, re-rendered assets |
| Sample day | 22 January 2027 | review table and shot list in `brands/freeport/spec/sample-day.md`; name the selects as `brands/freeport/assets/photos/README.md` says; `python3 tools/freeport_lookbook.py` | photos in `brands/freeport/assets/photos/`, lookbook with photographs |

## Prompts

### Weekly review
```
Run /weekly-review. Start with python3 tools/weekly_scaffold.py --write, then read goals/current-quarter.md, last week's review in
goals/weekly/, every clients/*/status.md and pipeline/leads.md. Write this
week's review: what shipped, what slipped and why, what is waiting on Leo,
three targets for the week. Flag anything blocked for more than a week.
```

### Content queue
```
Run /post in planning mode. Read marketing/instagram/content-pillars.md and the
queue. If fewer than 3 posts are scheduled for the next 3 days, draft enough to
cover them, rotating pillars, each as a queue file with caption, asset spec and
proposed date. Do not publish anything.
```

### Follow-ups
```
Run /outreach in follow-up mode. In pipeline/leads.md find leads whose next
action date is today or earlier. For each, draft the follow-up in Gmail using
the cadence in pipeline/cadence.md, update the row, and list the drafts
waiting for approval.
```

### Research digest
```
Run /research in digest mode: changes to Instagram and Squarespace that affect
us, three competitors' notable moves, one trend worth a post or a service.
Write research/<date>-digest.md with sources. End with two concrete
suggestions and which goal each serves.
```

### Store audit
```
Run /sync-store in audit mode. Compare store/catalog.yaml with the live
Squarespace catalog. List differences, out-of-stock items, listings with no
sale in 60 days and products missing images or descriptions. Propose the sync
and any listings to retire. Do not push changes.
```

### Goal check
```
Read goals/current-quarter.md. For each of the three goals, state the metric
today versus target, what moved it, and the single most useful action in the
next two weeks. Append it to the file under a dated heading.
```

### Streetwear scan
```
Run /research in brief mode on streetwear this week: Highsnobiety, Complex,
WWD, SSENSE and the pages of the twelve brands in brands/freeport/brief.md.
Hypebeast blocks automated readers; use search excerpts and say so. Note
drops, collabs and anything close to Freeport's codes (declarations, stamps,
forms, one-ink tees, found text). Write research/<date>-streetwear.md and
append one line to brands/freeport/status.md.
```

### Tee data re-tag
```
Read the Tee Design Breakdown's rows: ArtifactData list on the dashboard
(https://claude.ai/artifact/1saaFyQg6mxMmcGeTCPoYn), collection datasets,
document tees, then fetch the asset it names with Artifact read. Save a slim
copy as research/data/tees-YYYY-MM.csv and diff it against last month's file:
new rows, dropped rows, changed prices. Run `python3 tools/tee_data.py research/data/tees-YYYY-MM.csv --diff
research/data/tees-<previous>.csv` and paste its table and row changes into
research/YYYY-MM-DD-tee-data.md. Say in one
paragraph whether the three findings (the empty cell for forms and stamps,
one ink is normal, boxy plus one colour prices at a $58 median) still hold.
If the dashboard has not been re-tagged since last month, say so and stop;
the tagging itself happens in the dashboard, not here.
```
