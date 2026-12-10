# Status board

Generated 2026-12-10 by `tools/status_report.py`. Do not edit; change the source files and run the script. Read this, then `CLAUDE.md`.

## Blockers

- hightidestudios.com serves an expired certificate (ZeroSSL, 10 Sep to 9 Dec 2026). Confirmed still expired 10 Dec 2026. Leo renews; then read the site and fold its voice into this brief.
- Freeport name: a search excerpt shows a live USPTO class 25 registration FREEPORT (reg. 5237222, Academy, Ltd., 2017). Lawyer to confirm in TSDR and search the runners; pre-screen says Port of Entry first, Declared second, drop Bonded (see `research/2026-12-10-freeport-runner-names.md`). Nothing printed or posted with the name until cleared. A rename is `python3 tools/rename_label.py --to "New Name" --apply --regenerate`.
- Freeport 001-01 and 001-02 use other companies' marks and a lyric: legal path to be chosen (see `brands/freeport/open-items.md`).

## Waiting on Leo

1. The name: book the lawyer's search (pack in `brands/freeport/legal/`, runners Port of Entry, Declared, Bonded). Everything with the name waits.
2. Yes / no per piece for 001-03 to 001-06; then the quote pack goes to three printers and three label makers (`brands/freeport/quotes/`).
3. Legal path for 001-01 and 001-02 (recommendation: the house-mark variant now, the originals later or never).
4. The public name (High Tide Studios or Hitai Studio) and whether both offer lists stand; then the site copy's headers. Studio Monthly prices at $52 an hour on the estimates in `goals/package-hours.md`: $1,500, or eight posts at $1,200 (recommended).
5. Wholesale share, minimum, payment terms and consignment yes or no for the stockist sheet (norms in `research/2026-12-10-wholesale-terms.md`: keystone would put the four pieces at $31 to $75; trial orders about $500 or six units a style; first orders usually prepaid).
6. Clear a first batch of leads (13 vetted; prep blocks ready) so the first-touch drafts can be written.
7. Credentials through the secure form: Instagram token and user ID (the steps and the image host choice are in `marketing/instagram/credentials.md`), Squarespace API key. Never in chat. With the key: confirm the Products API path on the developer site from your browser (`research/2026-12-10-squarespace-api.md`).
8. Certificate renewal on hightidestudios.com; then the drop-list page.
9. Customs Desk: a format and a host (hosts and fees in `research/2026-12-10-popup-hosts.md`), by 15 January.
10. Studio: wordmark draft 01, the about-page route, the one tee number for the site, client-name and photo permission for the feed, the Instagram bio (three options in `marketing/instagram/profile.md`), the pillar-label contrast fix (ink at 22 px or muted at 28 px, `brand/contrast.md`).
11. Freeport: the AI-content label rule per post (renders yes, typographic no), carrier and return-label cost for the policies page (the shipping brief's default is USPS Ground Advantage through a label service, pay-on-use return labels), Drop 002 yes to draw.
12. Tax: apply for the Certificate of Authority (free, at least 20 days before the first sale) and name an accountant to confirm `research/2026-12-10-sales-tax.md`; packaging: kraft or white mailers, a box for the hoodie.

From `goals/weekly/2026-W50.md`.

## This week's targets

1. Name decision taken and the rename, if any, run through the generators (Leo decides, agency runs; by Tuesday 23 December).
2. Quote pack sent to three printers and three label makers once the pieces are cleared (Leo sends, agency compares; by 8 January at the latest).
3. First batch of leads cleared and twelve first-touch drafts in Gmail (Leo clears, agency drafts; the week of 5 January).

## Goals (current quarter)

| Goal | Today |
|---|---|
| Ship Freeport Drop 001 "Port of Entry" in NYFW week (Feb 2027) | 6 artworks drawn (4 new as print files, 2 from the brief on legal hold), 0 sampled, name not cleared and now has a live class 25 conflict on paper |
| Audience for the drop: _(e.g. 1,000 Instagram followers for Freeport, 500 on the drop list)_ | _(current)_ |
| Studio revenue: _(e.g. 2 client engagements signed at Launch Kit price)_ | 0 |

Full text and lead measures: `goals/current-quarter.md`.

## Labels

- **freeport**: 2026-12-10: Lookbook shell built (`decks/lookbook.pdf`, eight pages; photo slots fill from `assets/photos/` after sample day, `python3 tools/freeport_lookbook.py`). Four Drop 002 declaration posts queued for March (awning stripe, tube sock, lashing strap, barrier tape), held on the name and the yes to draw. Waiting on Leo: the same list as `STATUS.md`. Next: sample day 22 Jan, then rebuild the lookbook.
  (`brands/freeport/status.md`)

## Instagram queue

- 59 queue files (draft 59); by account: freeport 24, studio 35. All pass `tools/queue_check.py`.
- Nothing publishes without Leo's approval per post (`status: approved`).

| Date | Account | Pillar | Status | File |
|---|---|---|---|---|
| 2027-01-06 11:00 | studio | teach | draft | `2027-01-06-teach-contrast.md` |
| 2027-01-08 11:00 | studio | process | draft | `2027-01-08-process-gap-tool.md` |
| 2027-01-11 11:00 | studio | work | draft | `2027-01-11-work-metrocard-tee.md` |
| 2027-01-13 11:00 | freeport | declaration | draft | `2027-01-13-freeport-declaration-thank-you.md` |
| 2027-01-13 11:00 | studio | teach | draft | `2027-01-13-teach-one-typeface.md` |
| 2027-01-15 11:00 | freeport | declaration | draft | `2027-01-15-freeport-declaration-stud-grid.md` |

## Pipeline

- Leads by status: new 13, parked 6.
- Clients: none yet.

## Decks

- `decks/2026-12-10-gap-tool-sheet` (PDF)
- `decks/2026-12-10-sample-case-study` (PDF)
- `decks/2026-12-10-sample-proposal` (PDF)
- `decks/2026-12-10-studio-capabilities` (PDF)
- `brands/freeport/decks/drop-001-line-sheet.pdf` (PDF)
- `brands/freeport/decks/drop-001-popup/deck.pdf` (PDF)
- `brands/freeport/decks/drop-001-stockist/deck.pdf` (PDF)
- `brands/freeport/decks/lookbook.pdf` (PDF)
- `brands/freeport/decks/production-calendar.pdf` (PDF)
- `brands/freeport/decks/wholesale-line-sheet.pdf` (PDF)
- `brands/freeport/decks/wholesale-order-form.pdf` (PDF)
- `brands/freeport/press/kit/press-kit.pdf` (PDF)

## Latest decisions

- 2026-12-10: The commit is gated on the check's exit code (`if [ $rc -eq 0 ]`), not run after it: one commit went in with a failing path check because `git add` followed the echo.
- 2026-12-10: A package must clear $60 an hour on the estimated hours (`goals/package-hours.md`); re-time after each real job. Studio Monthly fails on the first estimate and waits on Leo.
- 2026-12-10: Muted (#7a756d) on paper is 4.0:1, so muted is a large-text colour only (28 px and up on a post, 12 pt in print); small text is ink. Measured in `brand/contrast.md`; the 22 px pillar label on the post template is the one place that breaks it, fix owed to Leo.
- 2026-12-10: A product is visible on the store only when the catalog says `live`; `draft` and `retired` both stay hidden on push and on diff. The first review of the sync tool found it would have flipped every draft visible.

All of them: `goals/decisions.md`.

## Recent commits (this folder)

- 2026-12-10 Routines: the check gate before the weekly review, the re-tag diff, package re-time, palette change and sample day
- 2026-12-10 check.sh requires every tool to be in tools/README.md; status lines for Freeport and the sample client
- 2026-12-10 Four Drop 002 declaration posts for March (awning stripe, tube sock, lashing strap, barrier tape), held on the name and the yes to draw
- 2026-12-10 Two March teach reels (one window, alt text) rendered and queued; previews and status refreshed
- 2026-12-10 check.sh smoke-runs contrast, margin and the launch email (and fails if the sample email drifts); START-HERE points at the new sheets
- 2026-12-10 Eight March studio posts queued and rendered (teach, process, work, studio, offer); previews refreshed
- 2026-12-10 Freeport lookbook shell: eight pages from the catalog, photo slots named for the sample-day selects
- 2026-12-10 Package hours check: estimated hours and rate per package; Studio Monthly under the floor, decision owed
