# Squarespace Commerce API vs `tools/squarespace_sync.py` · 10 December 2026

**Question.** Does the sync tool's picture of the Squarespace Commerce API (fields, endpoints, images, inventory, auth, plan) hold in 2026, and can the API set the Clothing & Footwear product tax code the sales-tax brief requires?

**Method.** Read-only, 10 Dec 2026. No web search was possible (budget exhausted); developers.squarespace.com, support.squarespace.com, apis.io and mcp.squarespace.com do not resolve here. Every quote is **from third-party transcriptions of the official docs** on GitHub: (A) `fraser-svg/squarespace-kb`, "Fetched: 2026-08-28"; (B) `j-low/gocommerce` Go bindings, Jan 2025; (C) `api-evangelist` pricing transcript, 28 Oct 2026; (D) `zaydiscold` OpenAPI map, Aug 2026. Verify in the official docs from Leo's browser before the first push.

## 1. Product and variant fields

| Point | As quoted | Applies how | Source |
|---|---|---|---|
| Product fields | "`name`, `description`, `type` (PHYSICAL/SERVICE/GIFT_CARD/DIGITAL), `isVisible`, `urlSlug`, `pricing`, `images[]`, `tags[]`, `storePageId`, `seoOptions`"; update request adds `variantAttributes`. | Name, description, visibility, tags, slug, SEO title/description all API-settable. Tool sends no `tags`. | A; B |
| Store page | Create example `"storePageId": "page123"`; Go marks it required; `GET commerce/store_pages` lists `{id, title, isEnabled}`. Update request lacks it. | Page assignment **is** settable at create (not after). Tool omits it (line 112). | A; B |
| Variant fields | "`sku` (≤60 chars), `pricing` (required), `attributes` (PHYSICAL only), `gtin`, `mpn`, `shippingMeasurements`, `stock` (PHYSICAL only), `image`." `shippingMeasurements`: `weight {unit, value}`, `dimensions`. | Weight **is** settable. Stock accepted at create; the variant update request has **no stock field**. | A; B |
| Tax | No tax, tax-code or tax-category field in any product or variant list (A, Aug 2026; B, Jan 2025). "Automated tax rates (paid feature ...)". | The Clothing & Footwear code is **browser-only**: Leo sets it per product after a push. | A 05/06 |
| Price | `Amount`: `currency` string, `value` string; example `"value": 49.99`. | Tool's `"58.0"` parses; prefer `f"{price:.2f}"`. | A; B |

## 2. Images

| Point | As quoted | Applies how | Source |
|---|---|---|---|
| Upload | `POST /commerce/products/{productId}/images` "Upload image (async processing)"; Go sends `multipart/form-data`, file field `file`, expects `202 Accepted` + `{"imageId"}`. | Multipart, not an upload URL. Answers the tool's blocker (lines 12–14). | A; B |
| Status | `GET .../images/{imageId}/status` → `{"status"}`. | Poll before assigning. | A; B |
| Variant image | `POST .../variants/{variantId}/image` `{"imageId"}`; alt text `POST .../images/{imageId}` `{"altText"}`; reorder `.../order` `{"afterImageId"}`. | Colour variants can carry their own mockup. | A; B |
| Limit | Site uploads: "Images: max 20 MB per file". **API limit not reached.** | 2000 × 2000 PNGs are fine. | A 09 |

## 3. Inventory

| Point | As quoted | Applies how | Source |
|---|---|---|---|
| Endpoint | `POST /1.0/commerce/inventory/adjustments` (requires `Idempotency-Key`): `incrementOperations`, `decrementOperations`, `setFiniteOperations` [{quantity, variantId}], `setUnlimitedOperations` [ids]; returns 204. `GET /1.0/commerce/inventory` paginated; `/{variantIdCsvs}` up to 50. | Absolute (`setFinite`) and relative both exist. Tool has neither; `stock` is pushed only at create. | A; B; D |
| Rate limit | "300 requests/minute (5 req/sec) per key/token. Over limit → 429 ... ~1-minute cooldown." | ~40 calls per full push; add a 429 back-off anyway. | A §6 |

## 4. Authentication and plan

| Point | As quoted | Applies how | Source |
|---|---|---|---|
| Key | "Settings → Advanced → Developer API Keys"; "Permissions are chosen at creation (per-API, Read Only or Read/Write) and cannot be edited afterward"; "Shown once". | Products R/W, Inventory R/W, Orders Read Only. | A §2 |
| Headers | "`Authorization: Bearer <token>`"; "`User-Agent` ... required; using a generic/default User-Agent risks stricter rate limiting". | Tool lines 41–42 match. | A §3 |
| Plan | Dev docs: "Commerce Advanced"; support article: Orders/Inventory/Transactions from "Core, Plus, Advanced"; pricing page, 28 Oct 2026: "Commerce APIs are included as a feature on Core and above". Products tier not in any excerpt. | Core should do; confirm the key panel on the live plan. | A (conflict); C |

## 5. Tool vs docs

| Point | As quoted | Applies how | Source |
|---|---|---|---|
| Versioning | "Versioning is per-API (embedded in the path ...), not a single global header." A: Products at `/v2/commerce/products`; B and D: `1.0/commerce/products`. | No header needed (tool sends none). Line 22 uses `1.0`; **conflict, unverified** whether Products moved to v2. | A; B; D |
| Pagination | `pagination.hasNextPage`, `nextPageCursor`, `nextPageUrl`; `?cursor=`. "Cursors are dynamic." | Lines 50–52 match. | A §7; B |
| Updates | `POST /products/{productId}` "Partial update"; `POST .../variants/{variantId}` "Partial update variant". | Lines 127–130 match. | A |
| Orders | `modifiedAfter`/`modifiedBefore` "must be used together"; "Up to 50 orders per page"; list key `result`. | Lines 139–141 match; the audit reads one page, so order 51+ is dropped. | A; B |

## What this means

- **Tax code is browser-only.** No tax field in the API; after a push Leo sets Clothing & Footwear on each new product, then tests one NYC and one upstate address (sales-tax brief §2).
- **Add `storePageId`** to the create body (line 112) from `GET commerce/store_pages`, or creates will likely 400. Send `tags` too.
- **Stock through the Inventory API**: a `setFiniteOperations` call with an `Idempotency-Key` (uuid4), and diff stock, so catalog `stock:` means something after the first push.
- **Images are multipart** (`file` field, 202, poll, assign to variant); implement with a 20 MB ceiling until the API limit is read.
- **Verify the Products path** (`1.0` vs `v2`) and the API-key panel on the live plan from Leo's browser; page the orders list in `audit`; add 429 back-off.

## Sources

- (A) fraser-svg/squarespace-kb, 05-apis.md / 06-commerce.md / 08-billing-plans.md / 09-limits-gotchas.md, fetched 2026-08-28 — https://raw.githubusercontent.com/fraser-svg/squarespace-kb/main/05-apis.md (cites developers.squarespace.com/commerce-apis/{overview, products, inventory, orders, authentication-and-permissions, rate-limits, making-requests} and support.squarespace.com/hc/en-us/articles/236297987)
- (B) j-low/gocommerce v1.0.1 (Jan 2025) — https://raw.githubusercontent.com/j-low/gocommerce/master/products/types.go ; .../products/client.go ; .../inventory/types.go ; .../common/types.go ; .../orders/types.go ; https://pkg.go.dev/github.com/j-low/gocommerce/products
- (C) api-evangelist/squarespace, plans/squarespace-plans-pricing.yml, generated 2026-10-28 from squarespace.com/pricing — https://raw.githubusercontent.com/api-evangelist/squarespace/main/plans/squarespace-plans-pricing.yml
- (D) zaydiscold/squarespace-cli-mcp-api, api-map/openapi/squarespace-api-map.json (Aug 2026) — https://raw.githubusercontent.com/zaydiscold/squarespace-cli-mcp-api/main/api-map/openapi/squarespace-api-map.json
- Not reached (blocked or unresolvable from this container): https://developers.squarespace.com/commerce-apis/products-overview ; https://developers.squarespace.com/commerce-apis/inventory-overview ; https://developers.squarespace.com/commerce-apis/authentication-and-permissions ; https://support.squarespace.com/hc/en-us/articles/236297987 ; https://apis.io/apis/squarespace/squarespace-products-api/ ; https://mcp.squarespace.com/mcp
