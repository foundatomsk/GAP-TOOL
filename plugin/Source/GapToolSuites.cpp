// GapToolSuites.cpp - suite pointers and the import table used by the SDK's
// common Plugin framework.

#include "GapToolSuites.h"

extern "C" {
    AIUnicodeStringSuite*    sAIUnicodeString   = nullptr;
    SPBlocksSuite*           sSPBlocks          = nullptr;
    AIArtSuite*              sAIArt             = nullptr;
    AIPathSuite*             sAIPath            = nullptr;
    AIGroupSuite*            sAIGroup           = nullptr;
    AILayerSuite*            sAILayer           = nullptr;
    AIRealMathSuite*         sAIRealMath        = nullptr;
    AIDocumentSuite*         sAIDocument        = nullptr;
    AIDocumentViewSuite*     sAIDocumentView    = nullptr;
    AIUserSuite*             sAIUser            = nullptr;
    AIMdMemorySuite*         sAIMdMemory        = nullptr;
    AIToolSuite*             sAITool            = nullptr;
    AIAnnotatorSuite*        sAIAnnotator       = nullptr;
    AIAnnotatorDrawerSuite*  sAIAnnotatorDrawer = nullptr;
    AIMatchingArtSuite*      sAIMatchingArt     = nullptr;
    AITransformArtSuite*     sAITransformArt    = nullptr;
    AIUndoSuite*             sAIUndo            = nullptr;
}

ImportSuite gImportSuites[] =
{
    kAIUnicodeStringSuite,    kAIUnicodeStringVersion,    &sAIUnicodeString,
    kSPBlocksSuite,           kSPBlocksSuiteVersion,      &sSPBlocks,
    kAIArtSuite,              kAIArtVersion,              &sAIArt,
    kAIPathSuite,             kAIPathVersion,             &sAIPath,
    kAIGroupSuite,            kAIGroupVersion,            &sAIGroup,
    kAILayerSuite,            kAILayerVersion,            &sAILayer,
    kAIRealMathSuite,         kAIRealMathVersion,         &sAIRealMath,
    kAIDocumentSuite,         kAIDocumentVersion,         &sAIDocument,
    kAIDocumentViewSuite,     kAIDocumentViewVersion,     &sAIDocumentView,
    kAIUserSuite,             kAIUserVersion,             &sAIUser,
    kAIMdMemorySuite,         kAIMdMemorySuiteVersion,    &sAIMdMemory,
    kAIToolSuite,             kAIToolVersion,             &sAITool,
    kAIAnnotatorSuite,        kAIAnnotatorVersion,        &sAIAnnotator,
    kAIAnnotatorDrawerSuite,  kAIAnnotatorDrawerVersion,  &sAIAnnotatorDrawer,
    kAIMatchingArtSuite,      kAIMatchingArtVersion,      &sAIMatchingArt,
    kAITransformArtSuite,     kAITransformArtVersion,     &sAITransformArt,
    kAIUndoSuite,             kAIUndoVersion,             &sAIUndo,
    nullptr, 0, nullptr
};
