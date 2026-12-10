#!/bin/sh
# Runs every fast check in the repository. CI runs this; run it before a push.
#
#   sh check.sh            # everything
#   sh check.sh plugin     # one group: plugin | script | agency
#
# Needs: node, a C++17 compiler, cmake 3.20+ (plugin tests), python3 with
# PyYAML (agency). The agency group is skipped if the folder is absent.
set -e
cd "$(dirname "$0")"
group="${1:-all}"
want() { [ "$group" = all ] || [ "$group" = "$1" ]; }

if want script; then
    echo "== script: ExtendScript tests"
    node script/tests/run-tests.js
fi

if want plugin; then
    echo "== plugin: syntax check against SDK stubs"
    sh plugin/tests/check-plugin-syntax.sh
    echo "== plugin: geometry tests"
    cmake -S plugin -B build-tests -DGAPTOOL_BUILD_PLUGIN=OFF >/dev/null
    cmake --build build-tests >/dev/null
    ctest --test-dir build-tests --output-on-failure
fi

if want agency && [ -d agency ]; then
    echo "== agency: Python syntax"
    python3 -m py_compile agency/tools/*.py
    echo "== agency: Instagram queue"
    (cd agency && python3 tools/queue_check.py)
    echo "== agency: outward prose (hype words, exclamation marks, doubled words, placeholders)"
    (cd agency && python3 tools/prose_check.py)
    echo "== agency: every tool is in tools/README.md"
    (cd agency && for f in tools/*.py tools/*.js; do n=$(basename "$f"); grep -q "$n" tools/README.md || { echo "  $n is not in tools/README.md"; exit 1; }; done)
    echo "== agency: paths named in Markdown exist"
    (cd agency && python3 tools/path_check.py)
    echo "== agency: store catalog"
    (cd agency && python3 tools/squarespace_sync.py lint)
    echo "== agency: status report builds"
    (cd agency && python3 tools/status_report.py --print >/dev/null)
    echo "== agency: day list, calendar and rename dry run"
    (cd agency && python3 tools/today.py >/dev/null && python3 tools/today.py --week >/dev/null \
        && python3 tools/calendar_preview.py --text >/dev/null && python3 tools/rename_label.py --to "Smoke Test" >/dev/null && python3 tools/weekly_scaffold.py >/dev/null \
        && python3 tools/contrast.py --table >/dev/null && python3 tools/freeport_margin.py 001-03=14.80 --label 1.10 --pack 1.60 >/dev/null \
        && python3 tools/client_email.py --client _sample-marlow-bakes >/dev/null && git -C . diff --quiet -- clients/_sample-marlow-bakes/deliverables/launch-email.html)
    echo "== agency: deck specs parse"
    (cd agency && python3 - <<'PY'
import glob, sys, yaml
bad = 0
for f in sorted(glob.glob("decks/*/deck.yaml") + glob.glob("brands/*/decks/*/deck.yaml")):
    try:
        spec = yaml.safe_load(open(f))
        assert spec.get("slides"), "no slides"
    except Exception as e:  # noqa: BLE001
        print(f"  {f}: {e}"); bad += 1
print(f"  {len(glob.glob('decks/*/deck.yaml') + glob.glob('brands/*/decks/*/deck.yaml'))} deck specs, {bad} bad")
sys.exit(1 if bad else 0)
PY
    )
fi
echo "all checks passed"
