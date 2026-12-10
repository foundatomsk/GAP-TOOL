# Design critique: the whole set, 10 December 2026

Leo's note: "I think they need to be improved." This is the written read before any change. Every rendered output
was contact-sheeted and read at full size and at phone size (a 1080 post shown at about 360 px wide). Sources are
named so each point can be checked against the file.

## The one problem that runs through everything

**Content sits in the top half and the bottom half is empty.** Almost every feed post and story sets a label, a
headline, a body and sometimes a figure in a stack from the top margin down, then stops. On the studio posts the
text ends between 45% and 60% of the frame height; the next thing is the red rule at 85%. On the Freeport Bonded,
Cleared and Manifest covers the headline and a two-line lede end at about 25% and the stamp floats alone at the
bottom right. In a three-column grid this reads as unfinished: twelve tiles in a row with their weight at the top
edge, and a band of blank paper across the middle of the profile. It is the single biggest lift available, because
it touches 44 studio slides, 39 Freeport slides and 15 stories with one change per generator.

## Studio feed posts (`tools/studio_posts.py`, `brand/post-template.html`)

- **Composition.** Top-stacked, as above. The template's own sample uses `justify-content: space-between`; the
  generator dropped it, so posts with little copy collapse upward. Example: `2027-01-13-teach-one-typeface.png` ends
  at y = 770 of 1350.
- **Type scale.** The hook is 92 px (76 px on long hooks). At phone size that is about 30 px, which holds, but with
  half the frame empty it could be larger. Body copy is 32 px Georgia and list copy 34 px; at phone size that is
  about 11 px, the smallest readable size, and the body is the part carrying the idea. Captions inside figures (20 px
  mono) vanish at phone size.
- **Hierarchy.** Hook, list and body are close in weight; the red numerals in lists are the strongest thing after
  the hook and pull the eye before the sentence they number.
- **Colour.** One accent per layout is kept. The pillar label is 22 px muted on paper, 4.0:1, the one known breach of
  `brand/contrast.md`; it is still unfixed.
- **Figures.** Offer cards (`offer-launch-kit`, `offer-brand-sprint`, `offer-deck`, `offer-tooling`) are a small box
  in a big frame; the price, the thing the post is for, is 56 px. Grey placeholder wells (`teach-bio-one-sentence`,
  `teach-alt-text-sentence`) look unfinished rather than illustrative.
- **Consistency.** Reel covers (1080 x 1920) use the same stack and so are emptier still; their safe-zone padding
  pushes everything into the upper middle and leaves a 700 px gap.

## Freeport feed posts (`tools/freeport_posts.py`)

- **Declarations** are the strongest set in the repository: form table, object name, figure, stamp. Two faults: the
  figure well is a fixed height, so the space under it varies from 60 to 280 px depending on the copy, and the
  NOT YET CLEARED stamp sits in that leftover space instead of on the form. A stamp belongs on the paper it clears.
- **Bonded, Cleared and Manifest covers** (slide 1 of each carousel, the tile people see): a 150 px headline, a
  lede, then about 800 px of nothing. The carousel's own slides 2 and 3 already hold the crops; the cover shows none
  of it. This is the weakest tile in the Freeport grid.
- **Figures.** The THANK YOU column text is clipped at the top of each column (`declaration-thank-you*.png`); the
  lashing-strap caption runs past both edges of its well (`declaration-lashing-strap.png`).
- **Stamp device.** Drawn well (double rule, three lines, tilt) and used consistently. It is too clean for a rubber
  stamp at large sizes, but print files must stay clean for the screen; leave it.
- **Footers** are 19 px mono muted: decoration at phone size, which is acceptable for a sign-off line.

## Freeport mockups and store images (`tools/freeport_artwork.py`)

- **Realism is the weak point.** The garments are flat single-colour silhouettes with a 2 px outline: no collar, no
  rib, no hem or sleeve stitching, no fold, no shadow. The hoodie is the tee path with a dark lozenge for a hood: no
  pocket, no cords, no cuffs. The ink sits on top of the cloth as a sticker would. These images are reused in the
  Cleared carousel, the drop-day story, the store product images (2000 px), the lookbook, the press kit and the line
  sheet, so the mockup is the most reused drawing in the set.
- **Scale.** The 001-04 back stud grid fills the whole back (11 in): the circles read as polka dots. The spec allows
  back pieces up to 12 x 14 in, so it is legal, but at 50 px per inch on a 20 in body it looks bigger than it will.
- **The stud mark** is eight flat discs in a frame. A stud seen from above is a disc with a lip; a knocked-out ring
  (paper between the top and the lip) makes it an object, not a polka dot, and suits the puff print.
- **001-01b house stack** (the only stack variant allowed to move): the coordinates line runs into the BONDED stamp,
  the PORT OF ENTRY bar cuts the stud card, and the DECLARED word is clipped by the stud plate. A heap should overlap
  on purpose, with each mark still readable; this one overlaps by accident. It is drawn in black, which the generator
  calls the stack variant's ink; house code 03 says one ink per drop (001 is red). Flagged, not changed: Leo's call.
- **Previews** render at 96 px per inch, so small pieces (the 3 in chest hits, labels, stickers) preview at 120 to
  300 px wide and look soft when placed in decks and posts.

## Freeport stories (`tools/freeport_stories.py`)

- Same top stack, with the content ending above the middle. TOMORROW at 150 px runs to the right edge of the frame
  (`04-tomorrow.png`). The sticker box and the stamp are fine; the big stamp should sit lower where the eye lands.

## Packaging and pop-up kit (`tools/freeport_packaging.py`, `tools/freeport_popup.py`)

- **Previews are 120 to 340 px** (96 px per inch on 1.25 to 3.5 in pieces). The size stickers look blurred and the
  hang tags cannot be read in the contact sheet. The print SVGs are fine; the PNGs undersell them.
- Hang tag 001-05: "001-05 Manifest long sleeve" overflows its cell.
- Visitor card, ledger page and desk sign are clear and in the house forms. No change needed beyond preview size.

## Studio stories and profile (`tools/studio_stories.py`, `tools/studio_profile.py`)

- Stories: the top-stack problem again, with body at 26 px on a 1920 frame. Highlights and avatar are clean.

## Decks, line sheets, lookbook, press kit, guide

- They inherit the mockups and the stamp; their layouts are orderly and were not the complaint. They improve with
  the mockups and need regenerating after them. Not otherwise touched in this pass.

## Ranked fixes (by how much of the set each one lifts)

1. **Composition of the post frame**: distribute the content over the full frame (studio and Freeport generators,
   stories). Lifts about 100 slides and both grids. Two routes, because it is taste: A anchors the content to the
   foot rule (hook at the top, the rest set from the bottom up); B scales the hook and the figure up to fill the
   frame from the top.
2. **Garment mockups**: collar and rib, stitching, folds, shadow, a real hoodie, ink that sits in the cloth. Lifts
   seven mockups, seven store images and every deck, post and story that reuses them.
3. **Freeport carousel covers**: put the thing on the cover. Two routes: a crop window under the headline, or the
   stamp set large as the cover.
4. **Declarations**: the figure fills the frame to the stamp, the stamp lands on the figure's corner; fix the clipped
   THANK YOU and the overflowing strap caption.
5. **Preview resolution**: 300 px per inch previews for print pieces so decks, posts and contact sheets show them
   sharp. Cheap; lifts packaging, pop-up, labels.
6. **The stud mark**: a stud with a lip. Small drawing change, shows on the tee, the posts, the swing tag.
7. **001-01b house stack**: re-heap so every mark reads.
8. Smaller: hang tag overflow, TOMORROW overflow, contrast fix on the studio pillar label (ink at 22 px, the option
   in `brand/contrast.md` that needs no layout change).

## Added during the pass: the garments themselves (Leo, 10 Dec: "redesign the clothing")

- **The mockups were at the wrong scale and on the wrong side.** The tee body is 480 px wide and the mockups said 50 px
  per inch, so every print showed at about twice its real size (a 3 in hit read as 6 in on the body). Left chest and
  left sleeve were drawn on the viewer's left; they are the wearer's left, the viewer's right. Both are fixed for every
  mockup and store image (24 px per inch, placed by inches from the centre line and the shoulder). The prints now look
  as small as they will be, which is the honest basis for a yes per piece.
- **Route B for each piece** is drawn beside route A (`brands/freeport/print/route-b/`, board in
  `brands/freeport/assets/routes/garments-a-vs-b.png`); the preference per piece is in `brand/samples/routes/README.md`.
