# Posters

Isometric poster studies for the studio, December 2026. Posters, not diagrams:
the scene runs to the edges, the title is big and sits on the image, each sheet
is a colour field (ink, paper, field or accent), the small print is one line at
the foot. The shared sheet is `tools/hitai_sheet.py`; `--notes` on any tool
brings back the callouts and legends as a working version. Every one is a draft:
not a brand asset, nothing printed or posted until Leo says so. Each folder
holds the HTML source, a 1080 x 1440 PNG, a 6-second 1080 x 1920 MP4 and its
cover frame; the tool that makes it is named in the table and documented in
`tools/README.md`. `contact-sheet.png` shows all ten renders on one page and
`series.mp4` runs the eight motion pieces back to back (48 s).

| # | Folder | What | Palette | Tool |
|---|---|---|---|---|
| 01 | `hitai-fest/` | the festival grid: five blocks on a slab, the name extruded off the tower, shapes on the tops, the numeral | study (green, blue, pink, yellow, grey) and `-studio` variant | `tools/hitai_poster.py` |
| 02 | `hitai-blocks/` | HITAI as stacked cubes on a paper slab, STUDIO as flat tiles | study and `-studio` variant | `tools/hitai_blocks.py` |
| 03 | `hitai-popup/` | a pop-up, in parts: exploded kit (the deck's pop-up job) | studio | `tools/hitai_popup.py` |
| 04 | `hitai-city/` | New York, block by block: the red blocks spell the name from above | studio | `tools/hitai_city.py` |
| 05 | `hitai-capsule/` | a capsule, held together: flat lay with the set, a sample placement spec, one ink | studio | `tools/hitai_capsule.py` |
| 06 | `hitai-drop/` | a drop graphic, one ink: the print table, the screen above the tee, the pull | studio | `tools/hitai_drop.py` |
| 07 | `hitai-room/` | the studio, cut open: a room cutaway with the six studies on its wall | studio | `tools/hitai_room.py` |
| 08 | `hitai-gap/` | one drag, equal gaps: an artboard before and after the Gap Tool, the four behaviours called out | studio | `tools/hitai_gap.py` |

Where they came from: Leo sent a festival book cover (bold stacked type on
flat colour blocks) and asked for a Hitai poster and motion piece in that
spirit, isometric. 01 is that brief; 02 to 08 came from a search for
isometric references (block-built type, scaffold-rail pop-ups, exploded
editorial cutaways, block-by-block city maps, mailer-box flat lays, screen-print tables, room cutaways). Nothing
is traced or copied; every scene is drawn from the shared helpers in
`hitai_poster.py` (iso projection, boxes with shaded faces, text on faces,
spheres, callouts).

Copy is the capabilities deck's own wording (experiential design and clothing
graphics for independent brands; drop graphics, capsules, pop-ups; layout,
fixtures, signage, one thing to do; a set that holds together plus launch
graphics; one to three print-ready graphics with placement and colour specs). The placement spec on 05 and the mark and mesh count on 06 are marked SAMPLE. No founding year, no
client, no price appears anywhere.

## For Leo

1. **Palette.** 01 and 02 exist in both palettes. The studio palette makes the
   five a series; the study palette is closer to the cover that started this.
   We prefer the studio palette for anything that carries the studio's name.
2. **Which to carry.** Our order: 04 (one idea, reads in a second), then the
   three job posters 03, 05 and 06 as a set (they sell the deck's three jobs in
   one system), then 07 as the studio's own portrait, 08 as the tooling
   example from the deck, then 01 and 02.
3. **The name.** Every poster says Hitai Studio because the deck does. If the
   public name is High Tide Studios, the word changes in one constant per tool
   and everything re-renders.
4. **Motion.** The eight reels are 6 s each and cut together in `series.mp4`.
   Two queue drafts already wait on Leo: a five-slide carousel of 03 to 07 on
   29 Mar 2027 and the 04 reel on 31 Mar 2027 (`marketing/instagram/queue/`);
   both stay drafts until the name and palette are settled.
