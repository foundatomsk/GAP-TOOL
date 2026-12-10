---
name: deck
description: Build proposals, pitch and case-study decks from the brand template and a client brief.
---

# /deck

Input: a client folder or a one-line brief. Output: a folder in `decks/` with the deck, a PDF export and `notes.md`.

## Proposal (default, 8 to 10 slides)
1. Cover: client name, "Proposal", date.
2. What we heard: their goal in their words (from `clients/<name>/brief.md`).
3. The gap: three observations, each with a screenshot or example.
4. The idea: one sentence, one image.
5. What we'll make: deliverables list, from the package in `CLAUDE.md`.
6. How it looks: two or three mock slides using their assets and our system.
7. Timeline: weeks, milestones, what we need from them.
8. Price: the package, what's included, what's extra.
9. Next step: one action, one date.

## Rules
- Build with `python3 tools/deck_build.py decks/<folder>/deck.yaml --pdf` (slide types in the script's docstring). `theme: studio` is the default; use `editorial` for a deck that should sit next to the studio's own capabilities deck, `freeport` for anything under that label. Copy `decks/2026-12-10-sample-proposal/deck.yaml` as the starting spec for a proposal, `decks/2026-12-10-sample-case-study/deck.yaml` for a case study (brief, method in three, the graphic, what the client said, what was handed over, next). Make a `.pptx` only if the client asks for one.
- One idea per slide, headline states the point, body under 40 words.
- Every number comes from `CLAUDE.md` or the brief. No invented metrics.
- Save as `decks/YYYY-MM-DD-<client>-<type>/`, export PDF, write `notes.md`, draft the cover email in Gmail. Do not send.
