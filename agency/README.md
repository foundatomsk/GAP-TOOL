# Studio HQ

This folder is the operating system of an AI-run design agency. Every session
that works on the agency starts here, reads `CLAUDE.md`, and leaves its output
in these folders so nothing lives only in a chat.

It is self-contained. When the agency gets its own repository, move this
folder's contents to the repository root and nothing else changes.

```
START-HERE.md             one page for Leo: how a session runs, what only he does, where to look
STATUS.md                 generated one-page board: blockers, waiting on Leo, goals, queue, pipeline
                          (python3 tools/today.py prints the day's list; --week the week ahead)
CLAUDE.md                 standing brief: who we are, voice, rules, approval boundaries
ROUTINES.md               the scheduled jobs and the prompts they run
goals/                    quarterly goals, weekly reviews, approval packets for Leo
brand/                    identity: palette, type, voice, templates, the one-page guide
clients/                  one folder per client: intake, brief, status, emails, handoff; a filled sample
brands/                   the studio's own labels (Freeport): brief, codes, drops, spec, print, artwork,
                          stories, press kit, legal pack, quote pack, production plan
pipeline/                 leads, first-touch prep per lead, sample frames (mocks/), outreach templates, cadence
marketing/instagram/      content pillars, post queue, published log, grid and calendar previews, stories
marketing/campaigns/      promotions and launches
marketing/site/           copy for the site pages, pasted into Squarespace after approval
store/                    product catalog (source of truth for Squarespace)
research/                 dated briefs, ideation, competitor and trend notes
decks/                    proposals, case studies and sell sheets, built from deck.yaml specs
tools/                    scripts: the day's list, status board, queue check, publish, sync, render,
                          artwork, posts, reels, stories, decks, PDFs, rename (tools/README.md lists them)
.claude/skills/           department playbooks (/post, /outreach, /deck, ...)
.claude/agents/           staff roles (researcher, copywriter, designer, account manager)
```

## How work flows

1. A request arrives (from you in a session, or from a Routine on schedule).
2. The session reads `CLAUDE.md` and the folder for the job.
3. It does the job with the matching skill, drafts anything outward-facing, and
   writes the result where the layout says.
4. Anything that leaves the building (a post, an email, a price change) waits
   for your approval unless `CLAUDE.md` says that kind of job is cleared.
5. The weekly review reads what happened and sets next week's targets.

## First things to fill in

Open `CLAUDE.md` and answer the intake questions at the top. Everything else
is templated and works with placeholders until then.
