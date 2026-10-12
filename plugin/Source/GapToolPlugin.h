// GapToolPlugin.h - the Gap Tool plug-in class.
//
// Built on the Illustrator SDK's common Plugin framework
// (samplecode/common/Plugin.hpp). Registers one tool and one annotator.

#ifndef GAPTOOL_PLUGIN_H
#define GAPTOOL_PLUGIN_H

#include "IllustratorSDK.h"
#include "Plugin.hpp"
#include "GapToolSuites.h"
#include "GapGeometry.h"

#include <vector>

Plugin* AllocatePlugin(SPPluginRef pluginRef);
void FixupReload(Plugin* plugin);

class GapToolPlugin : public Plugin
{
public:
    explicit GapToolPlugin(SPPluginRef pluginRef);
    virtual ~GapToolPlugin();

    FIXUP_VTABLE_EX(GapToolPlugin, Plugin);

protected:
    virtual ASErr StartupPlugin(SPInterfaceMessage* message);
    virtual ASErr ShutdownPlugin(SPInterfaceMessage* message);

    virtual ASErr SelectTool(AIToolMessage* message);
    virtual ASErr DeselectTool(AIToolMessage* message);
    virtual ASErr TrackToolCursor(AIToolMessage* message);
    virtual ASErr ToolMouseDown(AIToolMessage* message);
    virtual ASErr ToolMouseDrag(AIToolMessage* message);
    virtual ASErr ToolMouseUp(AIToolMessage* message);

    virtual ASErr DrawAnnotator(AIAnnotatorMessage* message);
    virtual ASErr InvalAnnotator(AIAnnotatorMessage* message);

private:
    // One top-level object that can take part in a gap.
    struct Item {
        AIArtHandle art;        // the object itself
        AIArtHandle target;     // what gets transformed (the mask of a clipping group, else `art`)
        gaptool::Rect rect;     // bounds at mouse-down (or at the last scan)
        gaptool::Rect current;  // where the object currently is during a drag
    };

    ASErr AddTool(SPInterfaceMessage* message);
    ASErr AddAnnotator(SPInterfaceMessage* message);

    void ScanDocument();                                   // fills fItems with all visible, unlocked top-level art
    static bool MeasureArt(AIArtHandle art, AIArtHandle& target, gaptool::Rect& rect);
    std::vector<gaptool::Rect> Rects(bool current) const;

    gaptool::Mode ModeForModifiers(ai::uint32 modifiers) const;
    bool ShiftHeld(ai::uint32 modifiers) const;

    void ApplyTargets(const gaptool::Plan& plan, const std::vector<int>& involved);
    void TransformTo(Item& item, gaptool::Axis axis, double newS, double newE);

    gaptool::Rect CurrentGapRect() const;
    void InvalidateGapArea();
    void InvalidateArtRect(const gaptool::Rect& r, int padPixels);
    bool ArtToView(const gaptool::Rect& r, AIRect& out) const;
    ai::UnicodeString FormatLength(double points) const;
    void SetCursor(bool overGap);

    AIToolHandle fToolHandle;
    AIAnnotatorHandle fAnnotatorHandle;
    AIResourceManagerHandle fResourceManagerHandle;

    std::vector<Item> fItems;
    gaptool::Gap fGap;              // gap under the cursor (hover) or being dragged
    gaptool::Config fConfig;

    bool fDragging;
    AIRealPoint fDownPoint;
    double fAppliedDelta;           // delta of the last applied plan (for the label)
    bool fShift;                    // modifier state of the last applied plan
    gaptool::Mode fMode;
    gaptool::Rect fLastInval;       // last annotated area, so it can be cleared
    bool fHasLastInval;
};

#endif // GAPTOOL_PLUGIN_H
