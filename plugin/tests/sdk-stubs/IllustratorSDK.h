// Minimal STUB of the Illustrator SDK, used ONLY to syntax-check the plug-in
// sources without the real SDK (tests/check-plugin-syntax.sh). It declares
// just the types, constants and suite members GapToolPlugin.cpp uses, with
// the signatures the real SDK is believed to have. It is not the SDK and
// nothing here runs.

#ifndef GAPTOOL_SDK_STUB_H
#define GAPTOOL_SDK_STUB_H

#include <cstdint>
#include <cstring>
#include <string>

typedef int ASErr;
typedef bool AIBoolean;
typedef double AIReal;
namespace ai { typedef std::int32_t int32; typedef std::uint32_t uint32; typedef std::int16_t int16; }

enum { kNoErr = 0 };
enum { kMaxStringLength = 256 };

struct AIRealPoint { AIReal h, v; };
struct AIPoint { ai::int32 h, v; };
struct AIRealRect { AIReal left, top, right, bottom; };
struct AIRect { ai::int32 left, top, right, bottom; };
struct AIRealMatrix { AIReal a, b, c, d, tx, ty; };
struct AIRGBColor { unsigned short red, green, blue; };

typedef struct _t_SPPlugin* SPPluginRef;
typedef struct _t_AIArt* AIArtHandle;
typedef struct _t_AILayer* AILayerHandle;
typedef struct _t_AITool* AIToolHandle;
typedef struct _t_AIAnnotator* AIAnnotatorHandle;
typedef struct _t_AIDocumentView* AIDocumentViewHandle;
typedef struct _t_AIResourceManager* AIResourceManagerHandle;
typedef struct _t_AIMdMemory* AIMdMemoryHandle;
typedef struct _t_AIAnnotatorDrawer AIAnnotatorDrawer;

namespace ai {
    class UnicodeString {
    public:
        UnicodeString() {}
        explicit UnicodeString(const char*) {}
    };
    enum class IconType { kPNG, kSVG };
}

// --- messages
struct SPMessageData { SPPluginRef self; void* globals; };
struct SPInterfaceMessage { SPMessageData d; };
struct AIEvent { ai::uint32 modifiers; };
struct AIToolMessage { SPMessageData d; AIToolHandle tool; AIRealPoint cursor; AIReal pressure; AIEvent* event; };
struct AIAnnotatorMessage { SPMessageData d; AIAnnotatorHandle annotator; AIDocumentViewHandle view; AIAnnotatorDrawer* drawer; AIRect invalidationRect; };
struct AINotifierMessage { SPMessageData d; };

enum {
    aiEventModifiers_cmdKey = 1 << 8, aiEventModifiers_shiftKey = 1 << 9,
    aiEventModifiers_optionKey = 1 << 11, aiEventModifiers_controlKey = 1 << 12
};

// --- art
enum { kUnknownArt = 0, kGroupArt = 1, kPathArt = 2, kCompoundPathArt = 3, kTextFrameArt = 6, kAnyArt = 0xFFFF };
enum { kArtSelected = 1, kArtLocked = 2, kArtHidden = 4, kArtIsClipMask = 0x1000 };
enum { kVisibleBounds = 0, kControlBounds = 1, kNoStrokeBounds = 2, kNoExtendedBounds = 4, kExcludeGuideBounds = 0x20 };
enum { kTransformObjects = 1, kTransformFillPatterns = 2, kTransformFillGradients = 4, kTransformStrokePatterns = 8, kScaleLines = 16 };
enum { kPointsUnits = 0, kInchesUnits = 1, kMillimetersUnits = 2, kCentimetersUnits = 3, kPicasUnits = 4, kQUnits = 5, kPixelsUnits = 6 };
#define kNoTool ((AIToolHandle) 0)
enum { kToolWantsToTrackCursorOption = 1 };
enum AIHorizAlignment { kAILeft, kAICenter, kAIRight };
enum AIVertAlignment { kAITop, kAIMiddle, kAIBottom };

struct AIAddToolData {
    ai::UnicodeString title, tooltip;
    AIToolHandle sameGroupAs, sameToolsetAs;
    ai::int32 normalIconResID, darkIconResID;
    ai::IconType iconType;
};
struct AIMatchingArtSpec { short type; ai::int32 whichAttr; ai::int32 attr; };

// --- suites (function-pointer tables, as in the real SDK)
struct AIUnicodeStringSuite {};
struct SPBlocksSuite {};
struct AIArtSuite {
    ASErr (*GetArtType)(AIArtHandle, short*);
    ASErr (*GetArtParent)(AIArtHandle, AIArtHandle*);
    ASErr (*GetArtFirstChild)(AIArtHandle, AIArtHandle*);
    ASErr (*GetArtSibling)(AIArtHandle, AIArtHandle*);
    ASErr (*GetArtUserAttr)(AIArtHandle, ai::int32, ai::int32*);
    ASErr (*IsArtLayerGroup)(AIArtHandle, AIBoolean*);
    ASErr (*GetLayerOfArt)(AIArtHandle, AILayerHandle*);
    ASErr (*GetArtTransformBounds)(AIArtHandle, AIRealMatrix*, ai::int32, AIRealRect*);
};
struct AIPathSuite { ASErr (*GetPathGuide)(AIArtHandle, AIBoolean*); };
struct AIGroupSuite { ASErr (*GetGroupClipped)(AIArtHandle, AIBoolean*); };
struct AILayerSuite {
    ASErr (*GetLayerVisible)(AILayerHandle, AIBoolean*);
    ASErr (*GetLayerEditable)(AILayerHandle, AIBoolean*);
};
struct AIRealMathSuite {
    void (*AIRealMatrixSetScale)(AIRealMatrix*, AIReal, AIReal);
    void (*AIRealMatrixConcatTranslate)(AIRealMatrix*, AIReal, AIReal);
};
struct AIDocumentSuite { ASErr (*GetDocumentRulerUnits)(ai::int16*); };
struct AIDocumentViewSuite {
    ASErr (*GetNthDocumentView)(ai::int32, AIDocumentViewHandle*);
    ASErr (*ArtworkPointToViewPoint)(AIDocumentViewHandle, const AIRealPoint*, AIPoint*);
};
struct AIUserSuite {
    ASErr (*CreateCursorResourceMgr)(SPPluginRef, AIResourceManagerHandle*);
    ASErr (*DisposeCursorResourceMgr)(AIResourceManagerHandle);
    ASErr (*SetCursor)(ai::int32, AIResourceManagerHandle);
};
struct AIMdMemorySuite { ASErr (*MdMemoryDisposeHandle)(AIMdMemoryHandle); };
struct AIToolSuite { ASErr (*AddTool)(SPPluginRef, const char*, AIAddToolData*, ai::int32, AIToolHandle*); };
struct AIAnnotatorSuite {
    ASErr (*AddAnnotator)(SPPluginRef, const char*, AIAnnotatorHandle*);
    ASErr (*SetAnnotatorActive)(AIAnnotatorHandle, AIBoolean);
    ASErr (*InvalAnnotationRect)(AIDocumentViewHandle, const AIRect*);
};
struct AIAnnotatorDrawerSuite {
    void (*SetColor)(AIAnnotatorDrawer*, const AIRGBColor&);
    void (*SetOpacity)(AIAnnotatorDrawer*, AIReal);
    void (*SetLineWidth)(AIAnnotatorDrawer*, AIReal);
    void (*SetFontSize)(AIAnnotatorDrawer*, AIReal);
    ASErr (*DrawRect)(AIAnnotatorDrawer*, const AIRect&, AIBoolean);
    ASErr (*DrawText)(AIAnnotatorDrawer*, const ai::UnicodeString&, const AIPoint&, AIBoolean);
};
struct AIMatchingArtSuite { ASErr (*GetMatchingArt)(AIMatchingArtSpec*, short, ai::int32*, AIArtHandle***); };
struct AITransformArtSuite { ASErr (*TransformArt)(AIArtHandle, AIRealMatrix*, AIReal, ai::int32); };
struct AIUndoSuite { ASErr (*SetUndoTextUS)(const ai::UnicodeString&, const ai::UnicodeString&); };

// suite names / versions used by the import table
#define kAIUnicodeStringSuite "AI Unicode String Suite"
#define kAIUnicodeStringVersion 1
#define kSPBlocksSuite "SP Blocks Suite"
#define kSPBlocksSuiteVersion 1
#define kAIArtSuite "AI Art Suite"
#define kAIArtVersion 1
#define kAIPathSuite "AI Path Suite"
#define kAIPathVersion 1
#define kAIGroupSuite "AI Group Suite"
#define kAIGroupVersion 1
#define kAILayerSuite "AI Layer Suite"
#define kAILayerVersion 1
#define kAIRealMathSuite "AI Real Math Suite"
#define kAIRealMathVersion 1
#define kAIDocumentSuite "AI Document Suite"
#define kAIDocumentVersion 1
#define kAIDocumentViewSuite "AI Document View Suite"
#define kAIDocumentViewVersion 1
#define kAIUserSuite "AI User Suite"
#define kAIUserVersion 1
#define kAIMdMemorySuite "AI MdMemory Suite"
#define kAIMdMemorySuiteVersion 1
#define kAIToolSuite "AI Tool Suite"
#define kAIToolVersion 1
#define kAIAnnotatorSuite "AI Annotator Suite"
#define kAIAnnotatorVersion 1
#define kAIAnnotatorDrawerSuite "AI Annotator Drawer Suite"
#define kAIAnnotatorDrawerVersion 1
#define kAIMatchingArtSuite "AI Matching Art Suite"
#define kAIMatchingArtVersion 1
#define kAITransformArtSuite "AI Transform Art Suite"
#define kAITransformArtVersion 1
#define kAIUndoSuite "AI Undo Suite"
#define kAIUndoVersion 1

#endif // GAPTOOL_SDK_STUB_H
