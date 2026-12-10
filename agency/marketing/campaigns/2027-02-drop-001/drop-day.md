# Drop day online: Thursday 11 February 2027

*10 December 2026. The hour-by-hour for the online side of Drop 001, written so the agency and Leo run it
from one page. The Customs Desk has its own sheet (`brands/freeport/decks/drop-001-popup/run-of-show.md`)
and runs on the weekend after, not on drop day. Times are New York. Nothing here is started until the name
is cleared, the certificate is renewed and the products are approved; every outward step below is Leo's hand
on the button, the agency drafts and checks.*

## The week before

| When | What | Who | Where |
|---|---|---|---|
| Mon 8 Feb | Stock counted and entered per size; product photos replace the renders; `/sync-store` diff approved and pushed with products still hidden | Leo counts, agency syncs | `store/catalog.yaml` |
| Tue 9 Feb | Test order placed and refunded on a hidden product: checkout, tax on the hoodie, no tax on the tee, shipping rate, the order email, the refund | Leo | the store, `store/README.md` (tax) |
| Tue 9 Feb | Label service account open on the studio's own card (Leo), one test label bought and voided; the carrier choice from `research/2026-12-10-shipping.md` written into the policies page | Leo | `store/README.md` (shipping) |
| Tue 9 Feb | Packing station ready: tags, cards, seals, mailers, the stamp, the pen; one parcel packed as a rehearsal and photographed for the 18 Feb post | Leo | `brands/freeport/spec/packaging.md` |
| Wed 10 Feb | Launch email built in Email Campaigns from `assets/launch-email.html`; test send to the studio address; links checked on a phone | agency drafts, Leo approves | `drop-list.md` |
| Wed 10 Feb | Day-of posts approved: the Cleared carousel (11 Feb) and the three stories of the day; captions read once more for typos | Leo | `marketing/instagram/queue/`, `marketing/instagram/stories.md` |
| Wed 10 Feb, 18:00 | Press release and pitches in Leo's drafts folder, scheduled for 11:05 | agency drafts | `brands/freeport/press/` |

## Drop day

| Time | What | Who |
|---|---|---|
| 09:00 | Check the store is reachable, the certificate is valid, the `/list` page is up, the list count is written on this page | agency |
| 09:30 | Products still hidden; stock numbers match Monday's count; shipping and tax settings unchanged since the test order | agency |
| 10:00 | **Launch email sent** to the list, with the link | Leo presses send |
| 10:05 | Email delivered to the studio inbox; link opens the collection page (still hidden to the public, open to the link) | agency |
| 10:00 to 11:00 | Orders from the list come in; nothing is posted yet; replies to list questions from `brands/freeport/copy/replies.md` | Leo answers, agency drafts |
| 11:00 | **Products flipped to visible** (`/sync-store` push after Leo's yes); the Cleared carousel published; story 1 of 3 posted by hand | Leo |
| 11:05 | Press release and pitches sent from the drafts folder | Leo |
| 11:00 to 13:00 | Watch orders and stock per size; if a size reaches two units the agency says so; if a size sells out the store shows it as such, nothing is posted about it before the 12 Feb thank-you post | agency watches, Leo decides |
| 13:00 | Story 2 of 3; first count written in the table below | Leo posts |
| 15:00 | First packing session: pack in order of receipt; FP-4 filled and stamped per parcel; carrier labels printed; parcels out by the 17:00 pickup or the next morning | Leo |
| 18:00 | Story 3 of 3; second count below | Leo posts |
| 20:00 | Day closes: refunds for any oversold size the same day with the email in `replies.md`; DMs and comments answered or left for the morning; the agency writes the status line | Leo, agency |

## Counts (fill on the day)

| Time | Orders | Units | 001-03 | 001-04 | 001-05 | 001-06 | List size | Notes |
|---|---|---|---|---|---|---|---|---|
| 10:00 | | | | | | | | email sent |
| 11:00 | | | | | | | | shop open |
| 13:00 | | | | | | | | |
| 18:00 | | | | | | | | |
| 20:00 | | | | | | | | |

## If

- **The store falls over at 11:00:** the Cleared post still goes out; the caption gains one line, "The shop is opening slowly. The list has the link." Nothing else is posted until it is up.
- **A size sells out in the first hour:** no post. The 12 Feb thank-you post carries what is left; the 25 Feb post carries the final count.
- **An order is for a sold-out size (oversell):** refund the same day, the "sold out before packing" email from `replies.md`, a note in the counts table.
- **Press replies on the day:** Leo answers from the pitch angle; the agency does not answer press.
- **Someone asks if it is AI:** the answer is on the about page and in `replies.md`; it is said once, plainly, and not argued.
- **The name question:** nothing is said about the trademark search in public. "Freeport is the working name" is not a public line.

## After

- 12 Feb: thank-you post (queued); counts into `results.md`; first status line of the sell-through fortnight.
- 13 to 14 Feb: the Customs Desk weekend, if booked (`run-of-show.md`).
- 25 Feb: last sell-through post with the count; `results.md` filled; three lessons to `goals/decisions.md`.
