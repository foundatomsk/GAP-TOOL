// STUB of samplecode/common/Plugin.hpp - syntax checking only.
#ifndef GAPTOOL_STUB_PLUGIN_HPP
#define GAPTOOL_STUB_PLUGIN_HPP

#include "IllustratorSDK.h"

#define FIXUP_VTABLE_EX(classname, baseclass) \
    static void FixupVTable(classname* obj) { (void) obj; }

class Plugin {
public:
    explicit Plugin(SPPluginRef pluginRef) : fPluginRef(pluginRef) { fPluginName[0] = 0; }
    virtual ~Plugin() {}
    virtual ASErr StartupPlugin(SPInterfaceMessage*) { return kNoErr; }
    virtual ASErr ShutdownPlugin(SPInterfaceMessage*) { return kNoErr; }
    virtual ASErr Notify(AINotifierMessage*) { return kNoErr; }
    virtual ASErr SelectTool(AIToolMessage*) { return kNoErr; }
    virtual ASErr DeselectTool(AIToolMessage*) { return kNoErr; }
    virtual ASErr TrackToolCursor(AIToolMessage*) { return kNoErr; }
    virtual ASErr ToolMouseDown(AIToolMessage*) { return kNoErr; }
    virtual ASErr ToolMouseDrag(AIToolMessage*) { return kNoErr; }
    virtual ASErr ToolMouseUp(AIToolMessage*) { return kNoErr; }
    virtual ASErr DrawAnnotator(AIAnnotatorMessage*) { return kNoErr; }
    virtual ASErr InvalAnnotator(AIAnnotatorMessage*) { return kNoErr; }
protected:
    SPPluginRef fPluginRef;
    char fPluginName[kMaxStringLength];
};

#endif
