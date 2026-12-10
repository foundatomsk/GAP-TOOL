# Freeport decks and sheets

| File | What | Regenerate |
|---|---|---|
| `drop-001-line-sheet.html` / `.pdf` | line sheet for printers and stockists: cover, one page per piece, order summary, labels. Landscape letter, 7 pages. | `node tools/render_pdf.js brands/freeport/decks/drop-001-line-sheet.html brands/freeport/decks/drop-001-line-sheet.pdf 11in 8.5in` |

| `drop-001-stockist/deck.html` / `.pdf` | stockist and press preview deck: working-name note, house codes, the four cleared pieces, the line, market position, calendar, draft terms. 16:9, 13 slides, freeport theme. | `python3 tools/freeport_deck.py --pdf` (edit the script; `deck.yaml` is generated) |

| `wholesale-order-form.html` / `.pdf` | One-page wholesale order form beside the line sheet: stockist details, resale-certificate line, ship window and cancel date, a size grid per piece and colourway, terms (blank for Leo), two signatures. Same builder. | `python3 tools/freeport_linesheet.py` |
| `wholesale-line-sheet.html` / `.pdf` | One-page wholesale line sheet for stockists (the seven-page one above is the production sheet for printers) from the catalog: piece, blank, colourways, sizes, retail; wholesale and minimums blank for Leo; terms. DRAFT until the name clears. | `python3 tools/freeport_linesheet.py` |
| `drop-001-popup/deck.html` / `.pdf` | Customs Desk: a one-table pop-up concept for launch day in the studio's pop-up format (why, idea, space, visit, the thing to do, what they leave with, formats, next). 10 slides. | `python3 tools/deck_build.py brands/freeport/decks/drop-001-popup/deck.yaml --pdf` |
| `production-calendar.html` / `.pdf` | The production plan as a dated one-page ledger to pin up (form FP-5), from `tools/freeport_calendar.py`; the Markdown plan is the source |

Wholesale prices and minimums in the sheet and the deck are placeholders (50% of retail, 12 units) until Leo sets them.
Nothing is sent to a stockist or printer without Leo's approval.
