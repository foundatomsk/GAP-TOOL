#target illustrator

/*
  Gap Tool for Adobe Illustrator
  ==============================

  Brings InDesign's Gap Tool (U) to Illustrator.

  Select two or more objects, run the script (File > Scripts > Other Script...)
  and the dialog lists every gap it finds between the selected objects. Pick a
  gap and apply one of the four Gap Tool behaviours:

    Move gap                 (InDesign: plain drag)       The gap keeps its width
                                                          and slides; the objects on
                                                          either side are resized.
    Resize gap               (InDesign: Ctrl/Cmd+drag)    The gap gets wider/narrower;
                                                          the objects on either side
                                                          are resized.
    Move objects with gap    (InDesign: Alt/Opt+drag)     The gap and the objects on
                                                          both sides move together,
                                                          nothing is resized.
    Resize gap, move objects (InDesign: Ctrl+Alt+drag)    The gap changes width by
                                                          moving the objects on
                                                          either side.

  "Only the two nearest objects" mirrors Shift+drag in InDesign: the change is
  applied to a single pair instead of every object aligned along the gap.

  Illustrator cannot add interactive canvas tools through scripting, so this
  script works numerically: type the distance instead of dragging. The dialog
  stays open so you can apply several changes in a row, and has its own Undo.

  Compatible with Illustrator CS6 and later (ExtendScript / ES3).
*/

(function () {

  // ------------------------------------------------------------------ config

  var EPS = 0.01;        // pt: tolerance for "touching"/"overlapping" tests
  var ALIGN_TOL = 0.5;   // pt: edges closer than this count as aligned along one gap
  var MIN_SIZE = 1;      // pt: objects are never resized below this width/height

  var UNITS = [
    { label: 'pt', factor: 1 },
    { label: 'px', factor: 1 },
    { label: 'mm', factor: 72 / 25.4 },
    { label: 'cm', factor: 72 / 2.54 },
    { label: 'in', factor: 72 },
    { label: 'pc', factor: 12 }
  ];

  var MODES = [
    { id: 'move-gap', label: 'Move gap (resize objects on both sides)',
      hint: 'InDesign: plain drag. The gap keeps its width and slides; objects on both sides are resized to follow it.' },
    { id: 'resize-gap', label: 'Resize gap (resize objects on both sides)',
      hint: 'InDesign: Ctrl/Cmd+drag. The gap gets a new width; objects on both sides are resized to make room.' },
    { id: 'move-objects', label: 'Move objects with gap',
      hint: 'InDesign: Alt/Opt+drag. The gap and the objects on both sides move together. Nothing is resized.' },
    { id: 'resize-move', label: 'Resize gap by moving objects',
      hint: 'InDesign: Ctrl+Alt / Cmd+Opt+drag. The gap gets a new width; objects on both sides are moved apart or together.' }
  ];

  // ------------------------------------------------------------ geometry utils

  // Internal rectangles use y pointing DOWN so both axes behave the same:
  //   { x1, y1, x2, y2 }  with x1 <= x2 and y1 (top) <= y2 (bottom)
  function rectFromBounds(b) {
    return { x1: b[0], y1: -b[1], x2: b[2], y2: -b[3] };
  }

  // Project a rect onto an axis: s/e = start/end on the axis, cs/ce on the other
  function ax(rect, axis) {
    if (axis === 'x') return { s: rect.x1, e: rect.x2, cs: rect.y1, ce: rect.y2 };
    return { s: rect.y1, e: rect.y2, cs: rect.x1, ce: rect.x2 };
  }

  function contains(arr, v) {
    for (var i = 0; i < arr.length; i++) if (arr[i] === v) return true;
    return false;
  }

  function addUnique(arr, v) {
    if (!contains(arr, v)) arr.push(v);
  }

  function round(v, places) {
    var m = Math.pow(10, places);
    return Math.round(v * m) / m;
  }

  // ----------------------------------------------------------- item helpers

  // The topmost item of a clipping group is its mask. Scripting bounds for a
  // clipped group can include content hidden by the mask, so the mask is what
  // we measure (and, optionally, what we resize - like an InDesign frame).
  function clipMaskOf(item) {
    try {
      if (item.typename !== 'GroupItem' || !item.clipped) return null;
      var n = item.pageItems.length;
      for (var i = 0; i < n; i++) {
        var it = item.pageItems[i];
        if (it.typename === 'PathItem' && it.clipping) return it;
        if (it.typename === 'CompoundPathItem' && it.pathItems.length && it.pathItems[0].clipping) return it;
      }
      return n ? item.pageItems[0] : null;
    } catch (e) {
      return null;
    }
  }

  function isAreaText(item) {
    try {
      return item.typename === 'TextFrame' && item.kind === TextType.AREATEXT;
    } catch (e) {
      return false;
    }
  }

  function measure(item, boundsMode) {
    var target = clipMaskOf(item) || item;
    var b = (boundsMode === 'visible') ? target.visibleBounds : target.geometricBounds;
    return rectFromBounds(b);
  }

  function geometricRect(item) {
    var target = clipMaskOf(item) || item;
    return rectFromBounds(target.geometricBounds);
  }

  function describe(item) {
    var nm = '';
    try { nm = item.name; } catch (e) {}
    if (nm) return nm;
    var t = item.typename;
    if (t === 'TextFrame') {
      try {
        var c = String(item.contents).replace(/\s+/g, ' ');
        if (c.length > 18) c = c.substr(0, 18) + '...';
        if (c) return 'Text "' + c + '"';
      } catch (e2) {}
      return 'Text';
    }
    if (t === 'GroupItem') {
      var clipped = false;
      try { clipped = item.clipped; } catch (e3) {}
      return clipped ? 'Clipping group' : 'Group';
    }
    var names = {
      PathItem: 'Path', CompoundPathItem: 'Compound path', PlacedItem: 'Placed image',
      RasterItem: 'Image', SymbolItem: 'Symbol', MeshItem: 'Mesh', PluginItem: 'Plug-in object',
      LegacyTextItem: 'Legacy text', GraphItem: 'Graph', NonNativeItem: 'Non-native object'
    };
    return names[t] || t || 'Object';
  }

  function translateItem(item, axis, d) {
    if (Math.abs(d) < 1e-6) return;
    if (axis === 'x') item.translate(d, 0, true, true, true, true);
    else item.translate(0, -d, true, true, true, true);   // internal y is down, Illustrator y is up
  }

  // Resize an area text frame's path so the type reflows instead of scaling.
  function setTextFrameExtent(tf, axis, newS, newE, opts) {
    try {
      var tp = tf.textPath;
      var frame = { x1: tp.left, y1: -tp.top, x2: tp.left + tp.width, y2: -tp.top + tp.height };
      var F = ax(frame, axis);
      var M = ax(measure(tf, opts.boundsMode), axis);
      var padS = F.s - M.s, padE = M.e - F.e;
      var tS = newS + padS, tE = newE - padE;
      var size = Math.max(tE - tS, 0.01);
      if (axis === 'x') {
        tp.width = size;
        tp.left = tS;
      } else {
        tp.height = size;
        tp.top = -tS;
      }
      return true;
    } catch (e) {
      return false;
    }
  }

  // Make an item span [newS, newE] along an axis (in the chosen bounds mode).
  // Strokes are never scaled; position is corrected after scaling so the
  // result is exact regardless of how Illustrator anchors the resize.
  function setExtent(item, axis, newS, newE, opts) {
    if (isAreaText(item) && setTextFrameExtent(item, axis, newS, newE, opts)) return;

    var mask = clipMaskOf(item);
    var target = (mask && opts.cropClips) ? mask : item;

    var G = ax(geometricRect(item), axis);
    var M = ax(measure(item, opts.boundsMode), axis);
    var padS = G.s - M.s, padE = M.e - G.e;       // stroke allowance outside the geometric bounds
    var tS = newS + padS, tE = newE - padE;
    var geomSize = G.e - G.s;
    var newGeom = Math.max(tE - tS, 0.01);

    if (geomSize > 0.001) {
      var pct = newGeom / geomSize * 100;
      if (Math.abs(pct - 100) > 1e-7) {
        if (axis === 'x') target.resize(pct, 100, true, true, true, true, 100, Transformation.TOPLEFT);
        else target.resize(100, pct, true, true, true, true, 100, Transformation.TOPLEFT);
      }
    }
    var G2 = ax(geometricRect(item), axis);
    translateItem(target, axis, tS - G2.s);
  }

  // ------------------------------------------------------------- gap finding

  // entries: [{ item, name, rect }]
  // Returns gaps: { axis, start, end, before: [idx], after: [idx], pairs: [{a, b, start, end}] }
  function detectGaps(entries, axis) {
    var n = entries.length, i, j, k;
    var pairs = [];
    for (i = 0; i < n; i++) {
      for (j = 0; j < n; j++) {
        if (i === j) continue;
        var A = ax(entries[i].rect, axis), B = ax(entries[j].rect, axis);
        if (A.e > B.s + EPS) continue;                   // A must end before (or touch) B
        var cs = Math.max(A.cs, B.cs), ce = Math.min(A.ce, B.ce);
        if (ce - cs <= EPS) continue;                    // must face each other across the gap
        var blocked = false;
        for (k = 0; k < n && !blocked; k++) {
          if (k === i || k === j) continue;
          var C = ax(entries[k].rect, axis);
          if (C.s < B.s - EPS && C.e > A.e + EPS && C.cs < ce - EPS && C.ce > cs + EPS) blocked = true;
        }
        if (blocked) continue;
        pairs.push({ a: i, b: j, start: A.e, end: B.s, cs: cs, ce: ce });
      }
    }
    pairs.sort(function (p, q) { return (p.start - q.start) || (p.end - q.end) || (p.cs - q.cs); });

    var gaps = [];
    for (i = 0; i < pairs.length; i++) {
      var pr = pairs[i], g = null;
      for (j = 0; j < gaps.length; j++) {
        if (Math.abs(gaps[j].start - pr.start) <= ALIGN_TOL && Math.abs(gaps[j].end - pr.end) <= ALIGN_TOL) {
          g = gaps[j];
          break;
        }
      }
      if (!g) {
        g = { axis: axis, start: pr.start, end: pr.end, before: [], after: [], pairs: [] };
        gaps.push(g);
      }
      g.pairs.push(pr);
      addUnique(g.before, pr.a);
      addUnique(g.after, pr.b);
      g.start = Math.max(g.start, pr.start);   // clear space = latest "before" edge ...
      g.end = Math.min(g.end, pr.end);         // ... to earliest "after" edge
    }
    return gaps;
  }

  function detectAllGaps(entries, direction) {
    var gaps = [];
    if (direction !== 'y') gaps = gaps.concat(detectGaps(entries, 'x'));
    if (direction !== 'x') gaps = gaps.concat(detectGaps(entries, 'y'));
    return gaps;
  }

  // ---------------------------------------------------------------- planning

  // Returns { resizes: [{idx, newS, newE}], moves: [{idx, d}], clamped, scale }
  //   mode   : one of MODES[].id
  //   amount : move distance (move modes) or new gap width (resize modes), in pt
  //   anchor : 'start' | 'center' | 'end'  (resize modes only)
  //   pair   : index into gap.pairs, or -1 for every object along the gap
  function planOperation(gap, entries, mode, amount, anchor, pair) {
    var before = gap.before, after = gap.after;
    if (pair >= 0 && pair < gap.pairs.length) {
      before = [gap.pairs[pair].a];
      after = [gap.pairs[pair].b];
    }
    // an object cannot sit on both sides of one gap
    var cleanBefore = [], cleanAfter = [], i;
    for (i = 0; i < before.length; i++) if (!contains(after, before[i])) cleanBefore.push(before[i]);
    for (i = 0; i < after.length; i++) if (!contains(before, after[i])) cleanAfter.push(after[i]);
    before = cleanBefore;
    after = cleanAfter;

    var width = gap.end - gap.start;
    var dBefore = 0, dAfter = 0;     // shift of the before-items' END edge / after-items' START edge (resize)
    var mBefore = 0, mAfter = 0;     // translation of before-items / after-items (move)
    var g;

    if (mode === 'move-gap') {
      dBefore = amount; dAfter = amount;
    } else if (mode === 'resize-gap') {
      g = Math.max(amount, 0) - width;
      if (anchor === 'start') dAfter = g;
      else if (anchor === 'end') dBefore = -g;
      else { dBefore = -g / 2; dAfter = g / 2; }
    } else if (mode === 'move-objects') {
      mBefore = amount; mAfter = amount;
    } else if (mode === 'resize-move') {
      g = Math.max(amount, 0) - width;
      if (anchor === 'start') mAfter = g;
      else if (anchor === 'end') mBefore = -g;
      else { mBefore = -g / 2; mAfter = g / 2; }
    }

    // Never shrink an object below MIN_SIZE: scale the whole operation down if needed.
    var t = 1, size, r;
    for (i = 0; i < before.length && dBefore < 0; i++) {
      r = ax(entries[before[i]].rect, gap.axis); size = r.e - r.s;
      t = Math.min(t, Math.max(0, (size - MIN_SIZE) / -dBefore));
    }
    for (i = 0; i < after.length && dAfter > 0; i++) {
      r = ax(entries[after[i]].rect, gap.axis); size = r.e - r.s;
      t = Math.min(t, Math.max(0, (size - MIN_SIZE) / dAfter));
    }
    var clamped = t < 1;
    dBefore *= t; dAfter *= t;

    var plan = { resizes: [], moves: [], clamped: clamped, scale: t, axis: gap.axis };
    for (i = 0; i < before.length; i++) {
      r = ax(entries[before[i]].rect, gap.axis);
      if (dBefore !== 0) plan.resizes.push({ idx: before[i], newS: r.s, newE: r.e + dBefore });
      if (mBefore !== 0) plan.moves.push({ idx: before[i], d: mBefore });
    }
    for (i = 0; i < after.length; i++) {
      r = ax(entries[after[i]].rect, gap.axis);
      if (dAfter !== 0) plan.resizes.push({ idx: after[i], newS: r.s + dAfter, newE: r.e });
      if (mAfter !== 0) plan.moves.push({ idx: after[i], d: mAfter });
    }
    return plan;
  }

  function snapshot(plan, entries) {
    var shot = [], i, idx, seen = [];
    var all = plan.resizes.concat(plan.moves);
    for (i = 0; i < all.length; i++) {
      idx = all[i].idx;
      if (contains(seen, idx)) continue;
      seen.push(idx);
      shot.push({ item: entries[idx].item, rect: entries[idx].rect });
    }
    return shot;
  }

  function applyPlan(plan, entries, opts) {
    var i;
    for (i = 0; i < plan.resizes.length; i++) {
      var rz = plan.resizes[i];
      setExtent(entries[rz.idx].item, plan.axis, rz.newS, rz.newE, opts);
    }
    for (i = 0; i < plan.moves.length; i++) {
      var mv = plan.moves[i];
      translateItem(entries[mv.idx].item, plan.axis, mv.d);
    }
  }

  function restoreSnapshot(shot, opts) {
    for (var i = 0; i < shot.length; i++) {
      var r = shot[i].rect;
      setExtent(shot[i].item, 'x', r.x1, r.x2, opts);
      setExtent(shot[i].item, 'y', r.y1, r.y2, opts);
    }
  }

  // ----------------------------------------------------------------- document

  function collectEntries(doc, boundsMode) {
    var sel = doc.selection, entries = [];
    if (!sel || !sel.length) return entries;
    for (var i = 0; i < sel.length; i++) {
      var it = sel[i];
      if (!it || !it.typename || it.typename === 'TextRange') continue;
      try {
        entries.push({ item: it, name: describe(it), rect: measure(it, boundsMode) });
      } catch (e) {}
    }
    return entries;
  }

  function unitIndexForDocument(doc) {
    var ru = null;
    try { ru = doc.rulerUnits; } catch (e) {}
    var map = {};
    try {
      map[RulerUnits.Points] = 0;
      map[RulerUnits.Pixels] = 1;
      map[RulerUnits.Millimeters] = 2;
      map[RulerUnits.Centimeters] = 3;
      map[RulerUnits.Inches] = 4;
      map[RulerUnits.Picas] = 5;
    } catch (e2) {}
    var idx = (ru !== null && map[ru] !== undefined) ? map[ru] : 0;
    return idx;
  }

  // ---------------------------------------------------------------------- UI

  function buildDialog(doc) {
    var state = {
      boundsMode: 'geometric',
      cropClips: true,
      direction: 'both',
      unit: UNITS[unitIndexForDocument(doc)],
      entries: [],
      gaps: [],
      undoStack: [],
      mode: MODES[0].id
    };
    var opts = function () { return { boundsMode: state.boundsMode, cropClips: state.cropClips }; };

    var dlg = new Window('dialog', 'Gap Tool');
    dlg.orientation = 'column';
    dlg.alignChildren = ['fill', 'top'];
    dlg.spacing = 10;
    dlg.margins = 14;

    // --- gaps panel
    var gapPanel = dlg.add('panel', undefined, 'Gaps in the selection');
    gapPanel.orientation = 'column';
    gapPanel.alignChildren = ['fill', 'top'];
    gapPanel.margins = [12, 16, 12, 12];

    var scanRow = gapPanel.add('group');
    scanRow.orientation = 'row';
    scanRow.add('statictext', undefined, 'Direction:');
    var dirDrop = scanRow.add('dropdownlist', undefined, ['Both', 'Horizontal (left / right)', 'Vertical (above / below)']);
    dirDrop.selection = 0;
    scanRow.add('statictext', undefined, '   Bounds:');
    var boundsDrop = scanRow.add('dropdownlist', undefined, ['Geometric', 'Visible (include strokes)']);
    boundsDrop.selection = 0;
    var rescanBtn = scanRow.add('button', undefined, 'Rescan selection');

    var list = gapPanel.add('listbox', undefined, [], {
      numberOfColumns: 4, showHeaders: true,
      columnTitles: ['Direction', 'Gap', 'Objects before (left / above)', 'Objects after (right / below)'],
      columnWidths: [150, 70, 190, 190]
    });
    list.preferredSize = [620, 150];

    var pairRow = gapPanel.add('group');
    pairRow.orientation = 'row';
    var pairCheck = pairRow.add('checkbox', undefined, 'Only the two nearest objects (InDesign: Shift)');
    var pairDrop = pairRow.add('dropdownlist', undefined, []);
    pairDrop.preferredSize = [300, -1];
    pairDrop.enabled = false;

    // --- action panel
    var actPanel = dlg.add('panel', undefined, 'Action');
    actPanel.orientation = 'column';
    actPanel.alignChildren = ['fill', 'top'];
    actPanel.margins = [12, 16, 12, 12];

    var radios = [];
    for (var m = 0; m < MODES.length; m++) {
      radios.push(actPanel.add('radiobutton', undefined, MODES[m].label));
    }
    radios[0].value = true;
    var hint = actPanel.add('statictext', undefined, MODES[0].hint, { multiline: true });
    hint.preferredSize = [600, 30];

    var valueRow = actPanel.add('group');
    valueRow.orientation = 'row';
    var valueLabel = valueRow.add('statictext', undefined, 'Move gap by:');
    valueLabel.preferredSize = [110, -1];
    var valueEdit = valueRow.add('edittext', undefined, '0');
    valueEdit.characters = 10;
    var unitDrop = valueRow.add('dropdownlist', undefined, []);
    for (var u = 0; u < UNITS.length; u++) unitDrop.add('item', UNITS[u].label);
    unitDrop.selection = unitIndexForDocument(doc);
    var signNote = valueRow.add('statictext', undefined, '');
    signNote.preferredSize = [260, -1];

    var anchorRow = actPanel.add('group');
    anchorRow.orientation = 'row';
    var anchorLabel = anchorRow.add('statictext', undefined, 'Keep fixed:');
    anchorLabel.preferredSize = [110, -1];
    var anchorDrop = anchorRow.add('dropdownlist', undefined, ['Centre of gap', 'Start edge (left / top)', 'End edge (right / bottom)']);
    anchorDrop.selection = 0;
    anchorRow.enabled = false;

    var clipCheck = actPanel.add('checkbox', undefined, 'Resize only the mask of clipping groups (crop, like an InDesign frame)');
    clipCheck.value = true;

    // --- buttons
    var btnRow = dlg.add('group');
    btnRow.orientation = 'row';
    btnRow.alignment = ['fill', 'top'];
    var status = btnRow.add('statictext', undefined, '');
    status.alignment = ['fill', 'center'];
    status.preferredSize = [320, -1];
    var undoBtn = btnRow.add('button', undefined, 'Undo');
    undoBtn.enabled = false;
    var applyBtn = btnRow.add('button', undefined, 'Apply');
    var closeBtn = btnRow.add('button', undefined, 'Close', { name: 'cancel' });

    // ------------------------------------------------------------ behaviour

    function fmt(pt) { return String(round(pt / state.unit.factor, 3)); }
    function parsePt(txt) {
      var v = parseFloat(String(txt).replace(',', '.'));
      if (isNaN(v)) return null;
      return v * state.unit.factor;
    }
    function names(idxs) {
      var out = [];
      for (var i = 0; i < idxs.length; i++) out.push(state.entries[idxs[i]].name);
      return out.join(', ');
    }
    function currentGap() {
      return (list.selection && list.selection.index >= 0) ? state.gaps[list.selection.index] : null;
    }
    function currentMode() {
      for (var i = 0; i < radios.length; i++) if (radios[i].value) return MODES[i].id;
      return MODES[0].id;
    }
    function isResizeMode(mode) { return mode === 'resize-gap' || mode === 'resize-move'; }
    function anchorId() {
      var i = anchorDrop.selection ? anchorDrop.selection.index : 0;
      return ['center', 'start', 'end'][i];
    }

    function setStatus(text) { status.text = text; }

    function refreshPairs() {
      pairDrop.removeAll();
      var gap = currentGap();
      if (gap) {
        for (var i = 0; i < gap.pairs.length; i++) {
          var p = gap.pairs[i];
          pairDrop.add('item', state.entries[p.a].name + '  ->  ' + state.entries[p.b].name +
            '  (' + fmt(p.end - p.start) + ' ' + state.unit.label + ')');
        }
        if (gap.pairs.length) pairDrop.selection = 0;
      }
      pairDrop.enabled = pairCheck.value && !!gap && gap.pairs.length > 0;
    }

    function refreshValueField() {
      var gap = currentGap(), mode = currentMode();
      var vertical = gap && gap.axis === 'y';
      if (isResizeMode(mode)) {
        valueLabel.text = 'New gap width:';
        valueEdit.text = gap ? fmt(gap.end - gap.start) : '';
        signNote.text = '';
        anchorRow.enabled = true;
      } else {
        valueLabel.text = (mode === 'move-gap') ? 'Move gap by:' : 'Move objects by:';
        valueEdit.text = '0';
        signNote.text = vertical ? '(positive = down, negative = up)' : '(positive = right, negative = left)';
        anchorRow.enabled = false;
      }
    }

    function rescan(keepGap) {
      var prev = keepGap ? currentGap() : null;
      state.entries = collectEntries(doc, state.boundsMode);
      state.gaps = detectAllGaps(state.entries, state.direction);
      list.removeAll();
      var selectIdx = state.gaps.length ? 0 : -1;
      for (var i = 0; i < state.gaps.length; i++) {
        var g = state.gaps[i];
        var row = list.add('item', g.axis === 'x' ? 'Horizontal (left / right)' : 'Vertical (above / below)');
        row.subItems[0].text = fmt(g.end - g.start) + ' ' + state.unit.label;
        row.subItems[1].text = names(g.before);
        row.subItems[2].text = names(g.after);
        if (prev && prev.axis === g.axis && sameSet(prev.before, g.before) && sameSet(prev.after, g.after)) selectIdx = i;
      }
      if (selectIdx >= 0) list.selection = selectIdx;
      refreshPairs();
      refreshValueField();
      if (state.entries.length < 2) setStatus('Select at least two objects, then click "Rescan selection".');
      else if (!state.gaps.length) setStatus('No gaps found between the ' + state.entries.length + ' selected objects.');
      else setStatus(state.gaps.length + ' gap' + (state.gaps.length === 1 ? '' : 's') + ' found between ' + state.entries.length + ' objects.');
    }

    function sameSet(a, b) {
      if (a.length !== b.length) return false;
      for (var i = 0; i < a.length; i++) if (!contains(b, a[i])) return false;
      return true;
    }

    function apply() {
      var gap = currentGap();
      if (!gap) { setStatus('Pick a gap in the list first.'); return; }
      var mode = currentMode();
      var amount = parsePt(valueEdit.text);
      if (amount === null) { setStatus('Enter a number.'); return; }
      if (isResizeMode(mode) && amount < 0) { setStatus('A gap cannot be narrower than 0.'); return; }
      var pair = (pairCheck.value && pairDrop.selection) ? pairDrop.selection.index : -1;

      var plan = planOperation(gap, state.entries, mode, amount, anchorId(), pair);
      if (!plan.resizes.length && !plan.moves.length) { setStatus('Nothing to change.'); return; }

      var shot = snapshot(plan, state.entries);
      try {
        applyPlan(plan, state.entries, opts());
      } catch (e) {
        setStatus('Could not apply: ' + e);
        return;
      }
      state.undoStack.push(shot);
      undoBtn.enabled = true;
      try { app.redraw(); } catch (e2) {}
      rescan(true);
      if (plan.clamped) setStatus('Applied, but limited so no object became smaller than ' + MIN_SIZE + ' pt.');
      else setStatus('Applied.');
    }

    function undo() {
      if (!state.undoStack.length) return;
      var shot = state.undoStack.pop();
      try {
        restoreSnapshot(shot, opts());
      } catch (e) {
        setStatus('Could not undo: ' + e);
      }
      undoBtn.enabled = state.undoStack.length > 0;
      try { app.redraw(); } catch (e2) {}
      rescan(true);
      setStatus('Undone.');
    }

    // --- wiring
    dirDrop.onChange = function () {
      state.direction = ['both', 'x', 'y'][dirDrop.selection.index];
      rescan(false);
    };
    boundsDrop.onChange = function () {
      state.boundsMode = boundsDrop.selection.index === 1 ? 'visible' : 'geometric';
      rescan(true);
    };
    rescanBtn.onClick = function () { rescan(true); };
    list.onChange = function () { refreshPairs(); refreshValueField(); };
    pairCheck.onClick = function () { refreshPairs(); };
    for (var r = 0; r < radios.length; r++) {
      (function (i) {
        radios[i].onClick = function () { hint.text = MODES[i].hint; refreshValueField(); };
      })(r);
    }
    unitDrop.onChange = function () {
      var oldFactor = state.unit.factor;
      state.unit = UNITS[unitDrop.selection.index];
      var v = parseFloat(String(valueEdit.text).replace(',', '.'));
      if (!isNaN(v)) valueEdit.text = String(round(v * oldFactor / state.unit.factor, 3));
      rescan(true);
    };
    clipCheck.onClick = function () { state.cropClips = clipCheck.value; };
    applyBtn.onClick = apply;
    undoBtn.onClick = undo;
    closeBtn.onClick = function () { dlg.close(); };

    rescan(false);
    return dlg;
  }

  function main() {
    if (app.documents.length === 0) {
      alert('Gap Tool\n\nOpen a document and select two or more objects first.');
      return;
    }
    var doc = app.activeDocument;
    var sel = doc.selection;
    if (!sel || sel.length < 2) {
      alert('Gap Tool\n\nSelect two or more objects that have space between them, then run the script again.');
      return;
    }
    buildDialog(doc).show();
  }

  // Expose the core for the Node-based test harness (tests/run-tests.js).
  if (typeof $ !== 'undefined' && $.global && $.global.GAP_TOOL_TEST) {
    $.global.GapToolCore = {
      rectFromBounds: rectFromBounds, ax: ax, measure: measure, describe: describe,
      detectGaps: detectGaps, detectAllGaps: detectAllGaps, planOperation: planOperation,
      applyPlan: applyPlan, snapshot: snapshot, restoreSnapshot: restoreSnapshot,
      setExtent: setExtent, clipMaskOf: clipMaskOf, MIN_SIZE: MIN_SIZE
    };
  } else {
    main();
  }

})();
