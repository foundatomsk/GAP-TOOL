// GapToolPlugin.cpp - InDesign's Gap Tool for Adobe Illustrator.
//
// Hover the space between objects and the gap is highlighted across every
// object aligned along it. Drag to move the gap (the neighbours resize to
// follow). Modifiers mirror InDesign:
//   Shift          only the two nearest objects
//   Ctrl / Cmd     resize the gap instead of moving it
//   Alt / Opt      move the objects instead of resizing them
//   Ctrl+Alt       resize the gap by moving the objects
//
// All geometry lives in GapGeometry.h (SDK-free, unit-tested). This file is
// the glue to Illustrator: collecting art, transforming it, drawing the
// annotation and reacting to the tool messages.

#include "GapToolPlugin.h"
#include "GapToolID.h"

#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstring>

using gaptool::Rect;
using gaptool::Axis;
using gaptool::AxisX;
using gaptool::AxisY;

// ---------------------------------------------------------------- framework

Plugin* AllocatePlugin(SPPluginRef pluginRef)
{
    return new GapToolPlugin(pluginRef);
}

void FixupReload(Plugin* plugin)
{
    GapToolPlugin::FixupVTable((GapToolPlugin*) plugin);
}

GapToolPlugin::GapToolPlugin(SPPluginRef pluginRef)
    : Plugin(pluginRef),
      fToolHandle(nullptr),
      fAnnotatorHandle(nullptr),
      fResourceManagerHandle(nullptr),
      fDragging(false),
      fShift(false),
      fMode(gaptool::MoveGap),
      fHasLastInval(false)
{
    strncpy(fPluginName, kGapToolPluginName, kMaxStringLength);
    fDownPoint.h = fDownPoint.v = 0;
    fLastInval = gaptool::makeRect(0, 0, 0, 0);
}

GapToolPlugin::~GapToolPlugin()
{
}

ASErr GapToolPlugin::StartupPlugin(SPInterfaceMessage* message)
{
    ASErr error = Plugin::StartupPlugin(message);
    if (error) return error;

    error = AddTool(message);
    if (!error) error = AddAnnotator(message);
    if (!error) error = sAIUser->CreateCursorResourceMgr(fPluginRef, &fResourceManagerHandle);
    return error;
}

ASErr GapToolPlugin::ShutdownPlugin(SPInterfaceMessage* message)
{
    if (fResourceManagerHandle) {
        sAIUser->DisposeCursorResourceMgr(fResourceManagerHandle);
        fResourceManagerHandle = nullptr;
    }
    return Plugin::ShutdownPlugin(message);
}

ASErr GapToolPlugin::AddTool(SPInterfaceMessage* message)
{
    AIAddToolData toolData;
    toolData.title = ai::UnicodeString(kGapToolTitle);
    toolData.tooltip = ai::UnicodeString(kGapToolTooltip);
    toolData.sameGroupAs = kNoTool;
    toolData.sameToolsetAs = kNoTool;
    toolData.normalIconResID = kGapToolIconResourceID;
    toolData.darkIconResID = kGapToolIconDarkResourceID;
    toolData.iconType = ai::IconType::kSVG;

    // Track the cursor so the gap under it can be highlighted before any click.
    ai::int32 options = kToolWantsToTrackCursorOption;

    return sAITool->AddTool(message->d.self, kGapToolName, &toolData, options, &fToolHandle);
}

ASErr GapToolPlugin::AddAnnotator(SPInterfaceMessage* message)
{
    ASErr error = sAIAnnotator->AddAnnotator(message->d.self, "Gap Tool Annotator", &fAnnotatorHandle);
    if (!error) error = sAIAnnotator->SetAnnotatorActive(fAnnotatorHandle, false);
    return error;
}

// -------------------------------------------------------------- tool events

ASErr GapToolPlugin::SelectTool(AIToolMessage* /*message*/)
{
    fGap = gaptool::Gap();
    fDragging = false;
    return sAIAnnotator->SetAnnotatorActive(fAnnotatorHandle, true);
}

ASErr GapToolPlugin::DeselectTool(AIToolMessage* /*message*/)
{
    InvalidateGapArea();
    fGap = gaptool::Gap();
    fItems.clear();
    fDragging = false;
    return sAIAnnotator->SetAnnotatorActive(fAnnotatorHandle, false);
}

ASErr GapToolPlugin::TrackToolCursor(AIToolMessage* message)
{
    if (fDragging) return kNoErr;

    ScanDocument();
    gaptool::Gap gap = gaptool::findGapAt(Rects(false), message->cursor.h, message->cursor.v, fConfig);

    bool changed = gap.valid != fGap.valid || gap.axis != fGap.axis ||
                   std::fabs(gap.start - fGap.start) > 1e-6 || std::fabs(gap.end - fGap.end) > 1e-6 ||
                   std::fabs(gap.crossMin - fGap.crossMin) > 1e-6 || std::fabs(gap.crossMax - fGap.crossMax) > 1e-6 ||
                   gap.nearestPair != fGap.nearestPair;
    bool shift = ShiftHeld(message->event->modifiers);
    if (shift != fShift) { fShift = shift; changed = true; }

    if (changed) {
        InvalidateGapArea();          // clear the old highlight
        fGap = gap;
        InvalidateGapArea();          // draw the new one
    }
    SetCursor(gap.valid);
    return kNoErr;
}

ASErr GapToolPlugin::ToolMouseDown(AIToolMessage* message)
{
    ScanDocument();
    fGap = gaptool::findGapAt(Rects(false), message->cursor.h, message->cursor.v, fConfig);
    if (!fGap.valid) return kNoErr;

    fDragging = true;
    fDownPoint = message->cursor;
    fMode = ModeForModifiers(message->event->modifiers);
    fShift = ShiftHeld(message->event->modifiers);
    for (std::size_t i = 0; i < fItems.size(); ++i) fItems[i].current = fItems[i].rect;

    sAIUndo->SetUndoTextUS(ai::UnicodeString("Undo Gap Tool"), ai::UnicodeString("Redo Gap Tool"));
    InvalidateGapArea();
    return kNoErr;
}

ASErr GapToolPlugin::ToolMouseDrag(AIToolMessage* message)
{
    if (!fDragging || !fGap.valid) return kNoErr;

    double delta = (fGap.axis == AxisX) ? (message->cursor.h - fDownPoint.h)
                                        : (message->cursor.v - fDownPoint.v);
    fMode = ModeForModifiers(message->event->modifiers);
    fShift = ShiftHeld(message->event->modifiers);

    // Targets are always computed from the mouse-down geometry, so changing
    // modifiers mid-drag simply re-targets everything (objects that drop out
    // of the plan return to where they started).
    gaptool::Plan plan = gaptool::planDrag(fGap, Rects(false), fMode, delta, fShift, fConfig);

    std::vector<int> involved = fGap.before;
    involved.insert(involved.end(), fGap.after.begin(), fGap.after.end());

    InvalidateGapArea();
    ApplyTargets(plan, involved);
    InvalidateGapArea();
    return kNoErr;
}

ASErr GapToolPlugin::ToolMouseUp(AIToolMessage* message)
{
    if (!fDragging) return kNoErr;
    fDragging = false;
    InvalidateGapArea();

    // Re-scan so the hover highlight reflects the new geometry.
    ScanDocument();
    fGap = gaptool::findGapAt(Rects(false), message->cursor.h, message->cursor.v, fConfig);
    InvalidateGapArea();
    SetCursor(fGap.valid);
    return kNoErr;
}

// ---------------------------------------------------------- modifiers

gaptool::Mode GapToolPlugin::ModeForModifiers(ai::uint32 modifiers) const
{
    // aiEventModifiers_cmdKey is Cmd on macOS and Ctrl on Windows; the
    // control flag is accepted too so Ctrl works on both platforms.
    bool resize = (modifiers & (aiEventModifiers_cmdKey | aiEventModifiers_controlKey)) != 0;
    bool move = (modifiers & aiEventModifiers_optionKey) != 0;
    if (resize && move) return gaptool::ResizeMove;
    if (resize) return gaptool::ResizeGap;
    if (move) return gaptool::MoveObjects;
    return gaptool::MoveGap;
}

bool GapToolPlugin::ShiftHeld(ai::uint32 modifiers) const
{
    return (modifiers & aiEventModifiers_shiftKey) != 0;
}

// ---------------------------------------------------------- document scan

// The mask of a clipping group is what the user sees, so it is what we
// measure and (like an InDesign frame) what we resize.
static AIArtHandle ClipMaskOf(AIArtHandle art)
{
    short type = kUnknownArt;
    if (sAIArt->GetArtType(art, &type) || type != kGroupArt) return nullptr;
    AIBoolean clipped = false;
    if (sAIGroup->GetGroupClipped(art, &clipped) || !clipped) return nullptr;

    AIArtHandle child = nullptr;
    sAIArt->GetArtFirstChild(art, &child);
    while (child) {
        ai::int32 attr = 0;
        if (!sAIArt->GetArtUserAttr(child, kArtIsClipMask, &attr) && (attr & kArtIsClipMask)) return child;
        AIArtHandle next = nullptr;
        sAIArt->GetArtSibling(child, &next);
        child = next;
    }
    return nullptr;
}

bool GapToolPlugin::MeasureArt(AIArtHandle art, AIArtHandle& target, Rect& rect)
{
    AIArtHandle mask = ClipMaskOf(art);
    target = mask ? mask : art;

    // Geometric bounds (no stroke), matching Illustrator's Transform panel
    // defaults. Strokes are never scaled by this tool, so targets computed
    // from geometric bounds come out exact.
    AIRealRect b;
    ai::int32 flags = kNoStrokeBounds | kNoExtendedBounds | kExcludeGuideBounds;
    if (sAIArt->GetArtTransformBounds(target, nullptr, flags, &b)) return false;
    rect = gaptool::makeRect(b.left, b.top, b.right, b.bottom);
    return true;
}

void GapToolPlugin::ScanDocument()
{
    fItems.clear();

    // Everything that is neither hidden nor locked ...
    AIMatchingArtSpec spec;
    spec.type = kAnyArt;
    spec.whichAttr = kArtHidden | kArtLocked;
    spec.attr = 0;

    ai::int32 count = 0;
    AIArtHandle** matches = nullptr;
    if (sAIMatchingArt->GetMatchingArt(&spec, 1, &count, &matches) || !matches) return;

    for (ai::int32 i = 0; i < count; ++i) {
        AIArtHandle art = (*matches)[i];

        // ... that sits directly on a layer (not inside a group) ...
        AIArtHandle parent = nullptr;
        AIBoolean isLayerGroup = false;
        if (sAIArt->GetArtParent(art, &parent) || !parent) continue;
        if (sAIArt->IsArtLayerGroup(parent, &isLayerGroup) || !isLayerGroup) continue;

        // ... on a visible, editable layer ...
        AILayerHandle layer = nullptr;
        AIBoolean visible = false, editable = false;
        if (sAIArt->GetLayerOfArt(art, &layer) || !layer) continue;
        if (sAILayer->GetLayerVisible(layer, &visible) || !visible) continue;
        if (sAILayer->GetLayerEditable(layer, &editable) || !editable) continue;

        // ... and is not a guide.
        short type = kUnknownArt;
        if (sAIArt->GetArtType(art, &type) || type == kUnknownArt) continue;
        if (type == kPathArt) {
            AIBoolean guide = false;
            if (!sAIPath->GetPathGuide(art, &guide) && guide) continue;
        }

        Item item;
        item.art = art;
        if (!MeasureArt(art, item.target, item.rect)) continue;
        item.current = item.rect;
        fItems.push_back(item);
    }
    sAIMdMemory->MdMemoryDisposeHandle((AIMdMemoryHandle) matches);
}

std::vector<Rect> GapToolPlugin::Rects(bool current) const
{
    std::vector<Rect> out;
    out.reserve(fItems.size());
    for (std::size_t i = 0; i < fItems.size(); ++i) out.push_back(current ? fItems[i].current : fItems[i].rect);
    return out;
}

// ---------------------------------------------------------- transforming

void GapToolPlugin::TransformTo(Item& item, Axis axis, double newS, double newE)
{
    double curS = (axis == AxisX) ? item.current.x1 : item.current.y1;
    double curE = (axis == AxisX) ? item.current.x2 : item.current.y2;
    if (std::fabs(curS - newS) < 1e-7 && std::fabs(curE - newE) < 1e-7) return;

    // new = scale * old + offset, on this axis only
    gaptool::AxisMap m = gaptool::mapExtent(curS, curE, newS, newE);

    AIRealMatrix matrix;
    if (axis == AxisX) {
        sAIRealMath->AIRealMatrixSetScale(&matrix, (AIReal) m.scale, 1);
        sAIRealMath->AIRealMatrixConcatTranslate(&matrix, (AIReal) m.offset, 0);
    } else {
        sAIRealMath->AIRealMatrixSetScale(&matrix, 1, (AIReal) m.scale);
        sAIRealMath->AIRealMatrixConcatTranslate(&matrix, 0, (AIReal) m.offset);
    }

    // kScaleLines is deliberately left out: stroke weights stay as they are.
    ai::int32 flags = kTransformObjects | kTransformFillPatterns | kTransformFillGradients | kTransformStrokePatterns;
    if (sAITransformArt->TransformArt(item.target, &matrix, 1.0, flags) == kNoErr) {
        if (axis == AxisX) { item.current.x1 = newS; item.current.x2 = newE; }
        else               { item.current.y1 = newS; item.current.y2 = newE; }
    }
}

void GapToolPlugin::ApplyTargets(const gaptool::Plan& plan, const std::vector<int>& involved)
{
    // Objects in the plan go to their targets; involved objects that the
    // plan no longer touches (modifier changed mid-drag) go back to start.
    for (std::size_t i = 0; i < involved.size(); ++i) {
        int idx = involved[i];
        Item& item = fItems[idx];
        double s = (plan.axis == AxisX) ? item.rect.x1 : item.rect.y1;
        double e = (plan.axis == AxisX) ? item.rect.x2 : item.rect.y2;
        for (std::size_t k = 0; k < plan.edits.size(); ++k) {
            if (plan.edits[k].idx == idx) { s = plan.edits[k].newS; e = plan.edits[k].newE; break; }
        }
        TransformTo(item, plan.axis, s, e);
    }
}

// ---------------------------------------------------------- annotation

Rect GapToolPlugin::CurrentGapRect() const
{
    // During a drag the highlight follows the live geometry of the nearest pair.
    gaptool::Gap g = fGap;
    if (fDragging && g.nearestPair >= 0) {
        const gaptool::Pair& p = g.pairs[g.nearestPair];
        gaptool::Span A = gaptool::project(fItems[p.a].current, g.axis);
        gaptool::Span B = gaptool::project(fItems[p.b].current, g.axis);
        g.start = A.e;
        g.end = B.s;
        if (fShift) { g.crossMin = p.cs; g.crossMax = p.ce; }
    } else if (fShift && g.nearestPair >= 0) {
        g.crossMin = g.pairs[g.nearestPair].cs;
        g.crossMax = g.pairs[g.nearestPair].ce;
    }
    if (g.end < g.start) { double t = g.start; g.start = g.end; g.end = t; }
    return gaptool::gapRect(g);
}

bool GapToolPlugin::ArtToView(const Rect& r, AIRect& out, AIDocumentViewHandle view) const
{
    // View 0 is the current view; the annotator passes the view it is drawing.
    if (!view && (sAIDocumentView->GetNthDocumentView(0, &view) || !view)) return false;

    AIRealPoint a, b;
    a.h = (AIReal) r.x1; a.v = (AIReal) r.y1;
    b.h = (AIReal) r.x2; b.v = (AIReal) r.y2;
    AIPoint va, vb;
    if (sAIDocumentView->ArtworkPointToViewPoint(view, &a, &va)) return false;
    if (sAIDocumentView->ArtworkPointToViewPoint(view, &b, &vb)) return false;

    out.left = std::min(va.h, vb.h);
    out.right = std::max(va.h, vb.h);
    out.top = std::min(va.v, vb.v);
    out.bottom = std::max(va.v, vb.v);
    return true;
}

void GapToolPlugin::InvalidateArtRect(const Rect& r, int padPixels)
{
    AIRect vr;
    if (!ArtToView(r, vr)) return;
    vr.left -= padPixels; vr.top -= padPixels; vr.right += padPixels; vr.bottom += padPixels;
    AIDocumentViewHandle view = nullptr;
    if (sAIDocumentView->GetNthDocumentView(0, &view) || !view) return;
    sAIAnnotator->InvalAnnotationRect(view, &vr);
}

void GapToolPlugin::InvalidateGapArea()
{
    if (fHasLastInval) InvalidateArtRect(fLastInval, 60);
    if (fGap.valid) {
        fLastInval = CurrentGapRect();
        fHasLastInval = true;
        InvalidateArtRect(fLastInval, 60);
    } else {
        fHasLastInval = false;
    }
}

ai::UnicodeString GapToolPlugin::FormatLength(double points) const
{
    ai::int16 units = kPointsUnits;
    sAIDocument->GetDocumentRulerUnits(&units);
    double factor = 1.0;
    const char* label = "pt";
    switch (units) {
        case kInchesUnits:      factor = 72.0;        label = "in"; break;
        case kMillimetersUnits: factor = 72.0 / 25.4; label = "mm"; break;
        case kCentimetersUnits: factor = 72.0 / 2.54; label = "cm"; break;
        case kPicasUnits:       factor = 12.0;        label = "pc"; break;
        case kPixelsUnits:      factor = 1.0;         label = "px"; break;
        case kQUnits:           factor = 72.0 / 25.4 * 0.25; label = "Q"; break;
        default: break;
    }
    char buf[64];
    std::snprintf(buf, sizeof(buf), "%.2f %s", points / factor, label);
    return ai::UnicodeString(buf);
}

ASErr GapToolPlugin::DrawAnnotator(AIAnnotatorMessage* message)
{
    if (!fGap.valid) return kNoErr;

    Rect gr = CurrentGapRect();
    AIRect vr;
    if (!ArtToView(gr, vr, message->view)) return kNoErr;

    // Make even a closed gap visible as a thin line.
    if (vr.right - vr.left < 2) { vr.left -= 1; vr.right += 1; }
    if (vr.bottom - vr.top < 2) { vr.top -= 1; vr.bottom += 1; }

    AIAnnotatorDrawer* drawer = message->drawer;
    AIRGBColor color;
    color.red = kGapHighlightR; color.green = kGapHighlightG; color.blue = kGapHighlightB;

    sAIAnnotatorDrawer->SetColor(drawer, color);
    sAIAnnotatorDrawer->SetOpacity(drawer, fDragging ? 0.35f : 0.25f);
    sAIAnnotatorDrawer->DrawRect(drawer, vr, true);
    sAIAnnotatorDrawer->SetOpacity(drawer, 1.0f);
    sAIAnnotatorDrawer->SetLineWidth(drawer, 1.0f);
    sAIAnnotatorDrawer->DrawRect(drawer, vr, false);

    // Width label beside the gap, like InDesign's measurement readout.
    double width = (fGap.axis == AxisX) ? (gr.x2 - gr.x1) : (gr.y2 - gr.y1);
    ai::UnicodeString text = FormatLength(width);
    AIPoint anchor;
    anchor.h = vr.right + 8;
    anchor.v = vr.top + 14;
    sAIAnnotatorDrawer->SetFontSize(drawer, 11.0f);
    sAIAnnotatorDrawer->DrawText(drawer, text, anchor, false);
    return kNoErr;
}

ASErr GapToolPlugin::InvalAnnotator(AIAnnotatorMessage* /*message*/)
{
    InvalidateGapArea();
    return kNoErr;
}

// ---------------------------------------------------------- cursor

void GapToolPlugin::SetCursor(bool overGap)
{
    if (!fResourceManagerHandle) return;
    sAIUser->SetCursor(overGap ? kGapToolCursorID : kGapToolNoGapCursorID, fResourceManagerHandle);
}
