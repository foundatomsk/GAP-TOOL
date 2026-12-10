# Freeport (working name): the folder

The label's memory. Start with `status.md` (one line per session, newest at the foot), then `open-items.md`
(what needs a person). The name comes through `tools/rename_label.py` everywhere; nothing is edited by hand for it.

| Where | What |
|---|---|
| `brief.md`, `house-codes.md` | the brief (summary of Draft 01) and the six house codes every piece obeys |
| `drop-001.md`, `drop-002.md` | the drops: pieces, references, prices, open questions |
| `spec/` | a tech-pack-lite sheet per piece, the shared print block, the size grade, the packaging spec, the sample-day sheet |
| `print/` | print-ready SVGs per placement, woven labels, the pop-up kit (`popup/`), the packaging kit (`packaging/`), Drop 002 stripe orders |
| `assets/` | renders: previews, mockups, store images, posts, reels, stories, pop-up and packaging previews; `photos/` once samples are shot |
| `copy/` | boilerplate, product pages, drop notes, drop-week replies |
| `decks/` | the production line sheet (7 pages), the wholesale line sheet and order form, the stockist deck, the Customs Desk pop-up deck and run of show, the production calendar page, the lookbook shell (photo slots filled after sample day) |
| `press/` | release, fact sheet, images note, pitches, outlet list, the press kit PDF |
| `legal/` | the lawyer's clearance brief and the email that sends it |
| `quotes/` | printer and label RFQs with the questions a quote must answer, the comparison table |
| `production.md` | the plan backwards from Thursday 11 February 2027, and what slips what; the online drop day itself is `marketing/campaigns/2027-02-drop-001/drop-day.md` |
| `stockists.md` | candidate stores, the stockist email, the terms Leo sets |
| `open-items.md`, `status.md` | what needs a person; what each session did |

Generators (all in `tools/`): `freeport_artwork.py` (print files, labels, previews, mockups), `freeport_posts.py`
(the run-up posts), `reels.py`, `freeport_stories.py`, `freeport_campaign.py` (avatar, highlights, holding page,
email), `freeport_deck.py` (stockist deck), `freeport_presskit.py`, `freeport_linesheet.py` (line sheet and order
form), `freeport_popup.py` (pop-up kit), `freeport_packaging.py` (packaging kit), `freeport_drop002.py`, `freeport_margin.py` (margins from the quotes), `rename_label.py --regenerate` (all of them).

Rules that never move: one ink per drop; objects, never emblems; every reference declared on the label; nothing with
another company's mark or a lyric ships without a legal path; nothing printed or posted with the name until it clears.
