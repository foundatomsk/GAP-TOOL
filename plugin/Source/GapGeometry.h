// GapGeometry.h
//
// Geometry core of the Illustrator Gap Tool. Deliberately free of any
// Illustrator SDK dependency so it can be unit-tested with a plain C++
// compiler (see plugin/tests/GapGeometryTests.cpp).
//
// Coordinates: any orthogonal system. Rects are normalised (x1 <= x2,
// y1 <= y2); whether y grows up or down does not matter, "start" is always
// the smaller coordinate on an axis.

#ifndef GAPTOOL_GAPGEOMETRY_H
#define GAPTOOL_GAPGEOMETRY_H

#include <algorithm>
#include <cmath>
#include <cstddef>
#include <vector>

namespace gaptool {

struct Rect {
    double x1, y1, x2, y2;
};

inline Rect makeRect(double ax, double ay, double bx, double by) {
    Rect r;
    r.x1 = std::min(ax, bx); r.x2 = std::max(ax, bx);
    r.y1 = std::min(ay, by); r.y2 = std::max(ay, by);
    return r;
}

enum Axis { AxisX = 0, AxisY = 1 };

// Projection of a rect onto an axis: s/e along the axis, cs/ce across it.
struct Span {
    double s, e, cs, ce;
};

inline Span project(const Rect& r, Axis a) {
    Span sp;
    if (a == AxisX) { sp.s = r.x1; sp.e = r.x2; sp.cs = r.y1; sp.ce = r.y2; }
    else            { sp.s = r.y1; sp.e = r.y2; sp.cs = r.x1; sp.ce = r.x2; }
    return sp;
}

struct Config {
    double eps;       // tolerance for touching / overlap tests
    double alignTol;  // edges closer than this count as aligned along one gap
    double minSize;   // objects are never resized below this
    Config() : eps(0.01), alignTol(0.5), minSize(1.0) {}
};

// Two objects facing each other across a gap: a ends at `start`, b begins at `end`.
struct Pair {
    int a, b;
    double start, end;
    double cs, ce;        // the cross-axis span they share
};

struct Gap {
    bool valid;
    Axis axis;
    double start, end;            // clear space, from the nearest pair under the cursor
    double crossMin, crossMax;    // union of the pairs' shared spans (for highlighting)
    std::vector<int> before;      // objects ending at the gap (left / first side)
    std::vector<int> after;       // objects beginning at the gap
    std::vector<Pair> pairs;
    int nearestPair;              // the pair straddling the cursor (InDesign Shift behaviour)

    Gap() : valid(false), axis(AxisX), start(0), end(0), crossMin(0), crossMax(0), nearestPair(-1) {}
    double width() const { return end - start; }
};

namespace detail {

inline bool contains(const std::vector<int>& v, int x) {
    return std::find(v.begin(), v.end(), x) != v.end();
}

inline bool blocked(const std::vector<Rect>& items, Axis axis, int ia, int ib,
                    const Span& A, const Span& B, double cs, double ce, const Config& cfg) {
    for (std::size_t k = 0; k < items.size(); ++k) {
        if ((int)k == ia || (int)k == ib) continue;
        Span C = project(items[k], axis);
        if (C.s < B.s - cfg.eps && C.e > A.e + cfg.eps && C.cs < ce - cfg.eps && C.ce > cs + cfg.eps)
            return true;
    }
    return false;
}

inline Gap findGapOnAxis(const std::vector<Rect>& items, double along, double cross, Axis axis, const Config& cfg) {
    Gap gap;
    gap.axis = axis;
    int nb = -1, na = -1;
    double nbEdge = 0, naEdge = 0;

    // Candidates are the objects whose cross extent covers the cursor. At a
    // crossing of a row gap and a column gap nothing covers it, so fall back
    // to the row (or column) the cursor is closest to.
    double nearestCross = -1;
    for (std::size_t i = 0; i < items.size(); ++i) {
        Span S = project(items[i], axis);
        double d = (cross < S.cs) ? S.cs - cross : (cross > S.ce ? cross - S.ce : 0.0);
        if (nearestCross < 0 || d < nearestCross) nearestCross = d;
    }
    if (nearestCross < 0) return gap;
    double allow = nearestCross + cfg.eps;

    // nearest object ending before the cursor / beginning after it
    for (std::size_t i = 0; i < items.size(); ++i) {
        Span S = project(items[i], axis);
        if (cross < S.cs - allow || cross > S.ce + allow) continue;
        if (S.e <= along + cfg.eps && (nb < 0 || S.e > nbEdge)) { nb = (int)i; nbEdge = S.e; }
        if (S.s >= along - cfg.eps && (na < 0 || S.s < naEdge)) { na = (int)i; naEdge = S.s; }
    }
    if (nb < 0 || na < 0 || nb == na) return gap;
    if (naEdge < nbEdge - cfg.eps) return gap;   // overlapping objects, no gap

    gap.start = nbEdge;
    gap.end = naEdge;
    // The fallback only makes sense inside a crossing, i.e. no further from
    // the row/column than the gap itself is wide.
    if (nearestCross > std::max(gap.width(), cfg.alignTol)) return gap;

    // every object aligned on either side of the gap
    std::vector<int> bs, as;
    for (std::size_t i = 0; i < items.size(); ++i) {
        Span S = project(items[i], axis);
        if (std::fabs(S.e - gap.start) <= cfg.alignTol) bs.push_back((int)i);
        if (std::fabs(S.s - gap.end) <= cfg.alignTol) as.push_back((int)i);
    }

    bool first = true;
    for (std::size_t i = 0; i < bs.size(); ++i) {
        Span A = project(items[bs[i]], axis);
        for (std::size_t j = 0; j < as.size(); ++j) {
            if (bs[i] == as[j]) continue;
            Span B = project(items[as[j]], axis);
            double cs = std::max(A.cs, B.cs), ce = std::min(A.ce, B.ce);
            if (ce - cs <= cfg.eps) continue;
            if (blocked(items, axis, bs[i], as[j], A, B, cs, ce, cfg)) continue;
            Pair p;
            p.a = bs[i]; p.b = as[j]; p.start = A.e; p.end = B.s; p.cs = cs; p.ce = ce;
            if (p.a == nb && p.b == na) gap.nearestPair = (int)gap.pairs.size();
            gap.pairs.push_back(p);
            if (!contains(gap.before, p.a)) gap.before.push_back(p.a);
            if (!contains(gap.after, p.b)) gap.after.push_back(p.b);
            if (first) { gap.crossMin = cs; gap.crossMax = ce; first = false; }
            else { gap.crossMin = std::min(gap.crossMin, cs); gap.crossMax = std::max(gap.crossMax, ce); }
        }
    }
    if (gap.nearestPair < 0) return gap;   // the straddling pair was blocked: no usable gap here
    gap.valid = true;
    return gap;
}

} // namespace detail

// Is the point inside any object? (Then there is no gap under the cursor.)
inline bool pointInsideAny(const std::vector<Rect>& items, double x, double y, const Config& cfg) {
    for (std::size_t i = 0; i < items.size(); ++i) {
        const Rect& r = items[i];
        if (x > r.x1 + cfg.eps && x < r.x2 - cfg.eps && y > r.y1 + cfg.eps && y < r.y2 - cfg.eps) return true;
    }
    return false;
}

// The gap under the cursor, if any. When the cursor sits in both a horizontal
// and a vertical gap (a grid intersection) the narrower one wins, as that is
// the pair of objects the cursor is "between".
inline Gap findGapAt(const std::vector<Rect>& items, double x, double y, const Config& cfg) {
    if (pointInsideAny(items, x, y, cfg)) return Gap();
    Gap gx = detail::findGapOnAxis(items, x, y, AxisX, cfg);
    Gap gy = detail::findGapOnAxis(items, y, x, AxisY, cfg);
    if (gx.valid && gy.valid) return (gy.width() < gx.width()) ? gy : gx;
    return gx.valid ? gx : gy;
}

// The four InDesign Gap Tool behaviours.
enum Mode {
    MoveGap,        // plain drag            : gap slides, neighbours resize
    ResizeGap,      // Ctrl / Cmd + drag     : gap width changes, neighbours resize
    MoveObjects,    // Alt / Opt + drag      : gap and neighbours move together
    ResizeMove      // Ctrl+Alt / Cmd+Opt    : gap width changes, neighbours move
};

struct Edit {
    int idx;
    double newS, newE;    // target extent along the gap axis
};

struct Plan {
    Axis axis;
    std::vector<Edit> edits;
    bool clamped;         // the drag was limited to keep objects >= minSize
    double scale;         // fraction of the requested delta that was applied
    Plan() : axis(AxisX), clamped(false), scale(1.0) {}
};

// Target extents for a drag of `delta` along the gap axis, from the ORIGINAL
// (mouse-down) geometry in `items`. Resize modes change the gap width by
// `delta`, symmetrically about its centre.
inline Plan planDrag(const Gap& gap, const std::vector<Rect>& items, Mode mode, double delta,
                     bool pairOnly, const Config& cfg) {
    Plan plan;
    plan.axis = gap.axis;
    if (!gap.valid) return plan;

    std::vector<int> before = gap.before, after = gap.after;
    if (pairOnly && gap.nearestPair >= 0) {
        before.assign(1, gap.pairs[gap.nearestPair].a);
        after.assign(1, gap.pairs[gap.nearestPair].b);
    }

    double dBefore = 0, dAfter = 0;   // shift of before-items' END edge / after-items' START edge
    double mBefore = 0, mAfter = 0;   // translation of before-items / after-items
    switch (mode) {
        case MoveGap:     dBefore = delta;      dAfter = delta;     break;
        case ResizeGap:   dBefore = -delta / 2; dAfter = delta / 2; break;
        case MoveObjects: mBefore = delta;      mAfter = delta;     break;
        case ResizeMove:  mBefore = -delta / 2; mAfter = delta / 2; break;
    }

    // a gap can close completely but never go negative
    double width = gap.width();
    if (mode == ResizeGap || mode == ResizeMove) {
        if (delta < -width) {
            double t = width > 0 ? (width / -delta) : 0;     // scale back so the gap closes to 0
            dBefore *= t; dAfter *= t; mBefore *= t; mAfter *= t;
            plan.scale = t;
            plan.clamped = true;
        }
    }

    // never shrink an object below minSize
    double t = 1.0;
    for (std::size_t i = 0; i < before.size() && dBefore < 0; ++i) {
        Span S = project(items[before[i]], gap.axis);
        t = std::min(t, std::max(0.0, (S.e - S.s - cfg.minSize) / -dBefore));
    }
    for (std::size_t i = 0; i < after.size() && dAfter > 0; ++i) {
        Span S = project(items[after[i]], gap.axis);
        t = std::min(t, std::max(0.0, (S.e - S.s - cfg.minSize) / dAfter));
    }
    if (t < 1.0) {
        plan.clamped = true;
        plan.scale *= t;
        dBefore *= t; dAfter *= t;
    }

    for (std::size_t i = 0; i < before.size(); ++i) {
        Span S = project(items[before[i]], gap.axis);
        Edit e; e.idx = before[i]; e.newS = S.s + mBefore; e.newE = S.e + dBefore + mBefore;
        plan.edits.push_back(e);
    }
    for (std::size_t i = 0; i < after.size(); ++i) {
        Span S = project(items[after[i]], gap.axis);
        Edit e; e.idx = after[i]; e.newS = S.s + dAfter + mAfter; e.newE = S.e + mAfter;
        plan.edits.push_back(e);
    }
    return plan;
}

// Apply a plan to a copy of the geometry (used by the tests and by the
// plug-in to track where everything currently is during a live drag).
inline void applyPlan(const Plan& plan, std::vector<Rect>& items) {
    for (std::size_t i = 0; i < plan.edits.size(); ++i) {
        Rect& r = items[plan.edits[i].idx];
        if (plan.axis == AxisX) { r.x1 = plan.edits[i].newS; r.x2 = plan.edits[i].newE; }
        else                    { r.y1 = plan.edits[i].newS; r.y2 = plan.edits[i].newE; }
    }
}

// The 2D affine transform (scale about a point + translate) that maps an
// object's current extent on an axis onto a target extent. The other axis
// is untouched. Result as (scale, offset): new = scale * old + offset.
struct AxisMap {
    double scale, offset;
};

inline AxisMap mapExtent(double curS, double curE, double newS, double newE) {
    AxisMap m;
    double curSize = curE - curS;
    if (curSize > 1e-9) {
        m.scale = (newE - newS) / curSize;
        m.offset = newS - curS * m.scale;
    } else {
        m.scale = 1.0;
        m.offset = newS - curS;
    }
    return m;
}

// Highlight rectangle for a gap, in the geometry's own coordinates.
inline Rect gapRect(const Gap& gap) {
    if (gap.axis == AxisX) return makeRect(gap.start, gap.crossMin, gap.end, gap.crossMax);
    return makeRect(gap.crossMin, gap.start, gap.crossMax, gap.end);
}

} // namespace gaptool

#endif // GAPTOOL_GAPGEOMETRY_H
