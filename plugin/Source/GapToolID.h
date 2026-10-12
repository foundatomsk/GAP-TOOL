// GapToolID.h - names and resource IDs shared by code and resource files.

#ifndef GAPTOOL_ID_H
#define GAPTOOL_ID_H

#define kGapToolPluginName          "GapTool"
#define kGapToolName                "Gap Tool"          // internal tool name (unique)
#define kGapToolTitle               "Gap Tool"          // shown in the toolbar / All Tools drawer
#define kGapToolTooltip             "Gap Tool: drag the space between objects. Shift: nearest pair only. Ctrl/Cmd: resize gap. Alt/Opt: move objects."

// Toolbar icons (SVG, light and dark UI themes). On macOS the files live in the
// plug-in bundle's Resources folder named "<id>.svg"; on Windows they are SVG
// resources in GapTool.rc with these IDs.
#define kGapToolIconResourceID      19101
#define kGapToolIconDarkResourceID  19102

// Cursors (PNG). Same packaging rules as the icons, "<id>.png".
#define kGapToolCursorID            19111   // over a gap
#define kGapToolNoGapCursorID       19112   // not over a gap

// Annotation colours (0..65535 per channel)
#define kGapHighlightR              0x1A1A
#define kGapHighlightG              0x7F7F
#define kGapHighlightB              0xFFFF

#endif // GAPTOOL_ID_H
