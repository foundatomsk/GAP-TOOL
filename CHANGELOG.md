# Changelog

All notable changes to the Gap Tool. Dates are when the work landed on the branch; nothing below has
shipped to a user yet. Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Plug-in (`plugin/`, GapTool.aip)
- Native Illustrator tool: hover highlights the gap between aligned objects with its width in document units;
  drag slides the gap, Shift limits it to the nearest two objects, Ctrl/Cmd resizes the gap, Alt/Opt moves gap and
  objects together, Ctrl+Alt resizes by moving the objects; modifiers can change mid-drag.
- Narrower gap wins where a row gap and a column gap cross; minimum object size 1 pt; one drag is one Undo step.
- Header-only geometry (`Source/GapGeometry.h`) with unit tests and a randomised property test (`ctest`).
- Syntax check against SDK stubs (`plugin/tests/check-plugin-syntax.sh`) so CI catches API drift without the SDK.
- Not yet: compiled against a real Adobe Illustrator SDK or run inside Illustrator (`plugin/FIRST-RUN.md` is the
  first-load checklist); Escape does not cancel a drag; text and images scale rather than reframe; top-level objects
  only; rescan on every mouse move (see "Known limitations" in `plugin/BUILDING.md`).

### Script (`script/GapTool.jsx`)
- ExtendScript fallback with the same four modes, run from File > Scripts; tests in `script/tests/`.

### Repository
- `check.sh` runs the script tests, the plug-in syntax check and geometry tests, and the Studio HQ checks; GitHub
  Actions runs the same on every push.

## Versions

The plug-in's resources carry version 1.0 (`plugin/Resources/mac/GapTool.r`, `plugin/Resources/win/GapTool.rc`).
1.0.0 is cut when the first-run checklist passes on a real Illustrator; see `plugin/RELEASING.md`.
