#!/bin/sh
# Syntax-checks the plug-in sources against the stub SDK headers in
# tests/sdk-stubs (no Illustrator SDK needed). This catches typos and type
# errors in our own code; it cannot verify the real SDK's signatures.
set -e
cd "$(dirname "$0")/.."
CXX="${CXX:-c++}"
for f in Source/GapToolPlugin.cpp Source/GapToolSuites.cpp; do
    echo "checking $f"
    "$CXX" -std=c++17 -fsyntax-only -Wall -Wextra -I Source -I tests/sdk-stubs "$f"
done
echo "plug-in sources: syntax OK"
