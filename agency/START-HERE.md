# Start here (for Leo)

One page on how to run the studio from this folder. The model reads `CLAUDE.md`; this page is for you.

## Each session, in this order
1. Open `STATUS.md`. It is generated and one page: blockers, what waits on you, the queue, the pipeline.
2. Say what you want in plain words. "Draft three posts for the week." "Write the proposal for Marlow." "Research X."
   The model picks the skill (`/post`, `/client`, `/deck`, `/outreach`, `/research`, `/weekly-review`, `/sync-store`).
3. Anything outward comes back as a draft: a queue file, a Gmail draft, a catalog diff, a deck. Say yes, change it, or no.
   Yes means you press the button (publish, send, push) or tell the model to, per post, per email, per sync.
4. The session ends with a status line in the folder it touched and a regenerated `STATUS.md`.

## What only you do
- Money, legal, and anything with another company's mark or a lyric.
- Credentials: through the secure form in the session, never typed in chat.
- The name, the yes per piece, the sign-off on every post and email.

## Where to look
| For | Open |
|---|---|
| the decisions owed, in order | `STATUS.md`, "Waiting on Leo", or the latest `goals/packets/<date>/packet.pdf` |
| what is due today or this week | `python3 tools/today.py` or `--week` |
| the Instagram plan | `marketing/instagram/calendar.png`, `grid-studio.png`, `grid-freeport.png` |
| Freeport, everything | `brands/freeport/README.md` |
| a client job | `clients/<name>/status.md` |
| the price list and the rules | `CLAUDE.md`; hours and rate per package in `goals/package-hours.md` |
| which colour may sit on which | `brand/contrast.md` |
| what Drop 001 looks like on paper | `brands/freeport/decks/lookbook.pdf` (photo slots fill after sample day) |
| the research behind a number | `research/README.md` |

## Commands you might type yourself
```
python3 tools/today.py              # what is due today
python3 tools/status_report.py      # rebuild STATUS.md
sh ../check.sh agency               # every check (queue, catalog, prose, tools)
python3 tools/new_client.py "Name"  # open a client folder
python3 tools/path_check.py         # every path named in the Markdown exists
```

## When the name clears
```
python3 tools/rename_label.py --to "New Name" --apply --regenerate
```
Then read the three places it tells you to read by hand.
