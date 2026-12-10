# Request for quotes: woven labels, Drop 001

*Draft, 10 December 2026. Three label quotes by 8 January (`../production.md`). Candidates from
`research/2026-12-10-printers.md`: Cruz Label (500 standard, smaller as special order), Super Label Store (from 5),
New York Custom Labels (printed from 5; ask about woven). The label artwork carries the name; nothing is sent until
it clears, or the proof is placed with a placeholder and said so.*

## The label

| | |
|---|---|
| Type | woven, damask (high definition), loop label folded at the top |
| Size | 2 x 2.75 in face, as the artwork; loop label with the fold allowance at the top added by the maker (ask what they add) |
| Threads | black on natural; two colours only |
| Artwork | `print/label-declaration-001-03.svg` to `-06.svg`, one design per piece, four designs |
| Quantity | 150 per design, 600 in total, plus 20 samples per design before the run |
| Finish | heat-cut edges, no stiffener; soft enough for a hem |
| Smallest text | about 4.5 to 5 pt Plex Mono (the care lines and the coordinates); ask whether it weaves clean at this size or needs 6 pt |

## The email (under 150 words)

Subject: Woven label quote · four designs · 150 each

Hi,

We need four woven damask labels, black on natural, a 2 x 2.75 in face as a loop label folded at the top, 150 of
each, for a February run. Artwork attached as SVG, one file per design. The smallest text is about 5 pt monospaced
(coordinates and care lines); please say whether it holds at that size or what your minimum is.

Could you quote the four designs at 150 each and at 250 each, with set-up listed separately, samples before
production, and lead time from approved sample? We would need delivery in New York by 1 February.

[Leo]
[label name, New York]

## Questions a quote must answer

0. The fold allowance they add for a loop label, so the hem sewing line is known.
1. Price per label at 150 and at 250 per design; set-up per design.
2. Whether four designs count as one set-up or four.
3. Minimum text size they weave clean; whether the coordinates line needs resetting.
4. Sample turnaround and cost; production lead time from approval; shipping to New York.
5. Re-digitising cost if the name changes after the sample (Cruz Label lists $100).
6. Thread colour match: natural ground (not white), black thread; a swatch or photo of their natural.

## After the quotes

Fill the label block in `comparison.md`. If the small lines do not weave, the sizes move up in
`tools/freeport_artwork.py` (the `label()` function; 300 units per inch, so 6 pt is 25 units) and the labels are
regenerated; the coordinates stay.
