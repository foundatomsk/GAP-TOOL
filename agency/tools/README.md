# Tools

Skeletons that the skills call. Each needs credentials that are never stored in
the repo; they come from the environment (set through the secure credential
form in a session, or the environment's settings).

| Tool | Needs | Does |
|---|---|---|
| `instagram_publish.py` | `META_ACCESS_TOKEN`, `IG_USER_ID` | publishes an approved queue file (image, carousel or reel) via the Graph API |
| `squarespace_sync.py` | `SQUARESPACE_API_KEY` | diff / push / audit `store/catalog.yaml` against the Commerce API |
| `render_asset.js` | Playwright + Chromium (preinstalled in cloud sessions) | renders an HTML/SVG file to PNG at a given size |

Setup once credentials exist:

- Instagram: a Business or Creator account linked to a Facebook Page; a long-lived user token with `instagram_basic`, `instagram_content_publish`, `pages_read_engagement`; the IG user ID.
- Squarespace: Commerce API key with Products, Inventory and Orders permissions (Settings > Developer Tools > API Keys).
