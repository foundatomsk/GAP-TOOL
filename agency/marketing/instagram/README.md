# Instagram

`queue/` holds posts waiting to go out, one file each, named `YYYY-MM-DD-slug.md`.
`published/` gets the same file moved after publishing, with the post ID and permalink added.

Publishing goes through `tools/instagram_publish.py` (Meta Graph API, Business or
Creator account linked to a Facebook Page). The image must be at a public URL at
publish time. Stories cannot be posted by API.

## Queue file template

```
---
date: 2027-01-06
time: 11:00
pillar: teach
format: single        # single | carousel | reel (a reel adds `video:` with the .mp4; `asset` is its 1080 x 1920 cover; at publish time `asset_url` is [video, cover])
status: draft         # draft | approved | published
asset: marketing/instagram/assets/2027-01-06-teach-contrast.png   # relative to agency/; a [list] for carousels
asset_url:            # public URL, filled at publish time
alt: Two versions of the same poster, one with low contrast and one fixed.
hashtags: #smallbusinessdesign #branding #typography #designtips #logo
---
Hook line here.

One idea, two or three sentences at most.

One ask.
```
