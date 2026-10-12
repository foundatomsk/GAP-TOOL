// GapToolSuites.h - the Illustrator API suites this plug-in uses.
//
// The SDK's common framework (samplecode/common/Plugin.cpp + Suites.cpp)
// acquires every suite listed in gImportSuites (GapToolSuites.cpp) for the
// duration of each message sent to the plug-in.

#ifndef GAPTOOL_SUITES_H
#define GAPTOOL_SUITES_H

#include "IllustratorSDK.h"
#include "AIAnnotator.h"
#include "AIAnnotatorDrawer.h"
#include "AIDocumentView.h"
#include "AIGroup.h"
#include "AILayer.h"
#include "AIMatchingArt.h"
#include "AIMdMemory.h"
#include "AITransformArt.h"
#include "AIUndo.h"
#include "Suites.hpp"

extern "C" {
    extern AIUnicodeStringSuite*    sAIUnicodeString;
    extern SPBlocksSuite*           sSPBlocks;
    extern AIArtSuite*              sAIArt;
    extern AIPathSuite*             sAIPath;
    extern AIGroupSuite*            sAIGroup;
    extern AILayerSuite*            sAILayer;
    extern AIRealMathSuite*         sAIRealMath;
    extern AIDocumentSuite*         sAIDocument;
    extern AIDocumentViewSuite*     sAIDocumentView;
    extern AIUserSuite*             sAIUser;
    extern AIMdMemorySuite*         sAIMdMemory;
    extern AIToolSuite*             sAITool;
    extern AIAnnotatorSuite*        sAIAnnotator;
    extern AIAnnotatorDrawerSuite*  sAIAnnotatorDrawer;
    extern AIMatchingArtSuite*      sAIMatchingArt;
    extern AITransformArtSuite*     sAITransformArt;
    extern AIUndoSuite*             sAIUndo;
}

#endif // GAPTOOL_SUITES_H
