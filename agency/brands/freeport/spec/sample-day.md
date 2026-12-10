# Sample day · Friday 22 January 2027

*10 December 2026. One sheet for the day the size-M samples of 001-03 to 001-06 are reviewed and photographed
(`../production.md`). Two jobs, in this order: review first, then photograph, so a sample that fails is
not shot. Fit notes go back to the printer the same day. Nothing here is started before the yes per piece.*

## Review, per piece (fill one block each)

| Check | Target | Measured / seen | Pass |
|---|---|---|---|
| Chest, flat, 1 in below armhole | per `size-grade.md` (M: tee 23 in, hoodie 24 in) | | |
| Body length, HPS to hem | per `size-grade.md` (M: 27.5 in) | | |
| Sleeve, shoulder seam to cuff | per `size-grade.md` (tee 8.5 in; long sleeve, hoodie 24 in) | | |
| Blank weight and hand | 7.5 oz tee / long sleeve, 14 oz fleece | | |
| Print placement | the spec sheet's measurement from collar or seam, ± 1/4 in | | |
| Print size | the file's width, ± 1/8 in | | |
| Ink | one red, matches the strike-off in daylight | | |
| Puff (001-04 only) | raised, even, no cracking at the edge | | |
| Sleeve print (001-05 only) | reads shoulder to cuff, no break at the seam | | |
| Woven label | left hem, loop fold, text reads from the outside, 4.5 to 5 pt weave clean | | |
| Inside neck | per spec; no size on the label, so the size sticker on the swing tag | | |
| Wash test | one tee washed cold, hung, checked next morning: print, shrink (record the three measurements again) | | |

Decision per piece: **approve / approve with notes / re-sample**. Notes go in the piece's spec sheet under a dated
line and to the printer the same day.

## Photographs, in one session

Background: the label's paper (`#F2F1EC`, a roll or a sheet), daylight from one side, no mixed light. Camera or a phone
on a stand; shoot RAW or the largest JPEG; square crop in mind for the store. File names:
`001-0N-<view>-<nn>.jpg` into `assets/photos/raw/`, selects into `assets/photos/`, named as the lookbook reads them (`assets/photos/README.md`); then `python3 tools/freeport_lookbook.py` fills the slots.

| Shot | Per piece | Use | Size delivered |
|---|---|---|---|
| Flat, front, folded print-out, on paper | 1 | store image, replaces `assets/products/001-0N-front.png` | 2000 x 2000 |
| Flat, back (001-03, 001-04) | 1 | store image two | 2000 x 2000 |
| Print detail, straight on, filling the frame | 1 | Cleared carousel, press | 1080 x 1350 and 3000 px long edge |
| Label at the hem, macro, readable | 1 | the label-read post (18 Feb), press | 1080 x 1350 |
| On body, front, plain background, no face needed | 1 | Cleared carousel, sell-through posts | 1080 x 1350 |
| On body, the piece's own detail (sleeve, puff, back) | 1 | reel frames | 1080 x 1920 |
| All four pieces together, flat, in a row | 1 total | press lead image, launch email | 3000 px long edge |
| The swing tag and packing card with a piece, as packed | 1 total | the 18 Feb post, press | 1080 x 1350 |

Twenty-six frames. The agency crops, names and places them (`store/catalog.yaml`, `press/images.md`,
the queue files that carry a `photo` placeholder) and marks `ai_generated: false` on posts that use them.
No logo of another company in any frame; the model wears plain black or the piece alone.

## Needed on the day

Samples (four, size M), the four spec sheets printed, a tape measure, the strike-offs, a sheet of the paper
colour, the swing tags and a packing card if printed by then (else the renders on a phone), a plain black tee and
trousers for the on-body shots, the size-grade sheet.

## After

- Fit notes to the printer: one email, one line per piece, the measured table attached.
- `status.md` line with the decision per piece.
- The approved photos into the store on 8 February with the stock count (`../production.md`).
