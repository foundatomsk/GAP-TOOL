# Gap Tool for Adobe Illustrator

InDesign's **Gap Tool (U)** as a native Illustrator tool. It sits in the toolbar, highlights the space between objects as you hover, and lets you drag that space around. The objects on either side resize or move to follow, exactly as they do in InDesign.

```
┌──────┐      ┌──────┐          ┌─────────┐   ┌───┐
│      │ ←──→ │      │   drag   │         │   │   │
│      │      │      │  ─────►  │         │   │   │
└──────┘      └──────┘          └─────────┘   └───┘
         gap                              gap
```

## How it works

Select the Gap Tool and move over the empty space between two objects. The gap lights up across every object whose edges line up along it, with its width shown in the document's units. Then drag:

| Drag | What happens |
|---|---|
| **Drag** | The gap keeps its width and slides. Objects on one side grow, objects on the other shrink. |
| **Shift + drag** | Same, but only for the two objects nearest the cursor instead of everything aligned along the gap. |
| **Ctrl / Cmd + drag** | The gap gets wider or narrower. Objects on both sides are resized to make room. |
| **Alt / Opt + drag** | The gap and all objects on both sides move together. Nothing is resized. |
| **Ctrl+Alt / Cmd+Opt + drag** | The gap gets wider or narrower by moving the objects apart or together. |

Modifiers can be pressed or released during the drag; the objects re-target live. One drag is one Undo step.

Details that mirror InDesign frames:

- **Clipping groups** are treated like image frames. The mask is resized (cropping the content) and the content inside is not scaled.
- **Strokes** keep their weight. Objects are resized from geometric bounds, matching the Transform panel.
- **Guides**, locked and hidden objects, and objects on locked or hidden layers are ignored.
- Objects are never resized below 1 pt, and a gap can close to 0 but never go negative.
- At a crossing of a row gap and a column gap, the narrower of the two is picked.

## Install

Illustrator plug-ins must be built for your Illustrator version, so there is no universal binary to download. Building takes a few minutes with the free Adobe Illustrator SDK and Xcode or Visual Studio. See **[plugin/BUILDING.md](plugin/BUILDING.md)** for the step-by-step guide, then copy `GapTool.aip` into Illustrator's `Plug-ins` folder and drag the tool into your toolbar from the All Tools drawer.

## Repository layout

```
plugin/
  Source/GapGeometry.h        gap detection and drag maths (no SDK dependency, unit-tested)
  Source/GapToolPlugin.*      the Illustrator plug-in: tool, annotator, mouse handling
  Source/GapToolSuites.*      SDK suites the plug-in uses
  Source/GapToolID.h          names and resource IDs
  Resources/                  PiPL (mac/win), Info.plist, toolbar icons, cursors
  tests/                      C++ unit tests, stub-SDK syntax check
  CMakeLists.txt
  BUILDING.md
  FIRST-RUN.md                the checklist for the first run inside Illustrator
script/
  GapTool.jsx                 fallback: the same four operations as a numeric dialog (no build needed)
  tests/run-tests.js
check.sh                      every fast check in one run (CI: .github/workflows/check.yml)
```

## Tests

```sh
sh check.sh            # everything below, plus the agency's checks; CI runs the same script
sh check.sh plugin     # one group: plugin | script | agency
```

```sh
cmake -S plugin -B build-tests -DGAPTOOL_BUILD_PLUGIN=OFF && cmake --build build-tests && ctest --test-dir build-tests
sh plugin/tests/check-plugin-syntax.sh
npm test        # the script's tests
```

## Status

The geometry and drag behaviour are covered by unit tests, including a randomised property test (hundreds of row-and-column layouts, thousands of drags: gaps are clear space, objects never shrink below the minimum, gaps never go negative, untouched objects stay put). The plug-in itself was written against the Illustrator SDK's documented API and the SDK sample conventions but has not yet been compiled against a real SDK or run inside Illustrator. If your build hits a renamed SDK symbol, `plugin/BUILDING.md` lists the handful of places to look. The first time it loads, run the 25-line checklist in `plugin/FIRST-RUN.md`. What has landed and what has not is in `CHANGELOG.md`; cutting a build is `plugin/RELEASING.md`.

## Fallback: the script

If you cannot build a plug-in, `script/GapTool.jsx` offers the same four operations from a dialog (File > Scripts > Other Script). It is numeric rather than drag-based, since scripting cannot add canvas tools to Illustrator.

## Also in this repository: Studio HQ

`agency/` is the operating structure for an AI-run design agency (standing brief, goals,
clients, pipeline, Instagram queue, store catalog, skills, agents, routines, tools). It is
self-contained and meant to move to its own repository. Start at `agency/START-HERE.md` (for a person) or `agency/README.md` (the map).
