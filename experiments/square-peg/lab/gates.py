#!/usr/bin/env python3
"""A38 / L61. Status: Proof draft. Count separating gaps and check both route costs."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import sys

from crosscuts import line_integral, path, shoelace, simple_loop
from directional import hull
from endpoint import cross, direct_winding, dot, point, sub
from slices import crossings
from variation import integral, restrict, validate
from width import dimensions, dist2


def read(data):
    if not isinstance(data, dict):
        raise ValueError("expected polygon, interval, interior and exterior")
    polygon = path(data.get("polygon"))
    if polygon and polygon[0] == polygon[-1]:
        polygon.pop()
    simple_loop(polygon)
    n = len(polygon)
    s, t = point(data.get("interval"))
    if not (0 <= s < n and s < t < s+n):
        raise ValueError("interval must satisfy 0 <= start < n and start < end < start+n")
    ring = polygon + polygon + polygon[:1]
    arc = [p for _, p in restrict(ring, [s, t])]
    other = [p for _, p in restrict(ring, [t, s+n])]
    routes = []
    for name in ("interior", "exterior"):
        try:
            route = path(data.get(name))
            validate(route)
            if (route[0], route[-1]) != (arc[0], arc[-1]):
                raise ValueError("route must have the selected ordered endpoints")
            # Together these checks rule out all extra contacts with the polygon.
            simple_loop(arc + route[-2:0:-1])
            simple_loop(other + route[1:-1])
            sample = tuple((x+y)/2 for x, y in zip(route[0], route[1]))
            if bool(direct_winding(polygon, sample)) != (name == "interior"):
                raise ValueError("route lies on the wrong side")
        except ValueError as exc:
            raise ValueError(f"{name}: {exc}") from exc
        routes.append(route)
    return arc, other, hull(arc), *routes


def refined_cells(paths):
    """Split at crossings between affine heights, including gap midpoints."""
    levels = sorted({x for p in paths for x, _ in p})
    for left, right in pairwise(levels):
        mid = (left+right)/2
        hits = [[(y, slope) for _, _, y, slope in crossings(p, mid)] for p in paths]
        boundary = sorted(hits[0]+hits[1])
        lines = {line for group in hits for line in group}
        for (a, u), (b, v) in pairwise(boundary):
            lines.add(((a+b)/2, (u+v)/2))
        cuts = {left, right}
        for (a, u), (b, v) in combinations(lines, 2):
            if u != v:
                x = mid+(b-a)/(u-v)
                if left < x < right:
                    cuts.add(x)
        yield from pairwise(sorted(cuts))


def section(paths, left, right, scale, orient, details):
    mid = (left+right)/2
    c, q, k, inside, outside, chord = [
        [(y, d) for _, d, y, _ in crossings(p, mid)] for p in paths]
    hits = sorted([(y, 1) for y, _ in c]+[(y, 0) for y, _ in q])
    lo, hi = sorted(y for y, _ in k) if k else (F(0), F(0))
    factor = (right-left)/scale
    area = (hi-lo)*factor
    gates = []
    counts = [0, 0, 0, 0]  # interior +,- then exterior +,-
    checks = {"route_signs": True, "prefix": True, "winding": True, "four_types": True}
    # Events in order of increasing height. Each carries changes in S+, S-,
    # the open interior path count, and the reversed closing chord count.
    events = {lo: [0]*4, hi: [0]*4}
    for j, ((a, p), (b, r)) in enumerate(pairwise(hits)):
        if p == r:
            continue
        side, sign = j % 2, p-r
        complete = lo <= a and b <= hi
        counts[2*side + int(sign < 0)] += int(complete)
        route = outside if side else inside
        net = sum(d for y, d in route if a < y < b)
        checks["route_signs"] &= net == orient*sign*(1-2*side)
        events.setdefault((a+b)/2, [0]*4)[side] += sign
        if details:
            gates.append(dict(heights=[a, b], side="exterior" if side else "interior",
                              sign=sign, in_hull=complete, route_net=net))
    for index, route in ((2, inside), (3, chord)):
        for y, d in route:
            events.setdefault(y, [0]*4)[index] += d

    m = min(counts)
    pos = neg = visits = close = peak = 0
    total_in = total_out = absolute = winding = F(0)
    last = min(events)
    for y, (a, b, v, w) in sorted(events.items()):
        band = (y-last)*factor
        winding += band*(visits+close)
        if lo <= last and y <= hi:
            total_in += band*pos
            total_out += band*neg
            absolute += band*abs(pos)
        pos, neg, visits, close = pos+a, neg+b, visits+v, close+w
        peak = max(peak, abs(pos))
        checks["prefix"] &= abs(visits-orient*pos) <= 1 and abs(pos+neg) <= 1
        checks["winding"] &= (abs(visits+close-orient*pos) <= 2 and
                              abs(visits+close+orient*neg) <= 3)
        last = y
    checks["four_types"] = peak <= m+3 and absolute <= (m+3)*area
    checks["closure"] = visits+close == 0 and visits == orient*pos
    costs = [area*sum(lo <= y <= hi for y, _ in route) for route in (inside, outside)]
    checks["inside_cost"] = costs[0] >= sum(counts[:2])*area >= 2*m*area
    checks["outside_cost"] = costs[1] >= sum(counts[2:])*area >= 2*m*area
    row = dict(cell=[left, right], counts=counts, minimum=m, peak=peak,
               hull_area=area, integrated_minimum=m*area, interior_sum=total_in,
               exterior_sum=total_out, absolute_interior_sum=absolute, winding=winding,
               interior_cost=costs[0], exterior_cost=costs[1], checks=checks)
    if details:
        row["gates_at_midpoint"] = gates
    return row


def check(data, details=False):
    arc, other, shape, beta, alpha = read(data)
    orient = 1 if shoelace(arc+other[1:-1]) > 0 else -1
    axis = data.get("axis", [1, 0])
    if axis == "minimum":
        a, b = dimensions(shape[:-1])["width_edge"]
        axis = sub(b, a)
    else:
        axis = point(axis)
    scale = dot(axis, axis)
    if not scale:
        raise ValueError("axis must be nonzero")
    # Rational rotated coordinates magnify all areas and h(X)|dX| by scale.
    paths = [[(dot(axis, p), cross(axis, p)) for p in route]
             for route in (arc, other, shape, beta, alpha, [arc[-1], arc[0]])]
    rows = [section(paths, l, r, scale, orient, details) for l, r in refined_cells(paths)]
    totals = {key: sum((r[key] for r in rows), F(0)) for key in
              ("hull_area", "integrated_minimum", "interior_sum", "exterior_sum",
               "absolute_interior_sum", "winding", "interior_cost", "exterior_cost")}
    area = totals["hull_area"]
    forced = 2*totals["integrated_minimum"]
    lower = 2*totals["absolute_interior_sum"] - 6*area
    direct = integral(arc[0], arc[-1]) - line_integral(beta)
    diameter2 = max(dist2(p, q) for p, q in combinations(beta, 2))
    ys = [y for _, y in paths[2]]
    span2 = (max(ys)-min(ys))**2/scale
    distance2 = forced**2/span2 if span2 else F(0)
    checks = dict(cells=all(all(r["checks"].values()) for r in rows),
                  hull=(area == shoelace(shape)), direct=(direct == totals["winding"]),
                  interior_error=(abs(direct-orient*totals["interior_sum"]) <= 2*area+diameter2),
                  exterior_error=(abs(direct+orient*totals["exterior_sum"]) <= 3*area+diameter2),
                  two_sides=(min(totals["interior_cost"], totals["exterior_cost"]) >= forced >= lower))
    return dict(test="A38", lemma="L61", status="Proof draft", axis=axis,
                scale_squared=scale, orientation=orient, cells=rows, **totals,
                direct_winding_area=direct, interior_diameter_squared=diameter2,
                forced_cost=forced, signed_lower_bound=lower,
                span_squared=span2, distance_lower_bound_squared=distance2,
                checks=checks, verified=all(checks.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--summary", action="store_true", help="omit individual cells")
    group.add_argument("--details", action="store_true", help="list transitions at cell midpoints")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        report = check(json.loads(raw, parse_float=F), args.details)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if args.summary:
        del report["cells"]
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
