# Building the Gap Tool plug-in

The Gap Tool is a native Illustrator plug-in (`GapTool.aip`) written in C++ against the Adobe Illustrator SDK. Illustrator loads it at start-up and the tool appears in the toolbar like any built-in tool.

## What you need

| | macOS | Windows |
|---|---|---|
| Compiler | Xcode 14 or newer | Visual Studio 2019/2022 with the C++ desktop workload |
| SDK | [Adobe Illustrator SDK](https://developer.adobe.com/illustrator/) for your Illustrator version (free, needs an Adobe ID) | same |
| Build driver | CMake 3.20+ (`brew install cmake`), or the SDK's Xcode sample project | CMake 3.20+, or the SDK's Visual Studio sample project |

Match the SDK to the Illustrator release you run. Illustrator refuses plug-ins built against a different major version.

## Option A: CMake (recommended)

```sh
# from the repository root
cmake -S plugin -B build -G Xcode -DILLUSTRATOR_SDK=/path/to/illustrator_sdk   # macOS
cmake -S plugin -B build -G "Visual Studio 17 2022" -A x64 -DILLUSTRATOR_SDK=C:\path\to\illustrator_sdk   # Windows
cmake --build build --config Release
```

The result is `build/Release/GapTool.aip`. On macOS it is a bundle containing the binary, the Rez-compiled PiPL, the SVG tool icons and the PNG cursors. On Windows it is a single `.aip` file with the resources compiled in.

`ILLUSTRATOR_SDK` must point at the SDK root, the folder that contains `illustratorapi/` and `samplecode/`.

## Option B: reuse the SDK's Tutorial sample project

If the CMake build does not match the layout of your SDK version (Adobe moves things around between releases), the Tutorial sample project already has every packaging detail right for that version. Do this:

1. Copy `samplecode/Tutorial` to `samplecode/GapTool`.
2. Delete the Tutorial source files and add everything from `plugin/Source/`.
3. Keep the sample's `Main.cpp`, `Plugin.cpp`, `Suites.cpp` and friends from `samplecode/common` in the project. The Gap Tool is built on that framework.
4. Replace the sample's `.r` (macOS) or `.rc` (Windows) with `plugin/Resources/mac/GapTool.r` or `plugin/Resources/win/GapTool.rc`, or edit the sample's file so the plug-in is named `GapTool` and the icon and cursor entries from ours are included.
5. Add the SVG icons and PNG cursors to the project. On macOS they go in the bundle's `Resources` folder named by ID (`19101.svg`, `19102.svg`, `19111.png`, `19112.png`). On Windows they are referenced from the `.rc`.
6. Build.

## Installing

Copy `GapTool.aip` into Illustrator's plug-ins folder and restart Illustrator:

- macOS: `/Applications/Adobe Illustrator <version>/Plug-ins/`
- Windows: `C:\Program Files\Adobe\Adobe Illustrator <version>\Plug-ins\`

Then open **Window > Toolbars > Advanced**, or click the **Edit Toolbar** button (the three dots at the bottom of the toolbar) and drag **Gap Tool** from the All Tools drawer into the toolbar. Assign a shortcut under **Edit > Keyboard Shortcuts > Tools** if you want InDesign's `U`.

### macOS code signing

Current Illustrator releases on macOS only load plug-ins signed with a Developer ID certificate (hardened runtime, and notarized for distribution). For your own machine:

```sh
codesign --force --deep --options runtime --sign "Developer ID Application: Your Name (TEAMID)" build/Release/GapTool.aip
```

For a plug-in you hand to other people, notarize it as well (`xcrun notarytool submit`).

## Verifying without Illustrator

The geometry core is SDK-free and unit-tested:

```sh
cmake -S plugin -B build-tests -DGAPTOOL_BUILD_PLUGIN=OFF
cmake --build build-tests && ctest --test-dir build-tests
```

The plug-in sources can be syntax-checked against stub SDK headers (catches errors in our code, not SDK mismatches):

```sh
sh plugin/tests/check-plugin-syntax.sh
```

## Known limitations (by design, for the first build)

- Objects are resized with a one-axis scale. Paths, groups and the masks of clipping groups come out exact, which is the InDesign behaviour. Point text, area text, placed images and rasters are scaled too (Illustrator has no frame-versus-content split), so a resize mode stretches them; use Alt/Opt (move) for those, or put the image in a clipping group so only the mask resizes.
- Strokes are never scaled (`kScaleLines` is left out), so a resized object keeps its stroke weight and the geometric bounds match the target exactly.
- Only top-level objects on visible, unlocked layers take part. Objects inside groups do not (the group is the object), and guides, hidden and locked objects are skipped.
- The document is re-scanned on every cursor move while the tool is active. Fine for ordinary files; a document with tens of thousands of top-level objects will feel it.
- One document view: the hover highlight is invalidated in the current view only. The annotator draws in whichever view asks.

## If the SDK build fails

The SDK's API is stable but headers and constants occasionally get renamed between releases. The places most likely to need a one-line adjustment are listed here with what to look for in the SDK headers:

- `AIAddToolData` fields (`AITool.h`): `normalIconResID`, `darkIconResID`, `iconType`. Older SDKs use PNG icons (`ai::IconType::kPNG`, with 24x24 and 48x48 PNGs).
- `kToolWantsToTrackCursorOption` (`AITool.h`).
- `aiEventModifiers_*` names (`AIEvent.h` / `AITypes.h`).
- A linker error about a duplicate symbol such as `sAIUser` or `sAIMdMemory` means the SDK's common framework already defines that suite pointer in your SDK version: delete that line from both `GapToolSuites.cpp` and `GapToolSuites.h` and keep the framework's.
- `AIAnnotatorDrawerSuite` function names (`AIAnnotatorDrawer.h`): `SetColor`, `SetOpacity`, `SetLineWidth`, `SetFontSize`, `DrawRect`, `DrawText`.
- `GetArtTransformBounds` flags (`AIArt.h`): `kNoStrokeBounds`, `kNoExtendedBounds`, `kExcludeGuideBounds`.
- `AIUserSuite::CreateCursorResourceMgr` / `SetCursor` (`AIUser.h`).
- The suite import table in `Source/GapToolSuites.cpp`: if the common framework reports a missing suite global at link time, add that suite to the table the same way as the others.
