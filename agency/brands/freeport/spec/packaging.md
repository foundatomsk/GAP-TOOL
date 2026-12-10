# Packaging · Drop 001

*10 December 2026. Draft, not cleared. The artwork is drawn by `tools/freeport_packaging.py` into
`print/packaging/` (previews in `assets/packaging/`); edit the script, not the SVGs. Nothing here is
a cost estimate: packaging rows are blank in `quotes/comparison.md` until quotes land. The name must
clear before any of it is printed.*

![the kit](../assets/packaging/contact-sheet.png)

## The rule

A Freeport order arrives the way goods arrive at a port: declared, sealed, stamped, and in plain
containers. The container is never printed. One ink, on paper, does the branding: a seal sticker, a
swing tag, a packing form. Nothing in the parcel carries another company's mark, and nothing that
goes in the bin is printed in colour.

## What an online order contains

| Step | Piece | File | Who |
|---|---|---|---|
| 1 | The garment, folded print-out, in a glassine bag, 4.5 x 6.5 in for tees and long sleeves, 8 x 10 in for the hoodie | | packer |
| 2 | Swing tag (FORM FP-3, 2 x 3.5 in, 300 gsm uncoated, one ink) looped through the hem-label stitch with natural cotton string; the piece's own tag, size sticker on its back | `print/packaging/hangtag-001-0N.svg`, `sticker-size-X.svg` | packer |
| 3 | Packing declaration (FORM FP-4, 4 x 6 in, 300 gsm uncoated, one ink): order number, contents, sizes, packer's initials and date in pen; then the DECLARED stamp from the pop-up kit, by hand | `print/packaging/card-packing.svg`, `print/popup/stamp-declared.svg` | packer |
| 4 | Both into an unprinted kraft paper mailer (padded for the hoodie); the seal sticker (4 x 3 in, white matte paper, permanent adhesive) folded over the flap so it tears when opened | `print/packaging/sticker-seal.svg` | packer |
| 5 | Carrier label on the back, never over the seal | Squarespace / carrier | packer |

Nothing else: no tissue, no thank-you card, no discount slip, no second sticker. The card is the
thank-you; the seal is the receipt.

## At the Customs Desk

The run-of-show already lists glassine bags and kraft paper bags stamped BONDED by hand. The same
seal sticker closes the kraft bag; the visitor keeps their FP-2 card, the buyer also gets the swing
tag on the piece. No FP-4: the ledger is the record at the desk.

## Wholesale

Pieces ship to a stockist flat-packed in glassine with the swing tag on, twelve to a carton, the
packing declaration on top of the stack with the order form number in the ORDER NO row. No seal
stickers on cartons; a stockist opens with a knife.

## Quantities for a run of 100 to 150 per piece (four pieces)

| Item | Quantity | Why |
|---|---|---|
| Swing tags, per piece | 160 each, four kinds | one per garment plus spares for returns re-tagged |
| Size stickers | 200 each of S M L XL | one per tag, the rest for the pop-up's glassine bags |
| Packing cards | 500 | one per order, cheap in bulk, same card for Drop 002 if the form number stays |
| Seal stickers | 500 | one per parcel and per pop-up bag |
| Glassine bags | 600 small, 150 large | one per piece, both channels |
| Kraft mailers | per the stock plan | unprinted; padded for hoodies |
| Cotton string, 300 mm cut | 700 | swing tags |

Quantities are the brief for the quote, not an order. Leo approves the count with the printer quote.

## What the printer needs

- Swing tag: 2 x 3.5 in, 3/16 in drilled hole at top centre (the dashed circle is the mark, not a print), 300 gsm uncoated
  natural white, one PMS 186 C, single side. Five artworks (four pieces and a blank).
- Packing card: 4 x 6 in, 300 gsm uncoated, one PMS 186 C, single side.
- Seal sticker: 4 x 3 in, rounded corners 1/8 in, matte white paper stock, permanent adhesive, kiss cut on rolls or sheets,
  one PMS 186 C. It must tear, not peel: paper, not vinyl.
- Size sticker: 1.25 x 1.25 in, same stock, four artworks.
- Fonts outlined before sending (Archivo, IBM Plex Mono); the SVGs carry live text.

Add these to the printer RFQ (`quotes/rfq-printers.md`) as a second lot, or send to a label and sticker
house; the comparison table takes either.

## Open for Leo

- Kraft or white mailers (the seal reads on both; kraft is the port, white is the gallery).
- Whether the hoodie gets a box instead of a padded mailer at its price.
- Whether a parcel opened at the studio (a return that goes back out, a re-pack after inspection) gets the second seal, RE-ENTERED (`print/packaging/sticker-seal-reentered.svg`, drawn; 100 would last the year).
