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

## check.sh (repository root)

`sh ../check.sh agency` runs the agency's fast checks together: Python syntax, the Instagram queue, the catalog lint, a status-report build and every deck spec. CI runs the whole script on each push; run it before one.

## freeport_stories.py

`python3 tools/freeport_stories.py --render` writes six 1080 x 1920 story frames to `brands/freeport/assets/stories/` (seven days, declaration, three days, tomorrow, today, declared). Stories cannot be posted by API, so they are files for Leo's phone; the top 250 px and bottom 300 px stay clear for the story UI, and a dashed box marks where the countdown or link sticker goes in the app. Reuses the post CSS and the stamp.

## lead_mock.py

`python3 tools/lead_mock.py "Lead name" --render` draws a labelled SAMPLE frame (1080 x 1350) from the lead's block in `pipeline/first-touch-prep.md` into `pipeline/mocks/` (twelve rendered, one per prep block): subject as the hook, idea and gap as the body, the day-4 asset named in a well, a red band that says it is a sample. The placeholder `/outreach` attaches on day 4 until the bespoke mock replaces it. `--list` shows the leads with a block.

## new_client.py

`python3 tools/new_client.py "Name" [--lead]` copies `clients/_template/` to `clients/<slug>/`, fills the name, writes today's first status line and the empty `assets/` and `deliverables/` folders; `--lead` adds a `new` row to `pipeline/leads.md`. Refuses to overwrite.

## freeport_margin.py

`python3 tools/freeport_margin.py 001-03=<cost> ... [--label x --pack x --ship x --setup x --run n --wholesale 0.5]` prints landed cost, direct and wholesale margin and break-even units per piece, with retail read from `store/catalog.yaml` and every cost given on the command line from the quotes. Writes nothing; rows are copied into `brands/freeport/quotes/comparison.md` by hand.

## weekly_scaffold.py

`python3 tools/weekly_scaffold.py --write` creates the coming week's review file with the sections from `goals/weekly/README.md`, the numbers that can be read from the files (pieces with print files, posts queued per account, leads by status, client folders, decisions logged), last week's column copied from the previous review, and the previous Waiting on Leo list carried over for pruning. Without `--write` it prints. `/weekly-review` starts here.

## prose_check.py

`python3 tools/prose_check.py` reads the outward Markdown (site copy, Freeport copy and press, the stockist letter, the policies page, client emails, the drop-list spec) and fails on a hype word, an exclamation mark, a doubled word, a scaffold placeholder or a TODO; warns on double spaces and sentences over 45 words. `--all` reads every agency Markdown as warnings. Runs in `check.sh`.

## contrast.py

`python3 tools/contrast.py '#7a756d' '#f4efe6'` prints the WCAG 2 contrast ratio and grade for two hex colours; `--table` prints both palettes. The measured tables and the rules drawn from them are in `brand/contrast.md`.

## path_check.py

`python3 tools/path_check.py` finds every backticked path and local link in the agency Markdown (448 at last count) and fails if one does not exist, trying the repository root, the agency folder and each folder above the file. Bare names such as `status.md`, folder names such as `assets/` and placeholders in angle brackets are skipped. `--list` prints every path checked. Runs in `check.sh`; it caught eight stale paths the day it was written.

## client_templates.py

`python3 tools/client_templates.py --client <slug> --render`: the three Instagram post templates a Brand Sprint hands over (hook, photo, list) at 1080 x 1350, in the client's palette and type from `clients/<slug>/brand.yaml`, written to `clients/<slug>/deliverables/templates/`. The client edits the text in the HTML and re-renders with `render_asset.js`.

## client_email.py

`python3 tools/client_email.py --client <slug> --render`: the launch email a Launch Kit hands over, 600 px wide, table layout with inline styles so mail clients render it, in the client's palette and type from `clients/<slug>/brand.yaml`. Three subject lines and the preheader sit in a comment at the top; every bracket is for the client to replace; the footer carries the unsubscribe link and the postal-address line the law asks for. Writes `clients/<slug>/deliverables/launch-email.html` and a PNG preview. Nothing is sent.

## brand_guide.py

`python3 tools/brand_guide.py` writes `brand/guide.html` and `guide.pdf`: the studio's brand on one letter page (name, palette swatches, type samples, voice, layout rules, marks). `--client <slug>` builds a client's Brand Sprint guide from `clients/<slug>/brand.yaml` (template copied in by `new_client.py`) and the marks in `clients/<slug>/assets/`, into `clients/<slug>/deliverables/`; the page does not change. Sample: `--client _sample-marlow-bakes`.

## studio_stories.py

`python3 tools/studio_stories.py --render` writes nine 1080 x 1920 story frames (six for launch week, three for the label's drop week) to `marketing/instagram/assets/stories/` (hello, how a job runs, two routes, ask us, the folder, three jobs), for hand posting from 6 January 2027. Same safe zones and sticker boxes as the Freeport set.

## calendar_preview.py

`python3 tools/calendar_preview.py` writes `marketing/instagram/calendar.png`: the queue as month grids, one row of months per account; outlined boxes are drafts, filled ones approved or published, a square marks a carousel and a triangle a reel. `--text` prints the same as a table. Read it for cadence (gaps over a week, the same pillar twice running, both accounts on one day); the grid preview shows how the feed looks, this shows when it moves.

## today.py

`python3 tools/today.py [date]` prints the day's list: the routine that runs today, posts due today and tomorrow (flagging drafts that will not publish), leads whose next action is due, the story frames to post by hand (`marketing/instagram/stories.md`), each label's production steps this week, and the blockers. Read-only; run it at the start of a session, before `STATUS.md`. `--week` prints the next seven days of posts, production steps and leads instead.

## status_report.py

`python3 tools/status_report.py` rebuilds `STATUS.md`, the one-page board: blockers from `CLAUDE.md`, the latest weekly review's Waiting on Leo and targets, goal metrics, the last status line per label, Instagram queue counts and next posts, pipeline counts, decks, latest decisions, recent commits. Run it at the end of every session; never edit `STATUS.md` by hand.

## queue_check.py

Checks every file in `marketing/instagram/queue/` against the house rules (fields, asset exists and is a listed size, alt text, hashtags, hook length, no exclamation marks or hype words, schedule clashes) and prints the calendar with `--schedule`. Exit 1 on errors. Run it before approving anything and in the daily content-queue routine.

## tee_data.py

`python3 tools/tee_data.py [csv] [--diff previous.csv]` recomputes the twelve Tee Design Breakdown measures from a `research/data/tees-*.csv` and, with `--diff`, prints last month's column beside them and the rows added, dropped and repriced. The monthly re-tag routine pastes its output.

## render_reel.js and reels.py

`node tools/render_reel.js in.html out.mp4 [seconds] [fps]` seeks every CSS animation on a page frame by frame and encodes an H.264 MP4 (1080 x 1920) plus a `-cover.png`; deterministic, no screen recording. `python3 tools/reels.py --render` writes the ten reel sources (Freeport "The stamp lands", "The ledger" and "Six pieces"; studio "Drag the space", "One edge", "Contrast", "Three photos", "One typeface", "One window" and "Alt text"), renders them and writes their queue files (`format: reel`, `video:` field for the publisher).

## grid_preview.py

`python3 tools/grid_preview.py` lays each account's queue (plus published posts) out as its profile grid, newest top-left, three columns, at the 3:4 crop Instagram applies, in `marketing/instagram/grid-<account>.png`. Run it after reordering the queue; the feed is read as a grid before any post is read alone.

## freeport_artwork.py and freeport_posts.py

Freeport Drop 001 generators: print files, previews and flat mockups (`freeport_artwork.py --render`), then the Instagram run-up queue and slides (`freeport_posts.py --render`; the four March posts declare Drop 002 references and hold on Leo's yes to draw). Edit the scripts, not their outputs.

## studio_posts.py

The studio's first 13 Instagram posts (ideation section 5) as draft queue files and rendered slides in `marketing/instagram/assets/`, from the paper direction of `brand/post-template.html`. The Gap Tool reel has a cover only; the 15-second screen capture is recorded by hand.

## render_pdf.js

`node tools/render_pdf.js in.html out.pdf [width] [height]`: HTML to PDF with Playwright, for line sheets and decks.

## deck_build.py

`python3 tools/deck_build.py decks/<folder>/deck.yaml --pdf`: a YAML spec (cover, statement, bullets, three, table, price, next, image) to a 16:9 HTML deck and PDF. `theme:` picks `studio` (paper and ink, default), `editorial` (Inter and Newsreader on warm grey, the look of the studio's own capabilities deck) or `freeport` (house codes: paper, one red, Archivo caps, Plex Mono ledger). Also `grid` (2 to 6 images) and `note` (a hold stamp) slides; an `image` slide with a `body` splits image left, text right. Warns when a body passes 40 words.

## studio_profile.py

`python3 tools/studio_profile.py --render`: the studio's Instagram avatar (the mark on paper) and five highlight covers, one per pillar, in `marketing/instagram/assets/profile/`; the fields, bio options and highlight plan are in `marketing/instagram/profile.md`.

## freeport_packaging.py

`python3 tools/freeport_packaging.py --render`: the packaging kit for Drop 001 (swing tag per piece, packing declaration card, seal sticker, size stickers) in `brands/freeport/print/packaging/`, drawn with `freeport_artwork.py`'s helpers; spec and quantities in `brands/freeport/spec/packaging.md`.

## freeport_popup.py

`python3 tools/freeport_popup.py --render`: the Customs Desk kit for the Drop 001 pop-up (visitor declaration card, ledger page, desk sign, stamp die, wall-print note) in `brands/freeport/print/popup/`, drawn with `freeport_artwork.py`'s helpers so a rename covers it.

## freeport_presskit.py

`python3 tools/freeport_presskit.py`: the Drop 001 press kit as a six-page letter PDF in `brands/freeport/press/kit/`, from `release-drop-001.md`, `fact-sheet.md` and the product renders. Edit the Markdown, not the script; the DRAFT stamp stays until the name clears.

## freeport_linesheet.py (line sheet and order form)

`python3 tools/freeport_linesheet.py`: the one-page wholesale line sheet in `brands/freeport/decks/wholesale-line-sheet.pdf`, rows from `store/catalog.yaml` (so it never disagrees with the store), wholesale and minimums left blank until Leo sets them, held pieces unpriced; and `wholesale-order-form.pdf`, the one-page order form with a size grid per colourway, ship window, cancel date and terms.

## freeport_lookbook.py

`python3 tools/freeport_lookbook.py`: the Drop 001 lookbook shell, eight letter pages (cover, the method, one per cleared piece with three photo slots, the Customs Desk, the fact sheet) from the catalog. A slot shows the sample-day select when `brands/freeport/assets/photos/` has it, else the flat render or a dashed box naming the frame it waits for. Rebuild after 22 January with the same command. Writes `brands/freeport/decks/lookbook.html` and `.pdf`.

## freeport_drop002.py

`python3 tools/freeport_drop002.py --render`: the Drop 002 stripe orders as one spec page (six sequences as bars, millimetre widths, objects and ports) in `brands/freeport/print/drop-002/`. No garments.

## freeport_calendar.py

`python3 tools/freeport_calendar.py`: the Drop 001 production plan (`brands/freeport/production.md`) as one letter page in the label's forms, `brands/freeport/decks/production-calendar.html|pdf`. Regenerate after any date moves; the Markdown is the source.

## freeport_campaign.py

`python3 tools/freeport_campaign.py`: the Drop 001 campaign kit in `marketing/campaigns/2027-02-drop-001/assets/` (avatar, four highlight covers, holding page, OG image, email header, launch email), drawn with `freeport_artwork.py`'s helpers so a rename covers it.

## freeport_deck.py

`python3 tools/freeport_deck.py --pdf`: the Freeport Drop 001 stockist and press deck in `brands/freeport/decks/drop-001-stockist/`, written as a `deck_build.py` spec so the label name stays one string (`freeport_artwork.NAME`).

## squarespace_sync.py

`diff`, `push` (after approval) and `audit` talk to the Squarespace Commerce API and need `SQUARESPACE_API_KEY`. `lint` checks `store/catalog.yaml` on its own (fields, statuses, prices, image files, variant SKUs, legal holds) and exits 1 on a problem; run it before every diff and in the monthly audit.

## rename_label.py

`python3 tools/rename_label.py --to "New Name"` shows what a label rename touches; `--apply` does it (every name, the `brands/freeport/` folder, queue file names, account, hashtag, catalog), `--regenerate` then rebuilds artwork, posts, campaign kit, stockist deck, queue check and the status board. History (`research/`, weekly reviews, decisions) is left as written. Tested end to end in a scratch copy on 10 Dec 2026 with "Port of Entry" (twice; the second run covered reels and studio posts). Code identifiers stay: `tools/freeport_*.py` and the deck theme `freeport` never render on a page.

## review_packet.py

`python3 tools/review_packet.py` writes `goals/packets/<date>/packet.pdf`: everything waiting on Leo with a picture next to it (decisions, label pieces with yes/no boxes, every queued post's first slide with post/hold/cut, deck covers, blockers). Build it at the end of a block and in the weekly review; Leo answers by number.

## hitai_poster.py

`python3 tools/hitai_poster.py --render` writes a Hitai Studio poster and a motion piece to `marketing/posters/hitai-fest/`: `poster.html` / `poster.png` (1080 x 1440, 3:4) and `motion.html` / `motion.mp4` (1080 x 1920, 6 s, with `motion-cover.png`). Everything is isometric: five colour blocks on a grey base slab, the stacked name extruded off the green block's front face, the year numeral off the yellow block's side, the shapes (gear, octagon, three tide arcs, a bar, a sunburst) lying on the block tops, a real stair on the pink block, red and grey dots as small spheres, captions on the slab's front faces. In motion the blocks rise, the name slides in row by row, the shapes pop, the stair builds, the numeral slams in, the dots drop. Inspired by a festival book cover Leo sent (December 2026); nothing copied, and the palette is a deliberate departure from `brand/palette.css`, so it is a study, not a brand asset, until Leo says otherwise. `NAME` holds the stacked syllables; the public name is still Leo's call. `--palette studio` writes `poster-studio.*` and `motion-studio.*` in the studio palette (paper tower, ink field, muted, accent, field) so the series can be compared in one palette; `hitai_blocks.py` takes the same flag.

## hitai_blocks.py

`python3 tools/hitai_blocks.py --render` writes the second Hitai poster study to `marketing/posters/hitai-blocks/` (same outputs as `hitai_poster.py`, whose isometric helpers it imports). HITAI stands as five letters of stacked cubes, one colour each, on a paper slab; STUDIO lies flat in front as ink tiles; red spheres on the ground; captions on the slab's front faces and a flat header. In motion the cubes drop in column by column, the tiles rise, the spheres bounce. A 5 x 7 pixel font in `FONT` carries the letters, so another word is a matter of changing `WORD` and `FLAT`. Same study palette, same caveat: not a brand asset until Leo says so.

## hitai_popup.py

`python3 tools/hitai_popup.py --render` writes the third Hitai poster study to `marketing/posters/hitai-popup/` (same outputs; imports the isometric helpers from `hitai_poster.py`). The deck's pop-up job (layout, fixtures, signage, one thing to do) drawn as an exploded isometric kit: plywood floor in sections, a back wall carrying the sign, two scaffold-tube rails with tees on hangers, a counter, a red plinth for the one thing to do; each part floats above its place on dashed leaders with a numbered callout, and the footer carries the legend. The poster stays exploded; in motion the parts settle into place and the leaders fade. This one is in the studio palette, so Leo can compare it with the two study-palette posters. Copy is the deck's wording only.

## hitai_city.py

`python3 tools/hitai_city.py --render` writes the fourth Hitai poster study to `marketing/posters/hitai-city/` (same outputs; imports the isometric helpers and the pixel font from the two tools before it). A city grid of low blocks in paper, field, muted and ink; the raised red blocks spell HITAI and STUDIO when read from above; one block carries the studio callout and the coordinates; big type above and below. Studio palette. In motion the blocks rise in a wave from the back corner, the red ones last. Reference: block-by-block abstractions and isometric pixel maps of New York; nothing copied.

## hitai_capsule.py

`python3 tools/hitai_capsule.py --render` writes the fifth Hitai poster study to `marketing/posters/hitai-capsule/` (same outputs; imports the isometric helpers, the tee path and the callout from the tools before it). The deck's capsule job as an isometric flat lay on a cutting mat: an open mailer box with the folded set of three inside, the lid carrying the launch graphic, a tee laid flat with a sample placement spec in dashed red and dimension lines, a hang tag, one pot of ink; numbered callouts and a legend. Studio palette. The spec is marked SAMPLE and is not a client fact. In motion the set drops into the box, the spec draws itself, the callouts fade in.

## hitai_drop.py

`python3 tools/hitai_drop.py --render` writes the sixth Hitai poster study to `marketing/posters/hitai-drop/` (same outputs; shares the helpers). The deck's drop-graphic job as a screen-print table drawn isometric: a tee pinned flat with the sample mark on the chest, the screen frame floating above on dashed leaders with the stencil in its mesh, the squeegee on the frame, one pot of ink, a swatch card; callouts and legend. Studio palette; the mark is a sample, not a client's. In motion the screen lowers onto the tee, the squeegee pulls across, the screen lifts and the graphic is there.

## hitai_room.py

`python3 tools/hitai_room.py --render` writes the seventh Hitai poster study to `marketing/posters/hitai-room/` (same outputs; shares the helpers and the rail from the pop-up). The studio as an isometric room cutaway: two walls and a floor, the desk with two screens, the print table with a tee, a scaffold rail with tees, a shelf, a window, and the six studies pinned on the back wall as small cards; callouts and legend. Studio palette. The room is a drawing, not the studio's floor plan. In motion the walls rise, the furniture drops in, the cards appear one by one.

## hitai_gap.py

`python3 tools/hitai_gap.py --render` writes the eighth Hitai poster study to `marketing/posters/hitai-gap/` (same outputs; shares the helpers and the callouts). An Illustrator artboard drawn as a white slab with two rows of five blocks: the upper row with its uneven gaps dimensioned, the lower row after one drag of the Gap Tool with every gap equal, the selected gap as a red slab under the cursor. The four callouts are the tool's four behaviours from `script/GapTool.jsx`. Studio palette. In motion the uneven row slides into the even one and the dimensions follow.

## hitai_sheet.py

Not run on its own. `sheet()` is the poster frame every `hitai_*.py` tool hands its scene to: a colour field, the scene scaled past the edges (`fill`, `ax`, `ay`), the title in Archivo Black sized to its longest line, the study number top right, one line of small print at the foot. Leo's note of 11 Dec: "these should be more like posters"; this is that change. Each tool takes `--notes` to draw the callouts, leaders and legends again for a working version.
