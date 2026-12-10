# Cutting a Gap Tool release

Nothing has been released yet. This is the order of work for the first one and every one after.

1. **Checks green.** `sh check.sh` at the repository root (script tests, syntax check against the SDK stubs,
   geometry tests, Studio HQ checks).
2. **Real build on both platforms.** Follow `BUILDING.md` with the SDK matching the Illustrator release you are
   releasing for. A plug-in built for one major Illustrator version does not load in another, so a release names
   the Illustrator version it was built against.
3. **First-run checklist.** Run every line of `FIRST-RUN.md` on that build and keep the filled table in the
   release notes. A failed line is a fix, not a note, unless it is in the "Known limitations" list in `BUILDING.md`.
4. **Version.** Bump the two resource files together (`Resources/mac/GapTool.r` `Version { major, minor }`,
   `Resources/win/GapTool.rc` FILEVERSION and PRODUCTVERSION and their string values). Move the `Unreleased`
   section of `CHANGELOG.md` under the new version with the date.
5. **Tag.** `git tag plugin-v<major>.<minor>.<patch>` on the commit that carries the bump; push the tag.
6. **Package.** One zip per platform: `GapTool-<version>-<Illustrator version>-mac.zip` and `-win.zip`, each
   holding `GapTool.aip`, `README.md`, `FIRST-RUN.md` and `CHANGELOG.md`. The zip is what a user downloads; the
   repository README says a universal binary does not exist, and that stays true.
7. **Release notes.** The changelog section, the Illustrator version built against, the filled first-run table,
   and the known limitations. No build logs, no SDK files (the SDK's licence does not allow redistributing them).

Not in this list on purpose: code signing and notarisation on macOS, and any Windows signing. Decide when the first
build exists and someone outside the studio wants it; an unsigned `.aip` loads on a machine where the user allows it.
