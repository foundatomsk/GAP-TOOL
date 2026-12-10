# Routines

Scheduled sessions that keep the agency moving without anyone typing. Each
starts fresh, reads `CLAUDE.md`, does one job, writes its output to the repo,
and surfaces only what needs a decision. Set them up once the agency has its
own repository; the prompts below are the ones to paste in.

Times are suggestions in Leo's local time; pick a timezone when creating them.

| Routine | When | Job | Output |
|---|---|---|---|
| Weekly review | Monday 08:45 | `/weekly-review` | `goals/weekly/YYYY-WW.md`, next week's targets |
| Content queue | Daily 09:10 | check the Instagram queue, draft the next 3 days if thin | files in `marketing/instagram/queue/` |
| Follow-ups | Tue & Thu 10:15 | leads whose next action is due | Gmail drafts, `pipeline/leads.md` updated |
| Research digest | Friday 14:20 | trends, competitors, platform changes | `research/YYYY-MM-DD-digest.md` |
| Store audit | 1st of month 09:30 | catalog vs. Squarespace, stock, stale listings | `store/audit-YYYY-MM.md`, proposed sync |
| Goal check | 15th of month 09:30 | progress on the quarter's three goals | section appended to `goals/current-quarter.md` |

## Prompts

### Weekly review
```
Run /weekly-review. Read goals/current-quarter.md, last week's review in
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
