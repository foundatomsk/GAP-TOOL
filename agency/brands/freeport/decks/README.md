# Freeport decks and sheets

| File | What | Regenerate |
|---|---|---|
| `drop-001-line-sheet.html` / `.pdf` | line sheet for printers and stockists: cover, one page per piece, order summary, labels. Landscape letter, 7 pages. | `node tools/render_pdf.js brands/freeport/decks/drop-001-line-sheet.html brands/freeport/decks/drop-001-line-sheet.pdf 11in 8.5in` |

| `drop-001-stockist/deck.html` / `.pdf` | stockist and press preview deck: working-name note, house codes, the four cleared pieces, the line, market position, calendar, draft terms. 16:9, 13 slides, freeport theme. | `python3 tools/freeport_deck.py --pdf` (edit the script; `deck.yaml` is generated) |

Wholesale prices and minimums in the sheet and the deck are placeholders (50% of retail, 12 units) until Leo sets them.
Nothing is sent to a stockist or printer without Leo's approval.
