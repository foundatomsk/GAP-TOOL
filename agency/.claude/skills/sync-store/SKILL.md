---
name: sync-store
description: Diff store/catalog.yaml against the live Squarespace catalog, propose and (after approval) push changes; monthly audit.
---

# /sync-store

Modes: `diff` (default), `push` (after approval), `audit` (routine).

## Diff
1. `python3 tools/squarespace_sync.py diff` prints products to create, update and retire, with the changed fields.
2. Show the diff to Leo in a table. Nothing is pushed.

## Push
Only after Leo approves the diff in this session (or `CLAUDE.md` clears it).
1. `python3 tools/squarespace_sync.py push`. New products land hidden unless the catalog says `live`.
2. For every product the push created, Leo opens it in the browser and sets the Clothing & Footwear product tax code (no API field; `store/README.md`, Tax). Images and stock after the first create are also browser or first-run work until the tool carries them (`research/2026-12-10-squarespace-api.md`).
3. Record the result in `store/sync-log.md` (date, what changed, which products still need the tax code).

## Audit
0. `python3 tools/squarespace_sync.py lint` first: the catalog file on its own, no key needed.
1. `python3 tools/squarespace_sync.py audit`: out of stock, no sale in 60 days, missing images or descriptions, price mismatches.
2. Write `store/audit-YYYY-MM.md` with a proposed action per item (restock, promo, rewrite, retire).
3. Suggest one store promotion for the month as a campaign brief.
