// Node-based test harness for GapTool.jsx.
// Illustrator cannot run here, so the script's core is loaded with mock
// page items that mimic the Illustrator DOM calls the script relies on
// (geometricBounds / visibleBounds / resize / translate / textPath).
//
//   node tests/run-tests.js

'use strict';

var fs = require('fs');
var path = require('path');
var assert = require('assert');

// --- Illustrator globals the script touches ------------------------------
global.$ = { global: global };
global.GAP_TOOL_TEST = true;
global.Transformation = { TOPLEFT: 'TOPLEFT' };
global.TextType = { AREATEXT: 'AREATEXT', POINTTEXT: 'POINTTEXT' };
global.RulerUnits = { Points: 'pt', Pixels: 'px', Millimeters: 'mm', Centimeters: 'cm', Inches: 'in', Picas: 'pc' };
global.app = {};
global.alert = function () {};
global.Window = function () { throw new Error('UI should not be built in tests'); };

var src = fs.readFileSync(path.join(__dirname, '..', 'GapTool.jsx'), 'utf8');
src = src.replace(/^#target.*$/m, '');
new Function(src)();                       // eslint-disable-line no-new-func
var core = global.GapToolCore;
assert(core, 'GapToolCore was not exported');

// --- mock page items -----------------------------------------------------
// Illustrator bounds: [left, top, right, bottom], y up.
function MockPath(name, left, top, width, height, stroke) {
  this.typename = 'PathItem';
  this.name = name;
  this.l = left; this.t = top; this.w = width; this.h = height;
  this.stroke = stroke || 0;
  this.clipping = false;
}
Object.defineProperty(MockPath.prototype, 'geometricBounds', {
  get: function () { return [this.l, this.t, this.l + this.w, this.t - this.h]; }
});
Object.defineProperty(MockPath.prototype, 'visibleBounds', {
  get: function () {
    var s = this.stroke / 2;
    return [this.l - s, this.t + s, this.l + this.w + s, this.t - this.h - s];
  }
});
MockPath.prototype.resize = function (px, py, a, b, c, d, lineWidths, about) {
  assert.strictEqual(about, 'TOPLEFT');
  assert.strictEqual(lineWidths, 100, 'strokes must not be scaled');
  this.w *= px / 100;
  this.h *= py / 100;
};
MockPath.prototype.translate = function (dx, dy) { this.l += dx; this.t += dy; };

function MockClipGroup(name, maskPath, contentPath) {
  this.typename = 'GroupItem';
  this.name = name;
  this.clipped = true;
  maskPath.clipping = true;
  this.pageItems = [maskPath, contentPath];
}
Object.defineProperty(MockClipGroup.prototype, 'geometricBounds', {
  get: function () {     // Illustrator reports the union, including hidden content
    var m = this.pageItems[0].geometricBounds, c = this.pageItems[1].geometricBounds;
    return [Math.min(m[0], c[0]), Math.max(m[1], c[1]), Math.max(m[2], c[2]), Math.min(m[3], c[3])];
  }
});
Object.defineProperty(MockClipGroup.prototype, 'visibleBounds', {
  get: function () { return this.geometricBounds; }
});
MockClipGroup.prototype.resize = function (px, py) {
  for (var i = 0; i < this.pageItems.length; i++) this.pageItems[i].resize(px, py, 1, 1, 1, 1, 100, 'TOPLEFT');
};
MockClipGroup.prototype.translate = function (dx, dy) {
  for (var i = 0; i < this.pageItems.length; i++) this.pageItems[i].translate(dx, dy);
};

function MockAreaText(name, left, top, width, height) {
  this.typename = 'TextFrame';
  this.name = name;
  this.kind = 'AREATEXT';
  this.contents = 'Lorem ipsum dolor sit amet';
  this.scaled = false;
  var self = this;
  this.textPath = { left: left, top: top, width: width, height: height };
  Object.defineProperty(this, 'geometricBounds', {
    get: function () { var p = self.textPath; return [p.left, p.top, p.left + p.width, p.top - p.height]; }
  });
  Object.defineProperty(this, 'visibleBounds', { get: function () { return self.geometricBounds; } });
}
MockAreaText.prototype.resize = function () { this.scaled = true; };
MockAreaText.prototype.translate = function (dx, dy) { this.textPath.left += dx; this.textPath.top += dy; };

function entriesFor(items, boundsMode) {
  var out = [];
  for (var i = 0; i < items.length; i++) {
    out.push({ item: items[i], name: core.describe(items[i]), rect: core.measure(items[i], boundsMode || 'geometric') });
  }
  return out;
}
function near(a, b, msg) { assert(Math.abs(a - b) < 1e-6, (msg || '') + ' expected ' + b + ' got ' + a); }
function gapOf(items, axis, boundsMode) {
  var e = entriesFor(items, boundsMode);
  var gaps = core.detectGaps(e, axis);
  return { entries: e, gaps: gaps };
}
var OPTS = { boundsMode: 'geometric', cropClips: true };

var passed = 0;
function test(name, fn) {
  try { fn(); passed++; console.log('  ok   ' + name); }
  catch (e) { console.log('  FAIL ' + name + '\n       ' + (e.stack || e)); process.exitCode = 1; }
}

console.log('GapTool.jsx core tests');

// ---------------------------------------------------------------- detection
test('two boxes side by side form one horizontal gap', function () {
  var r = gapOf([new MockPath('A', 0, 100, 100, 100), new MockPath('B', 120, 100, 100, 100)], 'x');
  assert.strictEqual(r.gaps.length, 1);
  var g = r.gaps[0];
  near(g.start, 100); near(g.end, 120);
  assert.deepStrictEqual(g.before, [0]); assert.deepStrictEqual(g.after, [1]);
  assert.strictEqual(core.detectGaps(r.entries, 'y').length, 0, 'no vertical gap');
});

test('a 2x2 grid yields one horizontal and one vertical gap, each spanning two pairs', function () {
  var items = [
    new MockPath('TL', 0, 200, 100, 80), new MockPath('TR', 120, 200, 100, 80),
    new MockPath('BL', 0, 100, 100, 80), new MockPath('BR', 120, 100, 100, 80)
  ];
  var gaps = core.detectAllGaps(entriesFor(items), 'both');
  assert.strictEqual(gaps.length, 2);
  var gx = gaps[0], gy = gaps[1];
  assert.strictEqual(gx.axis, 'x'); assert.strictEqual(gx.pairs.length, 2);
  assert.deepStrictEqual(gx.before.slice().sort(), [0, 2]); assert.deepStrictEqual(gx.after.slice().sort(), [1, 3]);
  assert.strictEqual(gy.axis, 'y'); assert.strictEqual(gy.pairs.length, 2);
  near(gy.start, -120); near(gy.end, -100);   // internal y is down: TL bottom at y=120 -> -120
});

test('three objects in a row give two gaps, not an A->C gap across B', function () {
  var r = gapOf([new MockPath('A', 0, 100, 50, 50), new MockPath('B', 60, 100, 50, 50), new MockPath('C', 130, 100, 50, 50)], 'x');
  assert.strictEqual(r.gaps.length, 2);
  near(r.gaps[0].end - r.gaps[0].start, 10);
  near(r.gaps[1].end - r.gaps[1].start, 20);
});

test('objects that do not face each other produce no gap', function () {
  var r = gapOf([new MockPath('A', 0, 100, 50, 50), new MockPath('B', 100, 300, 50, 50)], 'x');
  assert.strictEqual(r.gaps.length, 0);
});

test('visible bounds mode measures gap between strokes', function () {
  var r = gapOf([new MockPath('A', 0, 100, 100, 100, 4), new MockPath('B', 120, 100, 100, 100, 4)], 'x', 'visible');
  near(r.gaps[0].end - r.gaps[0].start, 16);
});

// ----------------------------------------------------------------- planning
test('move gap: resizes objects on both sides, gap width unchanged', function () {
  var items = [new MockPath('A', 0, 100, 100, 100), new MockPath('B', 120, 100, 100, 100)];
  var r = gapOf(items, 'x');
  var plan = core.planOperation(r.gaps[0], r.entries, 'move-gap', 15, 'center', -1);
  core.applyPlan(plan, r.entries, OPTS);
  near(items[0].l, 0); near(items[0].w, 115, 'A grows');
  near(items[1].l, 135); near(items[1].w, 85, 'B shrinks');
  var after = gapOf(items, 'x').gaps[0];
  near(after.end - after.start, 20, 'gap width kept');
  near(after.start, 115, 'gap moved');
});

test('resize gap about centre: both neighbours resize, centre stays put', function () {
  var items = [new MockPath('A', 0, 100, 100, 100), new MockPath('B', 120, 100, 100, 100)];
  var r = gapOf(items, 'x');
  var plan = core.planOperation(r.gaps[0], r.entries, 'resize-gap', 40, 'center', -1);
  core.applyPlan(plan, r.entries, OPTS);
  near(items[0].w, 90); near(items[1].l, 130); near(items[1].w, 90);
  var after = gapOf(items, 'x').gaps[0];
  near(after.end - after.start, 40); near((after.start + after.end) / 2, 110);
});

test('resize gap keeping the start edge: only objects after the gap resize', function () {
  var items = [new MockPath('A', 0, 100, 100, 100), new MockPath('B', 120, 100, 100, 100)];
  var r = gapOf(items, 'x');
  core.applyPlan(core.planOperation(r.gaps[0], r.entries, 'resize-gap', 10, 'start', -1), r.entries, OPTS);
  near(items[0].w, 100); near(items[1].l, 110); near(items[1].w, 110);
});

test('move objects with gap: everything translates, nothing resizes', function () {
  var items = [new MockPath('A', 0, 100, 100, 100), new MockPath('B', 120, 100, 100, 100)];
  var r = gapOf(items, 'x');
  core.applyPlan(core.planOperation(r.gaps[0], r.entries, 'move-objects', -30, 'center', -1), r.entries, OPTS);
  near(items[0].l, -30); near(items[0].w, 100); near(items[1].l, 90); near(items[1].w, 100);
});

test('resize gap by moving objects', function () {
  var items = [new MockPath('A', 0, 100, 100, 100), new MockPath('B', 120, 100, 100, 100)];
  var r = gapOf(items, 'x');
  core.applyPlan(core.planOperation(r.gaps[0], r.entries, 'resize-move', 60, 'center', -1), r.entries, OPTS);
  near(items[0].l, -20); near(items[0].w, 100); near(items[1].l, 140); near(items[1].w, 100);
});

test('vertical gap: positive move goes down (Illustrator y decreases)', function () {
  var items = [new MockPath('Top', 0, 200, 100, 80), new MockPath('Bottom', 0, 100, 100, 80)];
  var r = gapOf(items, 'y');
  near(r.gaps[0].end - r.gaps[0].start, 20);
  core.applyPlan(core.planOperation(r.gaps[0], r.entries, 'move-gap', 10, 'center', -1), r.entries, OPTS);
  near(items[0].t, 200); near(items[0].h, 90, 'top object grows downward');
  near(items[1].t, 90); near(items[1].h, 70, 'bottom object shrinks from the top');
});

test('only the two nearest objects (Shift): other pairs along the gap are untouched', function () {
  var items = [
    new MockPath('TL', 0, 200, 100, 80), new MockPath('TR', 120, 200, 100, 80),
    new MockPath('BL', 0, 100, 100, 80), new MockPath('BR', 120, 100, 100, 80)
  ];
  var r = gapOf(items, 'x');
  var g = r.gaps[0];
  var pairIdx = -1;
  for (var i = 0; i < g.pairs.length; i++) if (g.pairs[i].a === 2 && g.pairs[i].b === 3) pairIdx = i;
  assert(pairIdx >= 0, 'BL->BR pair present');
  core.applyPlan(core.planOperation(g, r.entries, 'move-gap', 10, 'center', pairIdx), r.entries, OPTS);
  near(items[0].w, 100); near(items[1].l, 120);          // top row unchanged
  near(items[2].w, 110); near(items[3].l, 130);          // bottom row moved
});

test('objects are never shrunk below the minimum size (operation is clamped)', function () {
  var items = [new MockPath('A', 0, 100, 100, 100), new MockPath('B', 120, 100, 20, 100)];
  var r = gapOf(items, 'x');
  var plan = core.planOperation(r.gaps[0], r.entries, 'move-gap', 50, 'center', -1);
  assert.strictEqual(plan.clamped, true);
  core.applyPlan(plan, r.entries, OPTS);
  near(items[1].w, core.MIN_SIZE); near(items[0].w, 119);
});

// ---------------------------------------------------- strokes, clips, text
test('strokes are not scaled and visible-bounds targets are hit exactly', function () {
  var items = [new MockPath('A', 0, 100, 100, 100, 4), new MockPath('B', 120, 100, 100, 100, 4)];
  var r = gapOf(items, 'x', 'visible');
  var plan = core.planOperation(r.gaps[0], r.entries, 'resize-gap', 30, 'center', -1);
  core.applyPlan(plan, r.entries, { boundsMode: 'visible', cropClips: true });
  near(items[0].stroke, 4); near(items[1].stroke, 4);
  var after = gapOf(items, 'x', 'visible').gaps[0];
  near(after.end - after.start, 30);
  near(items[0].w, 93, 'geometric width = visible width - stroke');
});

test('clipping groups are measured by their mask and cropped rather than scaled', function () {
  var mask = new MockPath('mask', 100, 100, 100, 100);
  var photo = new MockPath('photo', 50, 150, 300, 300);        // bigger than the mask
  var clip = new MockClipGroup('Clip', mask, photo);
  var items = [new MockPath('A', 0, 100, 80, 100), clip];
  var r = gapOf(items, 'x');
  assert.strictEqual(r.gaps.length, 1);
  near(r.gaps[0].start, 80); near(r.gaps[0].end, 100, 'gap measured to the mask, not the hidden photo');
  core.applyPlan(core.planOperation(r.gaps[0], r.entries, 'resize-gap', 40, 'end', -1), r.entries, OPTS);
  near(mask.l, 100); near(mask.w, 100, 'mask untouched (end edge fixed)');
  near(items[0].w, 60, 'A shrinks');
  core.applyPlan(core.planOperation(gapOf(items, 'x').gaps[0], r.entries, 'resize-gap', 20, 'start', -1), r.entries, OPTS);
  near(mask.l, 80); near(mask.w, 120, 'mask grows leftwards');
  near(photo.l, 50); near(photo.w, 300, 'content is not scaled');
});

test('area text frames reflow (frame path resized) instead of scaling the type', function () {
  var tf = new MockAreaText('Body', 120, 100, 100, 100);
  var items = [new MockPath('A', 0, 100, 100, 100), tf];
  var r = gapOf(items, 'x');
  core.applyPlan(core.planOperation(r.gaps[0], r.entries, 'move-gap', 20, 'center', -1), r.entries, OPTS);
  assert.strictEqual(tf.scaled, false);
  near(tf.textPath.left, 140); near(tf.textPath.width, 80);
  assert(/^Text "Lorem/.test(core.describe(tf)) === false, 'named frame keeps its name');
  assert.strictEqual(core.describe(new MockAreaText('', 0, 0, 10, 10)), 'Text "Lorem ipsum dolor ..."');
});

// --------------------------------------------------------------------- undo
test('snapshot + restore returns objects to their original geometry', function () {
  var items = [new MockPath('A', 0, 100, 100, 100, 2), new MockPath('B', 120, 100, 100, 100)];
  var r = gapOf(items, 'x');
  var plan = core.planOperation(r.gaps[0], r.entries, 'resize-move', 80, 'center', -1);
  var shot = core.snapshot(plan, r.entries);
  core.applyPlan(plan, r.entries, OPTS);
  near(items[0].l, -30);
  core.restoreSnapshot(shot, OPTS);
  near(items[0].l, 0); near(items[0].w, 100); near(items[1].l, 120); near(items[1].w, 100);
});

console.log(process.exitCode ? 'some tests failed' : ('all ' + passed + ' tests passed'));
