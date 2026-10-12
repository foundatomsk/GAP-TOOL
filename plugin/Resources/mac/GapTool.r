/*
 * GapTool.r - macOS plug-in property list (PiPL).
 *
 * Mirrors samplecode/Tutorial/Resources/Tutorial.r from the Illustrator SDK.
 * If your SDK version's sample differs (resource names, code entries for
 * Intel vs Apple silicon), copy that file and change only the Name.
 */

#include "PiPL.r"

resource 'PiPL' (16000, "GapTool", purgeable)
{
    {
        Kind { AIPlugin },
        Name { "GapTool" },
        Version { 1, 0 },
        CodeMacIntel64 { "PluginMain" },
        CodeMacARM64 { "PluginMain" }
    }
};
