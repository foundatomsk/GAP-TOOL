# Studio site: Gap Tool page copy (draft 01)

*10 December 2026. From the repository README and the sell sheet. Goes live only after the plug-in has been compiled
and run in Illustrator once. The price line is the Tooling line in CLAUDE.md.*

**The Gap Tool, in Illustrator.**

InDesign has a gap tool. Illustrator did not. This one sits in the toolbar, highlights the space between objects as
you hover, and lets you drag that space. The objects on either side resize or move to follow.

**One drag, four jobs.**
- Drag: the gap keeps its width and slides. One side grows, the other shrinks.
- Shift and drag: the same, for only the two objects nearest the cursor.
- Ctrl or Cmd and drag: the gap gets wider or narrower; both sides resize to make room.
- Alt or Opt and drag: the gap and every object on both sides move together. Nothing resizes.

Modifiers can change mid-drag. The width reads out in the document's units. One drag is one Undo step.

**Built like the InDesign one.** Clipping groups behave like image frames: the mask resizes, the picture inside is
never scaled. Strokes keep their weight. Guides, locked and hidden objects are ignored. Nothing shrinks below one
point; a gap closes to zero and never goes negative.

**Install.** Illustrator plug-ins are built for your Illustrator version. We hand over the source, a build guide and
a signed build for your version; a script with the same four operations ships alongside for anyone who cannot install
plug-ins.

**Tooling, from $900, quoted.** The Gap Tool is the worked example of a tooling job: a one-page brief, a prototype
within a week, the real thing with source, one round of changes after a month. Send the one task you do by hand most
often; we will tell you in a day whether a tool is worth building. [email]

## Notes
- `assets/gap-tool-demo.gif` (540 px wide, 6 s, from the studio's drawn reel) can sit under the first paragraph with the caption "A drawing of the tool, not a screen capture"; replace it with a real capture once the plug-in has run.
- "A signed build for your version" needs a Developer ID certificate on Leo's side (see `plugin/BUILDING.md`).
- The download itself is not on the page until the build exists; until then the page ends at the email.
