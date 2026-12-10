# Routes from the design pass (10 Dec 2026)

Where taste decides, two routes are drawn and both kept. The default is in the live output folders; the other is here.
Critique and reasons: `research/2026-12-10-design-critique.md`.

| Family | A (default, live) | B (here) | Regenerate B | Side by side |
|---|---|---|---|---|
| Studio posts | hook at the top, the rest set up from the foot rule | everything scaled up, the content centred under the hook | `python3 tools/studio_posts.py --render --route b` | `studio-a-vs-b.png` |
| Freeport carousel covers | headline, lede, then a window onto what the carousel holds, the stamp landing on its corner | headline set huge, the carousel's stamp drawn large under it, no picture | `python3 tools/freeport_posts.py --render --route b` (to `brands/freeport/assets/routes/covers-b/`) | compare with `brands/freeport/assets/posts/*-1.png` |

Preferred: A. B fills the frame by making everything louder, so the hook, the list and the body compete and the
long posts run into the rule; A keeps the 36 px body and gets its weight from the position: the point sits on the
rule where the eye ends.

Freeport covers, preferred: A. The cover is the tile in the grid; A puts the goods in it (a stamp, a stud, a label,
the four pieces), so five Bonded and Cleared tiles read as five different things. B is louder and cleaner, but five
big stamps in a row read as one tile repeated, and the stamp is already on every other post.
