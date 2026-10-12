// Unit tests for the SDK-free geometry core.
//   c++ -std=c++11 -I../Source GapGeometryTests.cpp -o gap_tests && ./gap_tests

#include "GapGeometry.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>

using namespace gaptool;

static int g_failures = 0;
static int g_tests = 0;

#define CHECK(cond) do { if (!(cond)) { std::printf("  FAIL %s:%d  %s\n", __FILE__, __LINE__, #cond); ++g_failures; } } while (0)
#define NEAR(a, b) do { double _a = (a), _b = (b); if (std::fabs(_a - _b) > 1e-6) { std::printf("  FAIL %s:%d  %s = %g, expected %g\n", __FILE__, __LINE__, #a, _a, _b); ++g_failures; } } while (0)
#define TEST(name) static void name(); struct name##_reg { name##_reg() { ++g_tests; std::printf("  run  %s\n", #name); name(); } } name##_inst; static void name()

static Rect box(double x, double y, double w, double h) { return makeRect(x, y, x + w, y + h); }

static std::vector<Rect> twoBoxes() {
    std::vector<Rect> v;
    v.push_back(box(0, 0, 100, 100));
    v.push_back(box(120, 0, 100, 100));
    return v;
}

static std::vector<Rect> grid2x2() {
    std::vector<Rect> v;
    v.push_back(box(0, 0, 100, 80));      // 0 top-left
    v.push_back(box(120, 0, 100, 80));    // 1 top-right
    v.push_back(box(0, 100, 100, 80));    // 2 bottom-left
    v.push_back(box(120, 100, 100, 80));  // 3 bottom-right
    return v;
}

static Config cfg;

TEST(gap_under_cursor_between_two_boxes) {
    Gap g = findGapAt(twoBoxes(), 110, 50, cfg);
    CHECK(g.valid);
    CHECK(g.axis == AxisX);
    NEAR(g.start, 100); NEAR(g.end, 120); NEAR(g.width(), 20);
    CHECK(g.before.size() == 1 && g.before[0] == 0);
    CHECK(g.after.size() == 1 && g.after[0] == 1);
    CHECK(g.nearestPair == 0);
}

TEST(no_gap_inside_an_object_or_outside_everything) {
    CHECK(!findGapAt(twoBoxes(), 50, 50, cfg).valid);
    CHECK(!findGapAt(twoBoxes(), 110, 300, cfg).valid);
    CHECK(!findGapAt(twoBoxes(), 400, 50, cfg).valid);
}

TEST(grid_gap_spans_every_aligned_object) {
    Gap g = findGapAt(grid2x2(), 110, 140, cfg);
    CHECK(g.valid);
    CHECK(g.axis == AxisX);
    CHECK(g.pairs.size() == 2);
    CHECK(g.before.size() == 2 && g.after.size() == 2);
    NEAR(g.crossMin, 0); NEAR(g.crossMax, 180);
    // nearest pair is the bottom row, where the cursor is
    CHECK(g.pairs[g.nearestPair].a == 2 && g.pairs[g.nearestPair].b == 3);

    Gap v = findGapAt(grid2x2(), 50, 90, cfg);
    CHECK(v.valid);
    CHECK(v.axis == AxisY);
    NEAR(v.start, 80); NEAR(v.end, 100);
    CHECK(v.pairs.size() == 2);
}

TEST(grid_intersection_prefers_the_narrower_gap) {
    std::vector<Rect> v = grid2x2();          // horizontal gap 20 wide, vertical gap 20 tall
    v[2] = box(0, 110, 100, 80);              // make the vertical gap 30 tall
    v[3] = box(120, 110, 100, 80);
    Gap g = findGapAt(v, 110, 95, cfg);       // cursor in the crossing
    CHECK(g.valid);
    CHECK(g.axis == AxisX);
}

TEST(objects_in_between_block_a_pair) {
    std::vector<Rect> v;
    v.push_back(box(0, 0, 50, 50));
    v.push_back(box(60, 0, 50, 50));
    v.push_back(box(130, 0, 50, 50));
    Gap g = findGapAt(v, 55, 25, cfg);
    CHECK(g.valid);
    NEAR(g.width(), 10);
    CHECK(g.pairs.size() == 1);
    Gap g2 = findGapAt(v, 120, 25, cfg);
    NEAR(g2.width(), 20);
}

TEST(move_gap_resizes_both_sides_and_keeps_width) {
    std::vector<Rect> v = twoBoxes();
    Gap g = findGapAt(v, 110, 50, cfg);
    Plan p = planDrag(g, v, MoveGap, 15, false, cfg);
    CHECK(!p.clamped);
    applyPlan(p, v);
    NEAR(v[0].x1, 0); NEAR(v[0].x2, 115);
    NEAR(v[1].x1, 135); NEAR(v[1].x2, 220);
    Gap g2 = findGapAt(v, 125, 50, cfg);
    NEAR(g2.width(), 20); NEAR(g2.start, 115);
}

TEST(resize_gap_is_symmetric_about_the_centre) {
    std::vector<Rect> v = twoBoxes();
    Gap g = findGapAt(v, 110, 50, cfg);
    applyPlan(planDrag(g, v, ResizeGap, 20, false, cfg), v);
    NEAR(v[0].x2, 90); NEAR(v[1].x1, 130);
    NEAR(v[0].x1, 0); NEAR(v[1].x2, 220);
}

TEST(move_objects_translates_without_resizing) {
    std::vector<Rect> v = twoBoxes();
    Gap g = findGapAt(v, 110, 50, cfg);
    applyPlan(planDrag(g, v, MoveObjects, -30, false, cfg), v);
    NEAR(v[0].x1, -30); NEAR(v[0].x2, 70);
    NEAR(v[1].x1, 90); NEAR(v[1].x2, 190);
}

TEST(resize_move_spreads_objects_apart) {
    std::vector<Rect> v = twoBoxes();
    Gap g = findGapAt(v, 110, 50, cfg);
    applyPlan(planDrag(g, v, ResizeMove, 40, false, cfg), v);
    NEAR(v[0].x1, -20); NEAR(v[0].x2, 80);
    NEAR(v[1].x1, 140); NEAR(v[1].x2, 240);
}

TEST(shift_limits_the_change_to_the_nearest_pair) {
    std::vector<Rect> v = grid2x2();
    Gap g = findGapAt(v, 110, 140, cfg);
    Plan p = planDrag(g, v, MoveGap, 10, true, cfg);
    CHECK(p.edits.size() == 2);
    applyPlan(p, v);
    NEAR(v[0].x2, 100); NEAR(v[1].x1, 120);   // top row untouched
    NEAR(v[2].x2, 110); NEAR(v[3].x1, 130);   // bottom row moved
}

TEST(objects_never_shrink_below_min_size) {
    std::vector<Rect> v;
    v.push_back(box(0, 0, 100, 100));
    v.push_back(box(120, 0, 20, 100));
    Gap g = findGapAt(v, 110, 50, cfg);
    Plan p = planDrag(g, v, MoveGap, 50, false, cfg);
    CHECK(p.clamped);
    applyPlan(p, v);
    NEAR(v[1].x2 - v[1].x1, cfg.minSize);
    NEAR(v[0].x2, 119);
}

TEST(gap_never_becomes_negative_when_resizing) {
    std::vector<Rect> v = twoBoxes();
    Gap g = findGapAt(v, 110, 50, cfg);
    Plan p = planDrag(g, v, ResizeMove, -80, false, cfg);
    CHECK(p.clamped);
    applyPlan(p, v);
    NEAR(v[0].x2, 110); NEAR(v[1].x1, 110);
}

TEST(vertical_gap_drag_works_the_same_way) {
    std::vector<Rect> v;
    v.push_back(box(0, 0, 100, 80));
    v.push_back(box(0, 100, 100, 80));
    Gap g = findGapAt(v, 50, 90, cfg);
    CHECK(g.valid && g.axis == AxisY);
    applyPlan(planDrag(g, v, MoveGap, 10, false, cfg), v);
    NEAR(v[0].y2, 90); NEAR(v[1].y1, 110); NEAR(v[1].y2, 180);
}

TEST(map_extent_gives_scale_and_offset) {
    AxisMap m = mapExtent(100, 200, 110, 230);     // 100 wide -> 120 wide, starting at 110
    NEAR(m.scale, 1.2); NEAR(100 * m.scale + m.offset, 110); NEAR(200 * m.scale + m.offset, 230);
    AxisMap t = mapExtent(5, 5, 20, 20);           // zero-size: pure translation
    NEAR(t.scale, 1); NEAR(t.offset, 15);
}

TEST(highlight_rect_covers_the_gap) {
    Gap g = findGapAt(grid2x2(), 110, 140, cfg);
    Rect r = gapRect(g);
    NEAR(r.x1, 100); NEAR(r.x2, 120); NEAR(r.y1, 0); NEAR(r.y2, 180);
}

int main() {
    std::printf("GapGeometry tests: %d run, %d failure(s)\n", g_tests, g_failures);
    return g_failures ? 1 : 0;
}
