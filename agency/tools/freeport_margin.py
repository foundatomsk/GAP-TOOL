#!/usr/bin/env python3
"""Margin per piece for Drop 001 once the quotes are in. Costs are arguments, never guessed
(the figures in the examples below are made up to show the shape; nothing has been quoted).

    python3 tools/freeport_margin.py 001-03=14.80 001-04=17.20 001-05=19.50 001-06=34.00
    python3 tools/freeport_margin.py 001-03=14.80 --label 1.10 --pack 1.60 --ship 6.50 --wholesale 0.5 --run 120 --setup 480

Retail prices come from store/catalog.yaml (the source of truth); each piece's cost is "blank + print"
per unit as quoted. --label, --pack (tag, card, seal, glassine, mailer share) and --ship (outbound label
on a direct order) are per-unit adds; --setup is the one-off screens and set-up spread over --run units
per piece. Prints, per piece: landed cost, margin on a direct sale (before tax, after shipping if given),
margin on a wholesale sale at the --wholesale share, and the break-even units at retail. Writes nothing;
copy the rows into quotes/comparison.md when a quote is chosen.
"""
import os
import sys

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CATALOG = os.path.join(ROOT, "store", "catalog.yaml")


def retail_prices():
    with open(CATALOG, encoding="utf-8") as fh:
        cat = yaml.safe_load(fh)
    out = {}
    for p in cat.get("products", []):
        sku = str(p.get("sku", ""))
        if sku.startswith("FP-"):
            out[sku[3:]] = float(p.get("price", 0)), p.get("name", "")
    return out


def flag(name, default):
    if name in sys.argv:
        return float(sys.argv[sys.argv.index(name) + 1])
    return default


def main():
    costs = {}
    for a in sys.argv[1:]:
        if "=" in a and not a.startswith("--"):
            k, v = a.split("=", 1)
            costs[k] = float(v)
    if not costs:
        sys.exit(__doc__)
    label, pack, ship = flag("--label", 0.0), flag("--pack", 0.0), flag("--ship", 0.0)
    share, run, setup = flag("--wholesale", 0.5), flag("--run", 0.0), flag("--setup", 0.0)
    prices = retail_prices()
    setup_per = setup / run if run and setup else 0.0
    print(f"{'piece':8} {'retail':>7} {'landed':>7} {'direct':>14} {'wholesale':>16} {'break-even':>10}")
    print(f"{'':8} {'':>7} {'':>7} {'margin  (%)':>14} {'price margin (%)':>16} {'units':>10}")
    for no, cost in sorted(costs.items()):
        if no not in prices:
            print(f"{no:8} not in store/catalog.yaml")
            continue
        retail, _name = prices[no]
        landed = cost + label + pack + setup_per
        direct = retail - landed - ship
        wprice = retail * share
        wmargin = wprice - landed
        be = (setup / (retail - cost - label - pack)) if setup and (retail - cost - label - pack) > 0 else 0
        print(f"{no:8} {retail:7.2f} {landed:7.2f} {direct:7.2f} ({direct / retail * 100:4.0f}%) "
              f"{wprice:7.2f} {wmargin:6.2f} ({(wmargin / wprice * 100) if wprice else 0:4.0f}%) {be:10.1f}")
    adds = []
    if label:
        adds.append(f"label {label:.2f}")
    if pack:
        adds.append(f"packaging {pack:.2f}")
    if setup_per:
        adds.append(f"set-up {setup:.0f} over {run:.0f} units = {setup_per:.2f}")
    if ship:
        adds.append(f"outbound shipping {ship:.2f} on direct sales only")
    print("per unit adds: " + ("; ".join(adds) if adds else "none") + f"; wholesale share {share:.0%}")
    print("Retail from store/catalog.yaml; sales tax excluded; nothing here is a quote.")


if __name__ == "__main__":
    main()
