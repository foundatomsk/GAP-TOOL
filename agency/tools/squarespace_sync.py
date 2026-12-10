#!/usr/bin/env python3
"""Keep Squarespace in step with store/catalog.yaml.

    python3 tools/squarespace_sync.py diff     # what would change (never writes)
    python3 tools/squarespace_sync.py push     # apply the diff (after approval)
    python3 tools/squarespace_sync.py audit    # stock, stale listings, missing content (live store)
    python3 tools/squarespace_sync.py lint     # the catalog file alone, no API: fields, images, holds

Needs SQUARESPACE_API_KEY. Uses the Commerce API (products, inventory, orders).
Site pages and the blog have no API and are out of scope.

This is a working skeleton: diff and audit are implemented; push creates and
updates products (name, description, visibility, tags, price; the store page
from SQUARESPACE_STORE_PAGE_ID or the first enabled store page). Left for the
first real run, per research/2026-12-10-squarespace-api.md: stock after create
goes through the Inventory API (setFiniteOperations with an Idempotency-Key),
images are a multipart upload per product, and the product tax code (Clothing &
Footwear, needed for the New York exemption) has no API field: Leo sets it in
the browser on every new product after a push.
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timedelta

API = "https://api.squarespace.com/1.0/commerce"
CATALOG = os.path.join(os.path.dirname(__file__), "..", "store", "catalog.yaml")


def load_catalog():
    try:
        import yaml  # PyYAML
    except ImportError:
        sys.exit("pip install pyyaml")
    with open(CATALOG, encoding="utf-8") as f:
        return yaml.safe_load(f).get("products", [])


def api(method, path, body=None):
    key = os.environ.get("SQUARESPACE_API_KEY")
    if not key:
        sys.exit("SQUARESPACE_API_KEY must be set")
    req = urllib.request.Request(f"{API}/{path}", method=method,
                                 data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json",
                                          "User-Agent": "studio-hq-sync/1.0"})
    with urllib.request.urlopen(req) as r:
        return json.load(r) if r.length != 0 else {}


def live_products():
    out, cursor = [], None
    while True:
        page = api("GET", "products" + (f"?cursor={cursor}" if cursor else ""))
        out += page.get("products", [])
        cursor = page.get("pagination", {}).get("nextPageCursor")
        if not cursor:
            break
    return out


def by_sku(products):
    m = {}
    for p in products:
        for v in (p.get("variants") or []):
            m[v.get("sku")] = (p, v)
    return m


def diff():
    want = load_catalog()
    live = by_sku(live_products())
    create, update, retire = [], [], []
    seen = set()
    for p in want:
        for v in (p.get("variants") or [{"sku": p["sku"], "stock": None}]):
            seen.add(v["sku"])
            if v["sku"] not in live:
                if p.get("status") != "retired":
                    create.append(v["sku"])
                continue
            lp, lv = live[v["sku"]]
            changes = {}
            if lp.get("name") != p["name"]:
                changes["name"] = (lp.get("name"), p["name"])
            live_price = float(lv.get("pricing", {}).get("basePrice", {}).get("value", 0))
            if abs(live_price - float(p["price"])) > 0.001:
                changes["price"] = (live_price, p["price"])
            want_visible = p.get("status") == "live"
            if bool(lp.get("isVisible", False)) != want_visible:
                changes["visible"] = (lp.get("isVisible"), want_visible)
            if changes:
                update.append((v["sku"], changes))
    for sku in live:
        if sku not in seen:
            retire.append(sku)
    return create, update, retire


def cmd_diff():
    create, update, retire = diff()
    print("CREATE:", create or "none")
    print("UPDATE:")
    for sku, ch in update or []:
        print(" ", sku, ch)
    if not update:
        print("  none")
    print("RETIRE (live but not in catalog):", retire or "none")


def store_page_id():
    """The store page new products land on: SQUARESPACE_STORE_PAGE_ID, else the first enabled store page."""
    forced = os.environ.get("SQUARESPACE_STORE_PAGE_ID")
    if forced:
        return forced
    pages = api("GET", "store_pages").get("storePages", [])
    enabled = [pg for pg in pages if pg.get("isEnabled", True)]
    if not enabled:
        sys.exit("no enabled store page on the site; create one in Squarespace first")
    return enabled[0]["id"]


def cmd_push():
    create, update, retire = diff()
    want = {p["sku"]: p for p in load_catalog()}
    live = by_sku(live_products())
    page_id = store_page_id() if create else None
    for sku in create:
        p = want.get(sku) or next(q for q in want.values() if any(v["sku"] == sku for v in q.get("variants", [])))
        body = {"type": "PHYSICAL", "name": p["name"], "description": p.get("description", ""),
                "isVisible": p.get("status") == "live", "storePageId": page_id,
                "tags": list(p.get("tags") or []),
                "variants": [{"sku": v["sku"], "pricing": {"basePrice": {"currency": "USD", "value": f"{float(p['price']):.2f}"}},
                              "stock": {"quantity": v.get("stock", 0), "unlimited": False},
                              "attributes": {v.get("option", "Default"): v.get("value", "Default")}}
                             for v in (p.get("variants") or [{"sku": p["sku"], "stock": 0}])]}
        print("create", sku, api("POST", "products", body).get("id"), "(set the Clothing & Footwear tax code in the browser)")
    for sku, ch in update:
        lp, lv = live[sku]
        body = {}
        if "name" in ch:
            body["name"] = ch["name"][1]
        if "visible" in ch:
            body["isVisible"] = ch["visible"][1]
        if body:
            api("POST", f"products/{lp['id']}", body)
        if "price" in ch:
            api("POST", f"products/{lp['id']}/variants/{lv['id']}",
                {"pricing": {"basePrice": {"currency": "USD", "value": f"{float(ch['price'][1]):.2f}"}}})
        print("update", sku, ch)
    for sku in retire:
        print("retire (manual): ", sku, "is live but not in catalog.yaml; add it or hide it in Squarespace")


def cmd_audit():
    live = live_products()
    since = (datetime.utcnow() - timedelta(days=60)).strftime("%Y-%m-%dT%H:%M:%SZ")
    orders = api("GET", f"orders?modifiedAfter={since}&modifiedBefore={datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')}")
    sold = set()
    for o in orders.get("result", []):
        for li in o.get("lineItems", []):
            sold.add(li.get("sku"))
    for p in live:
        flags = []
        if not p.get("images"):
            flags.append("no image")
        if not (p.get("description") or "").strip():
            flags.append("no description")
        for v in (p.get("variants") or []):
            q = v.get("stock", {}).get("quantity")
            if q == 0:
                flags.append(f"{v.get('sku')} out of stock")
            if v.get("sku") not in sold:
                flags.append(f"{v.get('sku')} no sale in 60 days")
        if flags:
            print(p.get("name"), "->", "; ".join(flags))


def cmd_lint():
    """Check catalog.yaml on its own: no credentials, no network. Exit 1 on problems."""
    root = os.path.dirname(CATALOG)
    root = os.path.dirname(root)  # agency/
    products = load_catalog()
    problems, notes = [], []
    seen = set()
    for p in products:
        sku = p.get("sku", "?")
        if sku in seen:
            problems.append(f"{sku}: duplicate sku")
        seen.add(sku)
        for k in ("name", "status", "price", "description"):
            if p.get(k) in (None, "", []):
                problems.append(f"{sku}: missing {k}")
        if p.get("status") not in ("draft", "live", "retired"):
            problems.append(f"{sku}: status must be draft, live or retired (is {p.get('status')!r})")
        if p.get("legal_hold") and p.get("status") == "live":
            problems.append(f"{sku}: live with a legal hold")
        try:
            if float(p.get("price", 0)) <= 0:
                problems.append(f"{sku}: price must be positive")
        except (TypeError, ValueError):
            problems.append(f"{sku}: price is not a number")
        imgs = p.get("images") or []
        if not imgs:
            notes.append(f"{sku}: no image")
        for im in imgs:
            if not os.path.exists(os.path.join(root, im)):
                problems.append(f"{sku}: image file missing: {im}")
        d = (p.get("description") or "").strip()
        if len(d.split()) > 60:
            notes.append(f"{sku}: description is {len(d.split())} words (store cards cut around 60)")
        vs = p.get("variants") or []
        if not vs:
            notes.append(f"{sku}: no variants")
        vskus = [v.get("sku") for v in vs]
        if len(set(vskus)) != len(vskus):
            problems.append(f"{sku}: duplicate variant skus")
        for v in vs:
            if sku and not str(v.get("sku", "")).startswith(sku):
                problems.append(f"{sku}: variant {v.get('sku')} does not start with the product sku")
        stock = sum(int(v.get("stock") or 0) for v in vs)
        if p.get("status") == "live" and stock == 0:
            notes.append(f"{sku}: live with zero stock")
    live = sum(1 for p in products if p.get("status") == "live")
    print(f"{len(products)} products ({live} live), {len(problems)} problems, {len(notes)} notes")
    for x in problems:
        print("PROBLEM", x)
    for x in notes:
        print("note", x)
    if problems:
        sys.exit(1)


if __name__ == "__main__":
    {"diff": cmd_diff, "push": cmd_push, "audit": cmd_audit, "lint": cmd_lint}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: sys.exit(__doc__))()
