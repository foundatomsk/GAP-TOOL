# Routes from the design pass (10 Dec 2026)

Where taste decides, two routes are drawn and both kept. The default is in the live output folders; the other is here.
Critique and reasons: `research/2026-12-10-design-critique.md`.

| Family | A (default, live) | B (here) | Regenerate B | Side by side |
|---|---|---|---|---|
| Studio posts | hook at the top, the rest set up from the foot rule | everything scaled up, the content centred under the hook | `python3 tools/studio_posts.py --render --route b` | `studio-a-vs-b.png` |
| Freeport Drop 001 garments | the pieces as drawn on 10 Dec (`brands/freeport/print/`) | a second drawing of each piece (`brands/freeport/print/route-b/`) | `python3 tools/freeport_artwork.py --render` (both routes) | `brands/freeport/assets/routes/garments-a-vs-b.png` |
| Freeport carousel covers | headline, lede, then a window onto what the carousel holds, the stamp landing on its corner | headline set huge, the carousel's stamp drawn large under it, no picture | `python3 tools/freeport_posts.py --render --route b` (to `brands/freeport/assets/routes/covers-b/`) | compare with `brands/freeport/assets/posts/*-1.png` |

Preferred: A. B fills the frame by making everything louder, so the hook, the list and the body compete and the
long posts run into the rule; A keeps the 36 px body and gets its weight from the position: the point sits on the
rule where the eye ends.

Freeport covers, preferred: A. The cover is the tile in the grid; A puts the goods in it (a stamp, a stud, a label,
the four pieces), so five Bonded and Cleared tiles read as five different things. B is louder and cleaner, but five
big stamps in a row read as one tile repeated, and the stamp is already on every other post.

Garments, preferred per piece (Leo's yes is per piece either way):
- 001-03 back: **B**. The A form is a document you read at arm's length; B is the same form with six numbers and a
  stamp you read across a room, and it is still a form. Front: A, the stamp; the stub is good but says less.
- 001-04: **B** on the back (the stack drawn as a drawing sheet is house code 04 made literal), **A** on the chest
  (the plate alone is the better 3 in mark; the elevation under it is too fine at that size).
- 001-05: **B**, the data plate: it carries the piece's own numbers and belongs with the sleeve manifest.
- 001-06: **A**. The brief calls it the quiet piece; one stamp on the chest is quieter than a seal plus an 11 in back.

Colourways (`brands/freeport/assets/routes/colourways.png`, both routes in both colours, print area cropped): red on a
black shirt is 3.0:1, a mark and not text (`brand/contrast.md`). On black, route A's 001-03 back form (6 pt mono,
hairline rules) dissolves; route B's form reads, because its type is large. The 001-05 chest hits (A stamp, B plate)
also go on black. So: if 001-03 keeps a black colourway, it takes route B on the back; 001-05 in black wants a larger
chest hit or heather only. Leo's call per colourway.
