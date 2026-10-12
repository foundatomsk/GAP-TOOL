# Gap Tool for Adobe Illustrator

InDesign has a **Gap Tool (U)** that lets you grab the empty space between objects and move or resize it, with the objects on either side resizing or moving to follow. Illustrator has nothing like it. This script brings the same four behaviours to Illustrator.

Illustrator scripts cannot add interactive tools to the canvas, so this version works numerically from a dialog: select the objects, pick the gap, type the amount, click **Apply**. The dialog stays open so you can keep adjusting, and it has its own **Undo**.

## Install

1. Download `GapTool.jsx`.
2. Either run it once via **File > Scripts > Other Script...**, or copy it into Illustrator's scripts folder so it appears under **File > Scripts**:
   - macOS: `/Applications/Adobe Illustrator <version>/Presets/<language>/Scripts/`
   - Windows: `C:\Program Files\Adobe\Adobe Illustrator <version>\Presets\<language>\Scripts\`
3. Restart Illustrator if you copied it into the scripts folder.

Works in Illustrator CS6 and later (it is plain ExtendScript, no plug-in or extension install needed). Tip: assign a keyboard shortcut to the script via **Edit > Keyboard Shortcuts > Menu Commands > File > Scripts** to get close to InDesign's `U` key.

## Use

1. Select two or more objects that have space between them (paths, groups, images, clipping groups, text frames).
2. Run the script. The dialog lists every gap it finds in the selection, horizontal (between left and right objects) and vertical (between objects above and below). A gap includes every object whose edge lines up along it, exactly like InDesign highlights the whole gap when you hover over it.
3. Pick the gap, pick the action, enter a value and click **Apply**.

### Actions and how they map to InDesign

| Illustrator Gap Tool action | InDesign Gap Tool | What happens |
|---|---|---|
| **Move gap** | plain drag | The gap keeps its width and slides. Objects on one side grow, objects on the other shrink. |
| **Resize gap** | Ctrl / Cmd + drag | The gap gets the width you type. Objects on both sides are resized to make room (choose which edge stays fixed). |
| **Move objects with gap** | Alt / Opt + drag | The gap and all objects on both sides move together. Nothing is resized. |
| **Resize gap by moving objects** | Ctrl+Alt / Cmd+Opt + drag | The gap gets the width you type by moving the objects apart or together. |
| **Only the two nearest objects** checkbox | Shift + drag | Applies the action to a single pair instead of every object aligned along the gap. |

For **Move** actions, positive values move right (horizontal gaps) or down (vertical gaps); negative values move the other way.

For **Resize** actions, **Keep fixed** chooses the anchor: the centre of the gap (default), its start edge (left / top) or its end edge (right / bottom).

### Options

- **Bounds**: measure gaps from geometric bounds (Illustrator's default) or from visible bounds, which include strokes. Either way strokes are never scaled.
- **Resize only the mask of clipping groups**: on by default. A clipping group is treated like an InDesign frame: its mask is resized (cropping the content) and the content inside is left alone. Turn it off to scale the whole group.
- **Area text frames** are reflowed, not scaled: the frame's path is resized and the type stays the same size.
- Objects are never resized below 1 pt. If an action would do that, it is scaled back and the status line tells you.
- **Undo** reverts the last Apply without closing the dialog. Illustrator's own Edit > Undo also works after you close it.

## Development

The geometry and the apply pipeline are covered by a Node test suite that runs the script against mock Illustrator objects (strokes, clipping groups, area text):

```
npm test
```

The script exposes its core functions on `$.global.GapToolCore` when `$.global.GAP_TOOL_TEST` is set, which is what the harness uses. In Illustrator itself the script just runs the dialog.

## Limitations

- Numeric rather than drag-based. Scripting cannot create canvas tools in Illustrator.
- Gap detection uses the bounding boxes of the selected objects, so rotated or irregular shapes are treated by their bounding box, just as InDesign does.
- Point text cannot be resized without scaling the type, so it is scaled like any other object. Use area text if you want reflow.
