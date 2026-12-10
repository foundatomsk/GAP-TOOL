---
name: post
description: Plan, write and produce Instagram posts from the content pillars; publish only approved queue files.
---

# /post

Modes: `plan` (fill the queue), `make <queue-file>` (write caption + produce the asset), `publish <queue-file>` (send an approved post).

## Plan
1. Read `marketing/instagram/content-pillars.md` and the files in `marketing/instagram/queue/`.
2. Find the gaps in the next 7 days against the cadence. No pillar twice in a row.
3. For each gap write a queue file from the template in `marketing/instagram/README.md`, status `draft`, with a one-line asset spec.
4. Run `python3 tools/queue_check.py --schedule`, then `python3 tools/grid_preview.py` and `python3 tools/calendar_preview.py`; look at the grid and the calendar (no gap over a week, no pillar twice running, both accounts not stacked on one day).
5. Report: what was added, what the week looks like. Stories are not queue files: they are frames in `marketing/instagram/assets/stories/` posted by hand.

## Make
1. Read the queue file, `brand/brand.md`, `brand/sizes.md`.
2. Caption: hook line under 8 words, one idea, one ask. Follow the voice rules in `CLAUDE.md`. Hashtags go in the file's `hashtags` field, 5 max.
3. Asset: build it as HTML/SVG from `brand/post-template.html` (create the template from `brand/brand.md` if it does not exist), render to PNG at the size in `brand/sizes.md` with `tools/render_asset.js`, save under `marketing/instagram/assets/`.
4. Write alt text. Set the `asset` path. Leave status `draft`.
5. Show Leo the caption and the image, offer one alternative hook.

## Publish
Only if status is `approved` and `CLAUDE.md` clears it (or Leo said so in this session).
1. Make sure `asset_url` is a public URL (upload to the configured host if empty).
2. Run `python3 tools/instagram_publish.py <queue-file>`.
3. Move the file to `marketing/instagram/published/` with the returned post ID and permalink added. Post the hashtags as the first comment.
4. Append one line to `goals/weekly/` current file under Shipped.
