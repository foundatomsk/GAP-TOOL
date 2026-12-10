# Size grade, Drop 001 (proposed; the blank's measurements replace these)

*10 December 2026. The boilerplate and the product pages state size M only (chest 23 in flat, body 27.5 in, sleeve
8.5 in on the tee and 24 in on the long sleeve and hoodie). This is a standard boxy grade around those anchors so the
size chart in `store/policies.md` and the product pages can be filled the day the blanks are chosen. It is a
proposal, not a measurement: the chosen blank's spec sheet is the source of truth, and the printer confirms it on
the size-M sample (step 7 in `../production.md`). Half-inch tolerance on the body, quarter-inch on the sleeve,
as the spec README says.*

## Tees (001-03, 001-04) and the long sleeve (001-05)

| Size | Chest, flat (in) | Body length, HPS to hem (in) | Tee sleeve (in) | Long sleeve (in) |
|---|---|---|---|---|
| S | 21 | 26.5 | 8 | 23.25 |
| M | **23** | **27.5** | **8.5** | **24** |
| L | 25 | 28.5 | 9 | 24.75 |
| XL | 27 | 29.5 | 9.5 | 25.5 |

Grade: chest +2 in a size (flat), body +1 in, tee sleeve +0.5 in, long sleeve +0.75 in. The boxy cut keeps the
body short on purpose (brief, fit block); do not let the grade lengthen the body faster than one inch a size.

## Hoodie (001-06)

| Size | Chest, flat (in) | Body length (in) | Sleeve (in) |
|---|---|---|---|
| S | 22 | 26.5 | 23.25 |
| M | **24** | **27.5** | **24** |
| L | 26 | 28.5 | 24.75 |
| XL | 28 | 29.5 | 25.5 |

The hoodie's chest sits one inch wider than the tee at every size for the fleece; the brief's M measurements are the
tee's, so the hoodie M is proposed here, not stated anywhere yet. Confirm on the sample.

## What moves with the grade

- The 001-05 sleeve print (16 x 3 in) needs 20 in shoulder seam to cuff; on this grade S has 23.25 in, so it clears
  at every size. If the chosen blank's S sleeve is under 20 in, scale the file per the spec sheet.
- The 001-06 chest stamp must clear the pocket by 2 in on S (spec sheet, check 3); a 26.5 in S body with the stamp
  centre 7 in below the collar leaves room on a standard kangaroo pocket, to be measured on the blank.
- The 001-03 back form (10 x 12 in) on an S body of 26.5 in: top edge 3 in below the collar leaves 11.5 in below
  the form. Fine.

## To do when the blanks are chosen
1. Replace every number above with the blank's spec sheet; keep the M anchors if the blank matches, else update
   `copy/boilerplate.md` (fit block) and `copy/product-pages.md` to the blank's M.
2. Fill the size chart in `store/policies.md` and the per-product measurements in `store/catalog.yaml`.
3. Note the blank's style number in each spec sheet's Blank row.
