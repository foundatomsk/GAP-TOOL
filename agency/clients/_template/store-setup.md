# Store set-up: _(client)_ (Launch Kit)

*The Squarespace part of a Launch Kit ($4,500, `CLAUDE.md`): the store set up with 12 products, a product-image
template, 12 posts and a launch email. The work happens in the client's own Squarespace account; the agency uses a
contributor seat the client grants and removes at handoff, never a shared password.*

## From the client before we start

- [ ] Squarespace site exists on a Commerce plan the client chose and pays for; a contributor invite to the studio address.
- [ ] The twelve products as a list: name, price, variants (size, colour), stock per variant, weight for shipping, one paragraph each or the facts for us to write one.
- [ ] Product photos (phone photos are fine; the template crops to square) or a date for a photo session.
- [ ] Shipping: where they ship, from where, and whether a flat rate or carrier rates.
- [ ] Tax: their registration state; whether they want automated taxes on (the agency recommends it; the client's accountant confirms).
- [ ] Policies: returns window, who pays return shipping; the agency drafts the page from these two facts.
- [ ] The legal name and address for the footer and the order email.

## What the agency builds

| Step | Where | Tool |
|---|---|---|
| Catalog as a file first: twelve rows, variants, prices, stock, copy | `store/catalog.yaml` in the client's folder | by hand from the list above |
| Push as drafts, diff shown to the client before anything is visible | the client's Squarespace, Commerce API | `/sync-store` (`tools/squarespace_sync.py`) |
| Product-image template: 2000 x 2000, the product on the client's paper colour, no text | `deliverables/` | `brand/sizes.md` sizes; render with `tools/render_asset.js` |
| Twelve products' images from the template | the store | |
| Policies page and checkout footer copy | the store, by hand in the browser | from the two facts above |
| Launch email as `.md` plus an HTML build if their email tool takes one | `deliverables/` | |
| Twelve launch posts | the client's queue folder | `/post` |

## Launch day

1. Client ticks the final product list and prices in writing.
2. Products flipped to visible by the client or by the agency on the client's yes, during a call.
3. Launch email sent by the client from their own tool.
4. First post published on the client's approval; the rest on the calendar.
5. The agency's contributor seat removed by the client within a week; recorded in `handoff.md`.

## Not done by the agency

Domain and DNS, payment processor onboarding (Stripe or Squarespace Payments: the client's identity and bank),
tax registration, and anything that needs the client's password.
