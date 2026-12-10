#!/usr/bin/env python3
"""Freeport Drop 001 stockist and press deck, built with tools/deck_build.py in the freeport theme.

    python3 tools/freeport_deck.py            # writes brands/freeport/decks/drop-001-stockist/deck.{yaml,html}
    python3 tools/freeport_deck.py --pdf      # and deck.pdf

The label name comes from freeport_artwork.NAME / Name, so a rename is one edit there.
Facts come from brands/freeport/spec/, drop-001.md and research/2026-12-10-tee-data.md.
Wholesale and minimums are placeholders until Leo sets them. Internal draft: nothing is
sent to a stockist or journalist without Leo's approval.
"""
import os
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import freeport_artwork as fa  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.path.join(ROOT, "brands", "freeport", "decks", "drop-001-stockist")
N, Nm = fa.NAME, fa.Name

# piece no, name, retail, blank, colourways, print, mockup file
PIECES = [
    ("001-03", "Declaration tee", 62, "7.5 oz boxy tee", "White, Black",
     "3 in stamp left chest; 12 in declaration form on the back", "001-03-front.png"),
    ("001-04", "Stud tee", 64, "7.5 oz boxy tee", "Off-white, Olive",
     "stud-grid house mark, puff, left chest and back", "001-04-front.png"),
    ("001-05", "Manifest long sleeve", 85, "7.5 oz boxy long sleeve", "Heather grey, Black",
     "cargo manifest down the left sleeve; small chest hit", "001-05-front.png"),
    ("001-06", "Bonded hoodie", 150, "14 oz brushed fleece", "Black, Sand",
     "one BONDED stamp on the chest; declaration label at the hem", "001-06-front.png"),
]
HELD = [
    ("001-01", "Stack hit tee", 58, "7.5 oz boxy tee", "Off-white, Black", "on legal hold; house-mark variant drawn"),
    ("001-02", "Rich in Soul tee", 68, "7.5 oz boxy tee", "Olive, Sand", "on legal hold"),
]
M = "../../assets/products/"

spec = {
    "title": f"{Nm} · Drop 001 · Port of Entry",
    "theme": "freeport",
    "label": f"{N} · Drop 001 · Port of Entry · Stockists and press · Draft",
    "footer": N,
    "footer_right": "Declared in New York",
    "slides": [
        {"type": "cover", "title": f"{N}",
         "subtitle": "Drop 001 · Port of Entry · Thursday 11 February 2027 · Preview for stockists and press (draft, not for circulation)"},
        {"type": "note", "headline": "Read this first", "stamp": "Working name",
         "body": f"{Nm} is a working name under trademark search. Nothing in this deck is printed, listed or "
                 "announced until the name clears or changes. Prices, wholesale and minimums are drafts."},
        {"type": "statement", "headline": "Goods from everywhere, declared in New York.",
         "body": f"{Nm} is a New York streetwear label that prints paperwork. Every reference on a garment is "
                 "declared on its label: what it is, where it came from, its coordinates. Objects, never emblems. "
                 "One ink per drop."},
        {"type": "three", "headline": "House codes",
         "cols": [
             {"label": "Declare everything", "text": "Each piece carries a customs declaration naming every borrowed form and the port it came through."},
             {"label": "Objects, never emblems", "text": "A stud grid, a thank-you bag, a danfo stripe. No flags, no scripts, no skylines, no national colours."},
             {"label": "One ink", "text": "Drop 001 is a single red (stamp red) on paper-coloured and dark blanks. The type is the customs office: caps for anything official, a monospaced ledger for numbers."},
         ]},
        {"type": "grid", "headline": "Drop 001 · four pieces cleared to show",
         "images": [{"src": M + p[6], "caption": f"{p[0]} {p[1]}"} for p in PIECES], "fit": "contain",
         "body": "Flat mockups from the print files. Samples follow once the name clears."},
        {"type": "image", "headline": "001-03 · Declaration tee", "src": M + "001-03-back.png", "fit": "contain",
         "body": "The back carries the drop's full customs declaration, 12 inches tall: every borrowed form, "
                 "its port and its coordinates, in form type. The front is a 3-inch stamp, tilted four degrees.",
         "caption": "7.5 oz boxy tee · white or black · one red ink · retail $62"},
        {"type": "image", "headline": "001-05 · Manifest long sleeve", "src": M + "001-05-front.png", "fit": "contain",
         "body": "A cargo manifest runs down the left sleeve, line by line: the six pieces of the drop, their weights "
                 "and their ports. A small chest hit on the right.",
         "caption": "7.5 oz boxy long sleeve · heather grey or black · one red ink · retail $85"},
        {"type": "image", "headline": "001-06 · Bonded hoodie", "src": M + "001-06-front.png", "fit": "contain",
         "body": "The quiet piece. One BONDED stamp on the chest of a 14 oz fleece hoodie; the declaration sits on "
                 "a woven label at the hem.",
         "caption": "14 oz brushed fleece · black or sand · one red ink · retail $150"},
        {"type": "table", "headline": "The line",
         "head": ["No.", "Piece", "Blank", "Colourways", "Print", "Retail"],
         "rows": [[p[0], p[1], p[3], p[4], p[5], f"${p[2]}"] for p in PIECES]
                 + [[h[0], h[1], h[3], h[4], h[5], f"${h[2]}"] for h in HELD],
         "body": "001-01 and 001-02 do not ship until a legal path is chosen."},
        {"type": "three", "headline": "Where it sits",
         "cols": [
             {"label": "Price", "text": "Tees from $62 to $85, hoodie $150. The market's upper quartile is $65 (712 tees, 247 brands, tagged December 2026)."},
             {"label": "The empty cell", "text": "0 of 712 tees use forms, stamps or declarations. Nobody is printing paperwork."},
             {"label": "The cut and the ink", "text": "38% of the market prints one colour and 35% cuts boxy; the two together price at a $58 median. We do both, by rule."},
         ]},
        {"type": "bullets", "headline": "Calendar",
         "items": [
             "13 January: run-up begins on Instagram, three posts a week",
             "By 1 February: samples approved, strike-offs signed",
             "Thursday 11 February, 11:00: Drop 001 live, day two of New York Fashion Week (10 to 16 February)",
             "Stockist allocation ships the week of 15 February",
         ]},
        {"type": "table", "headline": "Terms (draft)",
         "head": ["Item", "Draft"],
         "rows": [
             ["Wholesale", "To be set by Leo (placeholder: 50% of retail; norms in research/2026-12-10-wholesale-terms.md)"],
             ["Minimum", "To be set by Leo (placeholder: 12 units per style, two sizes)"],
             ["Sizes", "S to XL"],
             ["Run", "100 to 150 units per piece, one print run"],
             ["Delivery", "Week of 15 February 2027, New York"],
         ],
         "body": "Orders are confirmed by a person at the studio. Nothing in this deck is a contract."},
        {"type": "next", "headline": "Next",
         "action": "Tell us which pieces and sizes you want to see when samples land.",
         "date": "Reply by 20 January 2027"},
    ],
}


def main():
    os.makedirs(OUT, exist_ok=True)
    spec_path = os.path.join(OUT, "deck.yaml")
    with open(spec_path, "w", encoding="utf-8") as f:
        f.write("# Generated by tools/freeport_deck.py. Edit the script, not this file.\n")
        yaml.safe_dump(spec, f, sort_keys=False, allow_unicode=True, width=120)
    cmd = [sys.executable, os.path.join(HERE, "deck_build.py"), spec_path] + [a for a in sys.argv[1:] if a == "--pdf"]
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
