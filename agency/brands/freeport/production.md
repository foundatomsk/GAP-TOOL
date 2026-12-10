# Production plan: Drop 001, backwards from Thursday 11 February 2027

*Draft, 10 December 2026. Lead times are the usual New York screen-print and label ranges, not quotes; the printer
quotes (step 4) replace them. Every step waits on the one before it, so the name decision is the whole schedule.*

| By | Step | Who | Needs |
|---|---|---|---|
| Fri 19 Dec 2026 | Lawyer's search booked and back: FREEPORT confirmed or not, Port of Entry and Declared searched | Leo + lawyer | `research/2026-12-10-freeport-runner-names.md` |
| Tue 23 Dec | Name decided. Rename, if any, run (`tools/rename_label.py --apply --regenerate`); yes/no per piece for 001-03 to 001-06; legal path for 001-01 and 001-02 | Leo, then agency | the packet in `goals/packets/` |
| Mon 4 Jan 2027 | Fonts outlined and separations exported per piece (one file per ink per placement); line sheet and spec sheets regenerated with the final name | agency | the yes per piece |
| Fri 8 Jan | Three printer quotes in (spec sheets + line sheet; runs 100 to 150, one red, puff on 001-04, sleeve print on 001-05); three woven-label quotes; packaging lot (tags, cards, stickers per `spec/packaging.md`) on the same RFQ | Leo sends, agency compares | `quotes/rfq-printers.md`, `quotes/rfq-labels.md` (emails, attachments, the twelve questions), `quotes/comparison.md` (blank); shortlist in `research/2026-12-10-printers.md` |
| Mon 11 Jan | Printer and label maker chosen; blanks ordered (7.5 oz boxy tees and long sleeve, 14 oz fleece hoodie, two colourways each); woven labels ordered (2 to 3 weeks) | Leo pays, agency briefs | quotes; blank availability confirmed, hoodie first |
| Wed 13 Jan | Instagram run-up starts (first Declaration post) | Leo approves per post | name cleared; account live; `/list` page live |
| Fri 22 Jan | Size-M samples of the four pieces reviewed; sample photography; fit notes back to the printer (the review table and the 26-frame shot list are in `spec/sample-day.md`) | Leo | samples |
| Wed 27 Jan | Strike-offs on the actual blanks signed (the checks in each spec sheet: red on olive, puff height, sleeve registration) | Leo | strike-offs |
| Mon 1 Feb | Woven labels delivered to the printer or sewer; print run starts (5 working days) | printer | labels, signed strike-offs |
| Mon 8 Feb | Stock received and counted; product photography replaces the renders in `store/catalog.yaml`; stock numbers entered; `/sync-store` diff approved and pushed | Leo, agency | stock |
| Wed 10 Feb | Launch email drafted in Email Campaigns from `marketing/campaigns/2027-02-drop-001/assets/launch-email.html`; press release approved | agency drafts, Leo approves | list size |
| Thu 11 Feb, 10:00 | Launch email sent to the list | Leo presses send | |
| Thu 11 Feb, 11:00 | Products live; Cleared carousel posts; release goes out (hour by hour in `marketing/campaigns/2027-02-drop-001/drop-day.md`; replies in `copy/replies.md`) | Leo | |
| 12 to 25 Feb | Sell-through, stockist allocation ships the week of 15 Feb; results in `marketing/campaigns/2027-02-drop-001/results.md` | agency reports | |

## What slips what
- Name not decided by 23 Dec: every date moves by the same number of days; the drop still holds if the name lands by
  **8 January** (the quotes can go out with a placeholder name as long as no artwork is printed).
- Hoodie blank unavailable in 14 oz boxy: swap to the nearest stocked weight and note it on the spec sheet, or drop
  001-06 to a later drop. Decide at the quote stage, not at the strike-off.
- Woven labels late: the pieces can ship with the printed inside-neck declaration only, and the woven label is sewn
  on the second run. Say so on the product page if it happens.

## Costs (estimates until quotes)
Print cost estimates per piece are in `research/2026-12-10-freeport-name-and-calendar.md`. The run is 100 to 150
units per piece; nothing is ordered until Leo says yes per piece and approves the quote.
