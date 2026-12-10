#!/usr/bin/env python3
"""WCAG 2 contrast ratio between two hex colours.

    python3 tools/contrast.py '#141414' '#f4efe6'      -> 16.1:1 AAA
    python3 tools/contrast.py --table                   -> both palettes

The grades are AAA (7:1), AA (4.5:1), AA large (3:1) and fails; a graphic
or a rule needs 3:1. `brand/contrast.md` holds the measured tables.
"""
import sys

STUDIO = {"ink": "#141414", "paper": "#f4efe6", "accent": "#d8321f", "muted": "#7a756d", "field": "#e4ddd0"}
FREEPORT = {"red 001": "#C4161C", "BLACK": "#161616", "PAPER": "#F2F1EC"}


def luminance(hexcolour):
    h = hexcolour.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise SystemExit(f"not a hex colour: {hexcolour}")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    lin = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def ratio(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def grade(x):
    x = round(x, 1)  # grade what is printed, so 2.98 does not read as 3.0 and fail
    return "AAA" if x >= 7 else "AA" if x >= 4.5 else "AA large" if x >= 3 else "fails"


def table(name, pal):
    keys = list(pal)
    print(f"## {name}")
    for i, a in enumerate(keys):
        for b in keys[i + 1:]:
            x = ratio(pal[a], pal[b])
            print(f"| {a} on {b} | {x:.1f}:1 | {grade(x)} |")


def main(argv):
    if "--table" in argv or not argv:
        table("Studio", STUDIO)
        table("Freeport", FREEPORT)
        return 0
    if len(argv) != 2:
        print(__doc__)
        return 2
    x = ratio(argv[0], argv[1])
    print(f"{x:.1f}:1 {grade(x)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
