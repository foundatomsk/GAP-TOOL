# Store

`catalog.yaml` is the source of truth. Edit it, run `/sync-store` to see the diff against Squarespace, approve, push.

The Squarespace Commerce API covers products, variants, inventory, pricing and orders. It does not cover site pages or the blog; those changes are done in the browser.

Monthly audits land in `audit-YYYY-MM.md`; every push is a row in `sync-log.md`.

**Tax** (from `research/2026-12-10-sales-tax.md`, search excerpts, the accountant confirms): the store runs Squarespace
automated taxes with New York registered and the Clothing & Footwear product tax code on every Freeport product, so
the under-$110 exemption applies per item ($62, $64, $85 carry no state tax; the $150 hoodie is taxed at the delivery
address's rate, 8.875% in NYC). Manual tax rates cannot exempt single products, so automated taxes are not optional. The API has no tax field
(`research/2026-12-10-squarespace-api.md`, read from third-party copies of the docs because the developer site did not resolve; confirm there before the first push), so after every push that creates a product Leo opens it in the browser and sets
the Clothing & Footwear code, then tests one NYC and one upstate address.
Nothing is collected for other states until a state's threshold is crossed. Prerequisite: the Certificate of
Authority, applied for at least 20 days before the first sale; returns are annual at $3,000 of tax or less.

**Shipping** (from `research/2026-12-10-shipping.md`, excerpts; Leo picks): the brief's fitting default is USPS Ground Advantage bought
through a label service (Pirate Ship or Shippo), which the excerpts give $100 insurance and tracking; Squarespace's own labels
carry no insurance and no international. Returns are pay-on-use USPS labels through the same service and a manual refund in
Squarespace. Still open before February: FedEx, DHL and UPS rates, the customs-form flow, the January 2027 USPS prices, and a
fit test of the packing card and a folded tee in the 10 x 13 in mailer.

`policies.md` is the shipping, returns, sizing and care page as draft copy with brackets for Leo; it must match the blocks in `brands/freeport/copy/boilerplate.md`.
