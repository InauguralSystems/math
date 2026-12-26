#!/usr/bin/env python3
"""A43 / L66. Proof draft. Integrate restricted transitions for four marked points."""
import argparse
from bisect import bisect_right
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import sys

from crosscuts import path, shoelace, simple_loop
from directional import hull
from endpoint import cross, dot, point, sub
from search import _number
from slices import crossings
from variation import lerp, restrict
from width import dimensions, polygon as convex_polygon, side


def _clip_segment(p, q, shape):
    """Clip one closed segment to a counterclockwise closed convex polygon."""
    lo, hi = F(0), F(1)
    for a, b in pairwise(shape):
        u, v = side(a, b, p), side(a, b, q)
        if u < 0 and v < 0:
            return None
        if u < 0:
            lo = max(lo, -u/(v-u))
        if v < 0:
            hi = min(hi, u/(u-v))
        if hi < lo:
            return None
    return lerp(p, q, lo), lerp(p, q, hi)


def _inside(p, shape):
    return bool(shape) and all(side(a, b, p) > 0 for a, b in pairwise(shape))


def _overlap_area(shape, hole):
    """Independent area check by successive half-plane clipping."""
    if not hole:
        return F(0)
    poly = shape[:-1]
    for a, b in pairwise(hole):
        new = []
        for p, q in pairwise(poly+poly[:1]):
            u, v = side(a, b, p), side(a, b, q)
            if u >= 0:
                new.append(p)
            if (u >= 0) != (v >= 0):
                new.append(lerp(p, q, u/(u-v)))
        poly = new
    return shoelace(poly) if len(poly) >= 3 else F(0)


def _read(data):
    if not isinstance(data, dict):
        raise ValueError("expected polygon, anchors and roots")
    poly = path(data.get("polygon"))
    if poly and poly[0] == poly[-1]:
        poly.pop()
    simple_loop(poly)
    n = len(poly)
    ring = poly+poly+poly[:1]
    marks = data.get("anchors")
    if not isinstance(marks, (list, tuple)) or len(marks) != 4:
        raise ValueError("anchors must be four increasing boundary times")
    marks = list(map(_number, marks))
    if not (0 <= marks[0] < n and marks[-1] < marks[0]+n
            and all(s < t for s, t in pairwise(marks))):
        raise ValueError("anchor times must increase in a single turn starting in [0,n)")
    arc = [p for _, p in restrict(ring, [marks[0], marks[-1]])]
    shape = hull(arc)
    if len(shape) < 4:
        raise ValueError("anchor span must have a positive-area convex hull")
    hole = []
    if "hole" in data:
        hole = convex_polygon(data["hole"])
        hole.append(hole[0])
        for p, q in pairwise(arc):
            segment = _clip_segment(p, q, hole)
            if segment and _inside(lerp(*segment, F(1, 2)), hole):
                raise ValueError("the anchor span enters the open hole")

    raw = data.get("roots")
    if not isinstance(raw, (list, tuple)) or len(raw) != 2:
        raise ValueError("roots must be two complementary boundary intervals")
    roots = []
    for interval in raw:
        a, b = point(interval)
        if not (0 <= a < n and a < b < a+n):
            raise ValueError("root intervals need 0 <= start < n and start < end < start+n")
        if a < marks[0]:
            a, b = a+n, b+n
        if not (marks[-1] < a < b < marks[0]+n):
            raise ValueError("each root must lie strictly on the complementary arc")
        route = [p for _, p in restrict(ring, [a, b])]
        for p, q in pairwise(route):
            segment = _clip_segment(p, q, shape)
            if segment and not all(_inside(z, hole) for z in segment):
                raise ValueError("a root meets the retained region")
        roots.append((a, b))
    roots.sort()
    if roots[0][1] >= roots[1][0]:
        raise ValueError("roots must be disjoint")
    labels = marks+[t for interval in roots for t in interval]
    times = sorted(set(labels+[marks[0]+n]+[F(i) for i in range(n*2)
                                           if marks[0] < i < marks[0]+n]))
    boundary = [lerp(ring[int(t)], ring[int(t)+1], t-int(t)) for t in times]
    # Each open edge lies between two successive marked positions.
    ranks = [bisect_right(labels, a) for a in times[:-1]]
    return labels, times, boundary, ranks, shape, hole


def _refine(paths):
    """All three boundaries are simple. Only inter-boundary order can change."""
    levels = sorted({x for p in paths for x, _ in p})
    for a, b in pairwise(levels):
        mid = (a+b)/2
        hits = [list(crossings(p, mid)) for p in paths]
        cuts = {a, b}
        for first, second in combinations(hits, 2):
            for _, _, y, u in first:
                for _, _, z, v in second:
                    if u != v:
                        x = mid+(z-y)/(u-v)
                        if a < x < b:
                            cuts.add(x)
        yield from pairwise(sorted(cuts))


def _pieces(hull_hits, hole_hits):
    if not hull_hits:
        return []
    a, b = sorted(y for _, _, y, _ in hull_hits)
    if not hole_hits:
        return [(a, b)]
    c, d = sorted(y for _, _, y, _ in hole_hits)
    return [(p, q) for p, q in [(a, min(b, c)), (max(a, d), b)] if p < q]


def _integrate(paths, ranks, scale, details):
    # Entries for i < j are P_K, the corresponding exterior integral and
    # the two weighted transition counts, computed directly for each pair.
    pairs = {key: [F(0)]*4 for key in combinations(range(8), 2)}
    cells = []
    area = F(0)
    for a, b in _refine(paths):
        mid, factor = (a+b)/2, (b-a)/scale
        hits, outside, hole = [list(crossings(p, mid)) for p in paths]
        sections = _pieces(outside, hole)
        thickness = sum((v-u for u, v in sections), F(0))
        cell_area = thickness*factor
        area += cell_area
        contacts = sorted((y, ranks[i]) for i, _, y, _ in hits)
        gates = []
        for j, ((low, p), (high, q)) in enumerate(pairwise(contacts)):
            if p == q or not any(u <= low and high <= v for u, v in sections):
                continue
            y = (low+high)/2
            weight = factor*sum(v-max(u, y) for u, v in sections if v > y)
            domain = j % 2  # even gaps are interior, starting below all contacts
            for (i, k), values in pairs.items():
                sign = int(i < p <= k)-int(i < q <= k)
                if sign:
                    values[domain] += sign*weight
                    values[domain+2] += cell_area
            if details:
                gates.append({"heights": [low, high], "ranks": [p, q],
                              "side": "exterior" if domain else "interior"})
        if details:
            cells.append({"interval": [a, b], "sections": sections, "gates": gates})
    return pairs, area, cells


def _area_ranges(i, j, indices, boundary, prefix):
    """The area difference to a moving endpoint is affine on each edge."""
    def winding(a, b):
        return prefix[b]-prefix[a]+cross(boundary[b], boundary[a])/2

    a, b = indices[i], indices[j]
    base = winding(a, b)
    values = []
    for k in (4, 6):
        differences = []
        for m in range(indices[k], indices[k+1]+1):
            triangle = cross(sub(boundary[b], boundary[a]), sub(boundary[m], boundary[a]))/2
            signed = winding(a, m)-winding(b, m)
            if signed != base+triangle:
                raise ArithmeticError("signed area cancellation failed")
            differences.append(signed)
        values.append([min(differences), max(differences)])
    return values


def _absolute_minimum(interval):
    a, b = interval
    return F(0) if a <= 0 <= b else min(abs(a), abs(b))


def check(data, details=False):
    labels, times, boundary, ranks, shape, hole = _read(data)
    axis = data.get("axis", "minimum")
    if axis == "minimum":
        a, b = dimensions(shape[:-1])["width_edge"]
        axis = sub(b, a)
    else:
        axis = point(axis)
    scale = dot(axis, axis)
    if not scale:
        raise ValueError("axis must be nonzero")
    paths = [[(dot(axis, p), cross(axis, p)) for p in path]
             for path in (boundary, shape, hole)]
    pairs, area, cells = _integrate(paths, ranks, scale, details)
    span2 = (max(y for _, y in paths[1])-min(y for _, y in paths[1]))**2/scale
    removed = _overlap_area(shape, hole)
    checks = {"area": area == shoelace(shape)-removed,
              "additive": all(pairs[i, k][s] == pairs[i, j][s]+pairs[j, k][s]
                              for i, j, k in combinations(range(8), 3) for s in (0, 1)),
              "both_sides": all(abs(p+q) <= 2*area and plus >= abs(p)
                                and minus >= abs(q) and min(plus, minus) >= abs(p)-2*area
                                for p, q, plus, minus in pairs.values()),
              "roots_constant": all(pairs[i, j] == pairs[i, j+1]
                                    for i in range(4) for j in (4, 6))}
    prefix = [F(0)]
    for p, q in pairwise(boundary):
        prefix.append(prefix[-1]+cross(p, q)/2)
    indices = [times.index(t) for t in labels]
    separation = min(abs(pairs[i, j][0]) for i, j in combinations(range(4), 2))
    scores = [min(abs(pairs[i, j][0]) for j in (4, 6)) for i in range(4)]
    good = [i for i, s in enumerate(scores) if 2*s >= separation]
    checks["selection"] = len(good) >= 2
    if len(good) < 2:
        raise ArithmeticError("too few candidates after separation test")
    candidates = []
    for i, j in combinations(good, 2):
        ranges = _area_ranges(i, j, indices, boundary, prefix)
        ordinary = min(map(_absolute_minimum, ranges))
        score = min(scores[i], scores[j])
        candidates.append((score > 2*area and ordinary > 0, ordinary, score, i, j, ranges))
    passes, ordinary, score, i, j, ranges = max(candidates)
    selected = []
    for a in (i, j):
        roots = []
        for k in (4, 6):
            p, q, plus, minus = pairs[a, k]
            roots.append({"interval": labels[k:k+2], "interior_sum": p, "exterior_sum": q,
                          "interior_cost": plus, "exterior_cost": minus,
                          "signed_lower_bound": abs(p)-2*area,
                          "distance_lower_bound_squared": (min(plus, minus)**2)/span2})
        selected.append({"time": labels[a], "roots": roots})
    result = {"test": "A43", "lemma": "L66", "status": "Proof draft",
              "axis": axis, "scale_squared": scale, "span_squared": span2,
              "hull_area": shoelace(shape), "removed_area": removed, "area": area,
              "times": labels, "separation": separation, "scores": scores,
              "interior_sums": [[F(0) if u == v else pairs[u, v][0] if u < v else
                                 -pairs[v, u][0] for v in range(8)] for u in range(8)],
              "selected": selected, "signed_lower_bound": score-2*area,
              "area_difference_ranges": ranges, "area_magnitude_bound": ordinary/2,
              "checks": checks, "verified": all(checks.values()) and separation > 0 and passes}
    if details:
        result["cells"] = cells
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--details", action="store_true", help="include midpoint sections and gaps")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F), args.details)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=str))
    return 0 if result["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
