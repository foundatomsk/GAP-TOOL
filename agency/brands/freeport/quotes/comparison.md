# Quote comparison, Drop 001

*Blank until the quotes arrive (8 January 2027 target). One column per quote; numbers as quoted, in USD, nothing
estimated. The recommendation at the foot is three lines. Leo picks and pays.*

## Printers

| | Quote A | Quote B | Quote C |
|---|---|---|---|
| Printer | | | |
| Date received | | | |
| 001-03 tee, per piece at 100 / 150 (blank incl.) | | | |
| 001-04 stud tee with puff, at 100 / 150 | | | |
| 001-05 long sleeve with sleeve print, at 100 / 150 | | | |
| 001-06 hoodie, at 100 / 150 | | | |
| Screens and set-up, total | | | |
| Second colourway set-up | | | |
| Puff plastisol | yes / no | | |
| Sleeve print, max length | | | |
| Inside-neck print, per piece | | | |
| Blanks: sourced by them / by us; style numbers proposed | | | |
| 14 oz hoodie blank lead time | | | |
| Label sewing at hem, per piece | | | |
| Strike-off on actual blank | charged / free | | |
| Lead time from signed strike-off (working days) | | | |
| Payment terms | | | |
| Water-based option, difference | | | |
| Reference checked | | | |
| **Run total at 100 each (four pieces, two colourways)** | | | |
| **Run total at 150 each** | | | |

## Labels

| | Quote A | Quote B | Quote C |
|---|---|---|---|
| Maker | | | |
| Per label at 150 / 250 per design | | | |
| Set-up (one or four) | | | |
| 5 pt line weaves clean | yes / no / 6 pt | | |
| Sample cost and turnaround | | | |
| Production lead time | | | |
| Re-digitising if the name changes | | | |
| Natural ground confirmed | | | |
| **Total for 600 labels + samples** | | | |

## Packaging (second lot; spec and quantities in `../spec/packaging.md`)

| | Quote A | Quote B | Quote C |
|---|---|---|---|
| House (printer or sticker house) | | | |
| Swing tags, 5 artworks, 160 each, drilled | | | |
| Packing cards, 500 | | | |
| Seal stickers, 500, paper (tears, not peels) | yes / no | | |
| Size stickers, 4 artworks, 200 each | | | |
| Set-up per artwork | | | |
| Stock confirmed: 300 gsm uncoated natural white; matte paper sticker | | | |
| Lead time (working days) | | | |
| **Total, packaging lot** | | | |

Glassine bags, mailers and string are supplier catalogue prices, not quotes: write the line and the date beside it here.

## Recommendation (three lines, when filled)

- Cheapest:
- Best fit:
- We would choose:

## Cost per piece, landed (filled from the chosen quotes)

Run `python3 tools/freeport_margin.py 001-03=<blank+print> ... --label <per label> --pack <per unit> --setup <total> --run <units>`
with the chosen quote's numbers; copy its rows here. Wholesale margin at the share Leo sets (`--wholesale`).

| Piece | Blank + print | Label | Neck | Sewing | Landed | Retail | Margin |
|---|---|---|---|---|---|---|---|
| 001-03 | | | | | | $62 | |
| 001-04 | | | | | | $64 | |
| 001-05 | | | | | | $85 | |
| 001-06 | | | | | | $150 | |
