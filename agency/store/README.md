# Store

`catalog.yaml` is the source of truth. Edit it, run `/sync-store` to see the diff against Squarespace, approve, push.

The Squarespace Commerce API covers products, variants, inventory, pricing and orders. It does not cover site pages or the blog; those changes are done in the browser.

Monthly audits land in `audit-YYYY-MM.md`.

**Tax** (from `research/2026-12-10-sales-tax.md`, search excerpts, the accountant confirms): the store runs Squarespace
automated taxes with New York registered and the Clothing & Footwear product tax code on every Freeport product, so
the under-$110 exemption applies per item ($62, $64, $85 carry no state tax; the $150 hoodie is taxed at the delivery
address's rate, 8.875% in NYC). Manual tax rates cannot exempt single products, so automated taxes are not optional.
Nothing is collected for other states until a state's threshold is crossed. Prerequisite: the Certificate of
Authority, applied for at least 20 days before the first sale; returns are annual at $3,000 of tax or less.

`policies.md` is the shipping, returns, sizing and care page as draft copy with brackets for Leo; it must match the blocks in `brands/freeport/copy/boilerplate.md`.
