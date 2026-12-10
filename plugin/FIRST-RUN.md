# First run inside Illustrator: the checklist

The geometry is unit-tested; the plug-in has not yet been compiled against a real SDK or run inside Illustrator
(see the Status section of the README). The first time it builds and loads, run this list in order, in one new
document, and note the result of each line. A line that fails points at one place in the source, named in the
last column. Stop at the first crash; everything after a crash is unknown.

Set-up: a new Letter document in points. Draw four 100 x 100 pt rectangles in a row with 40 pt between them,
then a second row of four below with a 60 pt row gap. Select the Gap Tool from the All Tools drawer.

## Load and hover

| # | Do | Expect | If not, look in |
|---|---|---|---|
| 1 | Launch Illustrator with `GapTool.aip` in `Plug-ins` | No alert; the tool appears in the All Tools drawer with its icon | `Resources/` PiPL, `GapToolPlugin.cpp` StartupPlugin, `AIAddToolData` fields (BUILDING.md) |
| 2 | Hover between rectangles 1 and 2 | The column gap highlights from the top of the row to the bottom, with "40 pt" drawn near the cursor; the cursor shows the gap-tool cursor | `TrackToolCursor`, the annotator (`DrawAnnotation`), `SetCursor` |
| 3 | Hover between the two rows | The row gap highlights across all four columns, "60 pt" | `findGapAt` with `AxisY`, alignTol |
| 4 | Hover over a rectangle, then over empty canvas far from any object | No highlight; the no-gap cursor | `SetCursor(false)`; invalidation of the last highlight |
| 5 | Hover at the crossing of the 40 pt column gap and the 60 pt row gap | The column gap (the narrower) is picked | `findGapAt` tie-break |
| 6 | Change ruler units to millimetres (Document Setup) and hover again | The readout changes to "14.1 mm" | `GetDocumentRulerUnits` switch |

## The four drags

Each drag starts between rectangles 2 and 3 in the top row and moves 20 pt to the right.

| # | Modifier | Expect | If not, look in |
|---|---|---|---|
| 7 | none | The gap keeps 40 pt and slides right: rectangle 2 (and rectangle 6 below it, aligned) grows 20 pt wide; rectangles 3 and 7 shrink 20 pt. Rectangles 1, 4, 5, 8 untouched | `planDrag` MoveGap, `Rects()` alignment set |
| 8 | Shift | Same, but only rectangles 2 and 3 change; 6 and 7 stay | nearest-pair selection under Shift |
| 9 | Ctrl / Cmd | The gap widens to 60 pt: rectangles 2 and 6 shrink from the right, 3 and 7 shrink from the left, by 10 pt each | ResizeGap split |
| 10 | Alt / Opt | Rectangles 2, 3, 6, 7 all move right 20 pt; nothing resizes; the gap stays 40 pt | MoveObjects |
| 11 | Ctrl+Alt / Cmd+Opt | Rectangles 2 and 6 move left 10 pt, 3 and 7 move right 10 pt; the gap is 60 pt; sizes unchanged | ResizeMove |
| 12 | Start with no modifier, press Alt halfway, release it before mouse-up | The objects re-target live during the drag; the final state is the no-modifier result | `TrackToolDrag` re-planning on modifier change |
| 13 | Drop the mouse where it started | No change to any object (Escape does not cancel a drag in this build; note it as a to-do if a tester expects it) | zero-delta identity, `ToolMouseUp` |

## Undo, limits, and the InDesign details

| # | Do | Expect | If not, look in |
|---|---|---|---|
| 14 | Edit > Undo after drag 7 | One undo restores all four changed rectangles; the menu reads "Undo Gap Tool" | `SetUndoTextUS`, one undo group per drag |
| 15 | Drag the gap 200 pt to the right with no modifier | Rectangle 3 stops at 1 pt wide and the drag stops moving; nothing goes negative or flips | `Config.minSize` clamp in `planDrag` |
| 16 | Ctrl-drag the gap closed | The gap reaches 0 pt and stops; objects touch, never overlap | gap-never-negative clamp |
| 17 | Give rectangle 2 a 10 pt stroke, then drag 7 again | The stroke stays 10 pt; the geometric bounds match the Transform panel width | `kScaleLines` left out of the transform flags; `GetArtTransformBounds` flags |
| 18 | Place an image inside a clipping mask the size of rectangle 2, then drag 7 | The mask widens; the image inside is not stretched (it is cropped or reveals more) | clipping-group branch in `applyPlan` |
| 19 | Lock rectangle 3 (Object > Lock) and hover the 2–3 gap | The gap now runs from rectangle 2 to the next unlocked object, or no gap | `Rects()` skips locked, hidden, guides, locked and hidden layers |
| 20 | Make rectangle 3 a guide (View > Guides > Make Guides) and hover | Same as 19 | same |
| 21 | Group rectangles 3 and 4 and hover between 2 and the group | The group is one object; the gap is between 2 and the group's bounds | top-level-only scan (BUILDING.md, known limitations) |
| 22 | Point text instead of rectangle 3, no modifier drag | The text scales horizontally (known limitation, by design); Alt-drag moves it instead | known limitations; decide whether to exclude text in a later build |
| 23 | Open a second window of the same document (Window > New Window), hover in the first | Highlight draws in the window that has the cursor; the other window does not show a stale highlight after the drag | single-view invalidation (known limitation) |
| 24 | A document with 5,000 top-level rectangles (Object > Transform > Transform Each on a grid), hover | Highlight follows the cursor without visible lag | per-move rescan (known limitation); if it lags, cache the scan per document change |

## Quit

| # | Do | Expect | If not, look in |
|---|---|---|---|
| 25 | Switch to the Selection tool, then back, then quit Illustrator | No crash on tool deselect or on shutdown | `DeselectTool`, `ShutdownPlugin`, `DisposeCursorResourceMgr` |

## Record

Copy this table into `plugin/REVIEW-<date>.md` with a pass / fail / note column, the Illustrator version, the OS,
and the SDK version. A fail on lines 1 to 6 blocks the sell sheet and the site page (`agency/marketing/site/gap-tool.md`
says the page goes live only after the plug-in has run); a fail on 7 to 25 is a bug to fix before a signed build.
