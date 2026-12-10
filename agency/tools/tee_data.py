#!/usr/bin/env python3
"""Tee Design Breakdown numbers, recomputed from a CSV in research/data/.

    python3 tools/tee_data.py                          # the latest research/data/tees-*.csv
    python3 tools/tee_data.py research/data/tees-2027-01.csv --diff research/data/tees-2026-12.csv

Prints the twelve measures from research/2026-12-10-tee-data.md as a Markdown
table (and, with --diff, the previous file's column beside it plus the row
changes: added, dropped, repriced). The monthly re-tag routine pastes this into
the dated research file; the tagging itself happens in the dashboard.

Columns used: price_usd, colour_count, garment_cut, placement, sleeve_print,
front_position, print_finish, theme, main_device, messaging, has_quote, and
every field for the motif search. Definitions here are the definitions from
now on; the 10 Dec file was worked by hand and differs on two lines (logo
device: 37.8% by main_device here against 33.3% there; motif hits 6 against 7).
"""
import csv
import glob
import os
import re
import statistics
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DATA = os.path.join(ROOT, "research", "data")
MOTIF_HIT = re.compile(r"stamp|coordinate|map", re.I)
MOTIF_EMPTY = re.compile(r"\bform\b|ticket|receipt|customs|passport", re.I)


def load(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def price(r):
    try:
        return float(r.get("price_usd") or "")
    except ValueError:
        return None


def pct(n, total):
    return f"{100 * n / total:.1f}% ({n})" if total else "n/a"


def median_price(rows):
    ps = [price(r) for r in rows if price(r) is not None]
    return f"${statistics.median(ps):.0f}" if ps else "n/a"


def measures(rows):
    n = len(rows)
    priced = sorted(p for p in (price(r) for r in rows) if p is not None)
    q = statistics.quantiles(priced, n=4) if len(priced) >= 4 else [0, 0, 0]
    one = [r for r in rows if r["colour_count"] == "1 colour"]
    boxy = [r for r in rows if r["garment_cut"] == "Oversized / boxy"]
    one_boxy = [r for r in one if r["garment_cut"] == "Oversized / boxy" and price(r) is not None]  # priced only
    fb = [r for r in rows if r["placement"] == "Front + back"]  # exact; "+ sleeves" counts under sleeves
    front_only = [r for r in rows if r["placement"] in ("Front (back not shown)", "Front only")]
    sleeve = [r for r in rows if r.get("sleeve_print", "None visible") not in ("None visible", "", "None")]
    left = [r for r in rows if r["front_position"].startswith("Left chest")]
    longs = [r for r in rows if r["garment_cut"] == "Long sleeve"]
    puff = [r for r in rows if r["print_finish"] == "Puff / raised"]
    brand_theme = [r for r in rows if r["theme"] == "Brand identity"]
    logo = [r for r in rows if r["main_device"] == "Logo"]
    name_only = [r for r in rows if r["messaging"] == "Brand name only"]
    quotes = [r for r in rows if r["has_quote"] == "Yes"]
    lyric = [r for r in rows if r["messaging"] == "Quote or lyric"]
    text = lambda r: " ".join(r.values())  # noqa: E731  (every tagged field)
    hits = [r for r in rows if MOTIF_HIT.search(text(r))]
    empty = [r for r in rows if MOTIF_EMPTY.search(text(r))]
    at65 = sum(1 for p in priced if p >= 65)
    return [
        ("Price quartiles", f"${q[0]:.0f} / ${q[1]:.0f} / ${q[2]:.0f}, mean ${statistics.mean(priced):.0f}, {at65} at $65 or more ({len(priced)} priced)"),
        ("One-colour prints", pct(len(one), n)),
        ("Oversized / boxy cut", f"{pct(len(boxy), n)}; median {median_price(boxy)}"),
        ("One colour and boxy together (priced)", f"{len(one_boxy)} tees, median {median_price(one_boxy)}"),
        ("Front + back printed", f"{pct(len(fb), n)}; front only or back not shown {pct(len(front_only), n)}"),
        ("Any sleeve print", f"{pct(len(sleeve), n)}; median {median_price(sleeve)}"),
        ("Left-chest front position", f"{pct(len(left), n)}; median {median_price(left)}"),
        ("Long sleeves", pct(len(longs), n)),
        ("Puff / raised print", pct(len(puff), n)),
        ("Brand-identity theme / logo device / name only", f"{100 * len(brand_theme) / n:.1f}% / {100 * len(logo) / n:.1f}% / {100 * len(name_only) / n:.1f}%"),
        ("Quotes present / tagged quote or lyric", f"{pct(len(quotes), n)} / {pct(len(lyric), n)}"),
        ("Stamp, coordinates or map / form, ticket, receipt, customs, passport", f"{len(hits)} / {len(empty)} of {n}"),
    ]


def diff(new, old):
    a = {r["id"]: r for r in old}
    b = {r["id"]: r for r in new}
    added = [k for k in b if k not in a]
    dropped = [k for k in a if k not in b]
    repriced = [(k, a[k]["price_usd"], b[k]["price_usd"]) for k in b if k in a and a[k]["price_usd"] != b[k]["price_usd"]]
    return added, dropped, repriced


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    path = args[0] if args else sorted(glob.glob(os.path.join(DATA, "tees-*.csv")))[-1]
    rows = load(path)
    old = load(sys.argv[sys.argv.index("--diff") + 1]) if "--diff" in sys.argv else None
    now = measures(rows)
    print(f"Source: `{os.path.relpath(path, ROOT)}`, {len(rows)} rows, {len({r['brand'] for r in rows})} brands\n")
    if old:
        prev = dict(measures(old))
        print("| Measure | Previous | This file |\n|---|---|---|")
        for k, v in now:
            print(f"| {k} | {prev.get(k, '')} | {v} |")
        added, dropped, repriced = diff(rows, old)
        print(f"\nRows: {len(added)} added, {len(dropped)} dropped, {len(repriced)} repriced.")
        for k, o, n in repriced[:20]:
            print(f"- {k}: ${o} to ${n}")
    else:
        print("| Measure | Value |\n|---|---|")
        for k, v in now:
            print(f"| {k} | {v} |")


if __name__ == "__main__":
    main()
