# Decisions and lessons

One line each, newest first. Why we chose what we chose, so no session re-litigates it.

- 2026-12-10: The studio feed shows real work (from the capabilities deck, numbers as stated there) or samples labelled as samples. No invented results ("twice the clicks" is gone). Client names and photos on the feed wait for Leo's yes per post.
- 2026-12-10: Runner-name pre-screen from search excerpts: Port of Entry is the cleanest (its only class 25 registration lapsed in 2010), Declared has close neighbours, Bonded is crowded and stays a stamp word only. Lawyer's search decides.
- 2026-12-10: The agency runs out of this folder. Sessions are staff, Routines are the calendar, Leo approves anything outward-facing by default.
- 2026-12-10: The studio is High Tide Studios, New York. Its first own label is Freeport (working name), per Draft 01 of the brief. The agency naming options in the ideation doc now apply only to future sub-brands.
- 2026-12-10: Nothing that carries another company's mark or a lyric ships without Leo choosing a legal path first (house rule, from the Freeport brief, section 7).
- 2026-12-10: Freeport name has a live class 25 conflict on paper (Academy, Ltd.). Decision owed by Leo: book the lawyer's search with runners Port of Entry, Declared, Bonded. Artwork isolates the name to one string per piece so a rename is cheap.
- 2026-12-10: The studio's own deck calls it Hitai Studio (hitaistudio.com) and sells scoped jobs (drop graphic, capsule, pop-up) to brands like adidas, Nike, Extra Butter. Decision owed by Leo: public name, and packages versus scoped jobs. Until then this folder keeps High Tide Studios and both offer lists.
- 2026-12-10: Pin the Graph API version in `instagram_publish.py` to one with at least a year left (v25.0 today) and re-read the versions table before each quarter's first post; a retired version fails silently, not loudly.
- 2026-12-10: Vet a lead from press before it is cleared, not after: the brand-side pass corrected five premises (a 2025 debut read as 2026, a collection read as a brand, a collab that was one giveaway tee, a borough count, a neighbourhood). A row with an unverified gap is not a lead yet.
- 2026-12-10: Say the AI part first, on the garment and in the caption; never let a render pass as a photo; never generate a photo of a person. The 2024 to 2026 backlashes (Selkie, Baggu, Gucci) came from AI found out or standing in for a real thing, not from AI said plainly (`research/2026-12-10-ai-disclosure.md`).
- 2026-12-10: Stories are files for Leo's phone, never API posts: every story frame keeps the top 250 px and bottom 300 px clear and marks where the sticker goes, so the app adds the countdown or link and nothing is redrawn.
- 2026-12-10: The AI part is said once, first, in the scope email to a client and in the first line of the about page, then not repeated unless asked; the garment and the caption carry it for the label.
- 2026-12-10: A tool that is not run by `check.sh` rots; every read-only tool gets a smoke run there (today, calendar, rename dry run), and every renderer goes in the rename tool's regenerate list.
- 2026-12-10: A check's exit code is read directly, never through a pipe: `sh check.sh agency > log; echo $?`. One broken tool was pushed because `| tail -1` hid a traceback.
- 2026-12-10: Costs and rates are arguments or quotes, never defaults in a tool: the margin calculator takes every cost on the command line and the research briefs mark every figure as an excerpt with its date.
- 2026-12-10: A product is visible on the store only when the catalog says `live`; `draft` and `retired` both stay hidden on push and on diff. The first review of the sync tool found it would have flipped every draft visible.
- 2026-12-10: Muted (#7a756d) on paper is 4.0:1, so muted is a large-text colour only (28 px and up on a post, 12 pt in print); small text is ink. Measured in `brand/contrast.md`; the 22 px pillar label on the post template is the one place that breaks it, fix owed to Leo.
- 2026-12-10: A package must clear $60 an hour on the estimated hours (`goals/package-hours.md`); re-time after each real job. Studio Monthly fails on the first estimate and waits on Leo.
- 2026-12-10: The commit is gated on the check's exit code (`if [ $rc -eq 0 ]`), not run after it: one commit went in with a failing path check because `git add` followed the echo.
- 2026-12-11: Isometric scenes are drawn from one set of helpers (`tools/hitai_poster.py`: projection, shaded boxes, text on faces, callouts) and every poster tool imports them; a fix to the helpers re-renders every study. Callouts count towards the scene's bounding box, or they fall off the page.
- 2026-12-11: In the motion pieces, one keyframe timeline per moving part; two chained CSS animations with fill-mode both override each other, and a lift is a positive translateY on a part drawn raised.
- 2026-12-11: Posters are posters, not diagrams. Image to the edges, big title on the image, a colour field, one line of small print; callouts only in a `--notes` working version (Leo, on the first eight studies).
