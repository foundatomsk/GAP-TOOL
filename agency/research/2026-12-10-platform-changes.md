# Platform changes that touch our tools · 10 December 2026

Read from search excerpts on 10 December 2026; the official pages themselves were not fetched (the Meta
developer site serves several copies of each page and they disagree). Re-check each line before the first
live use of the tool it names.

## Instagram (Meta Graph API) · `tools/instagram_publish.py`

| Finding | What we did | Source |
|---|---|---|
| Graph API **v21.0**, which the tool pinned, is listed as deprecated and removed on **21 January 2027**. Retired Graph versions are not rejected; calls are silently served by the next oldest usable version. | Pinned **v25.0** (released 18 February 2026; versions live about two years from the next release) and added a `GRAPH_API_VERSION` override. Confirm the live versions table before the first post on 6 January. | Meta blog "Introducing Graph API v26" (29 Jul 2026); Meta versioning docs |
| The publishing cap reads **100 API-published posts per 24-hour moving window** on one copy of the docs and **50** on another; a carousel counts as one. The `content_publishing_limit` endpoint returns the live number. | Our queue never exceeds one post a day per account; no change. Add a `content_publishing_limit` read to the tool before the first batch if we ever schedule more than ten a day. | Meta content-publishing docs; third-party rate-limit guides |
| Carousel flow unchanged: child containers, then `media_type=CAROUSEL`, then publish. 2026 changelog entries cover AI-generated-content labels, caption add-ons (polls, comment prompts) and a paid-partnership label at publish time. | Nothing to change. Note for later: the **AI-generated content label** field may matter for us, since our posts say a model designed the work; read the changelog entry before the first post and decide with Leo whether to set it. | Meta Instagram Platform changelog |
| Stories still cannot be published by API. | Unchanged; stories stay manual. | Meta docs |

## Instagram profile grid · `brand/sizes.md`

| Finding | What we did | Source |
|---|---|---|
| The profile grid shows **3:4** tiles (change dated January or late 2025 by different sources); non-3:4 images are centre-cropped, so a 4:5 feed image loses about 34 px on each side at 1080 wide. Instagram added native 3:4 feed uploads (1080 x 1440). The app has an "Adjust preview" option (Fit, black or white background) per post. | Kept 1080 x 1350 as the feed size (it still fills the most feed) and added the 3:4 grid crop to the safe-area note in `brand/sizes.md`. The generators keep text inside 1080 x 1080 already, which is inside the crop. | Buffer, Oktopost, Linearity, Neal Schaffer guides (2026) |

## Squarespace Commerce API · `tools/squarespace_sync.py`

| Finding | What we did | Source |
|---|---|---|
| No 2026 change to `POST commerce/products` found. Integer API versions since v2; additive response fields ship without a version bump, so clients must tolerate new fields. At most **six attributes** per create or update, no duplicates. | The tool already ignores unknown fields. Nothing to change until the key arrives and `diff` runs for real. | developers.squarespace.com (create product, upgrade guide, changelog) |

## Watch list

- Meta versions table: v22.0 until 20 May 2027 (one source); v26.0 current; expiry of v24.0 reads as both "6 Oct 2026" and "TBD" on different pages.
- Marketing API is on a separate 90-day clock and fails outright at expiry; we do not use it.
- Next read: the week of 4 January 2027, before the first studio post.
