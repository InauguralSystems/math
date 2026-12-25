#!/usr/bin/env python3
"""Proof draft A121 / L144. Stromquist calibration of the two L104 counts."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from bridge import _arc, _defect, _inward
from components import _polygon
from endpoint import cross, direct_winding, dot, intersects, point, sub
from itinerary import Irregular, _at
from route import _bad, _target, check as support_check
from sight import _loc


def _frame(e, x):
    return dot(e, x), cross(e, x)


def _heights(a, b, x):
    """Vertical slice of a segment, including vertical edges."""
    if a[0] == b[0]:
        return (a[1], b[1])
    return (a[1]+(x-a[0])*(b[1]-a[1])/(b[0]-a[0]),)


def _clearance(a, b, c, d):
    lo, hi = max(a[0], min(c[0], d[0])), min(b[0], max(c[0], d[0]))
    if lo <= hi:
        for x in (lo, hi):
            y, = _heights(a, b, x)
            for z in _heights(c, d, x):
                yield abs(y-z)


def _chart(poly, i):
    n = len(poly)-1
    # Both incident directions have strictly positive horizontal component.
    u, v = sub(poly[i], poly[(i-1) % n]), sub(poly[i+1], poly[i])
    s = cross(u, v)
    if s:
        x, y = sub(u, v)
        e = (-y, x) if s > 0 else (y, -x)
    else:
        e = u
    (a, b), (c, d) = _frame(e, u), _frame(e, v)
    if min(a, c) <= 0:
        raise ArithmeticError("no increasing projection")
    graph = [_frame(e, _at(poly, i+h)) for h in (F(-7, 8), F(0), F(7, 8))]
    points = [_frame(e, p) for p in poly]
    height = min((z for j, (p, q) in enumerate(pairwise(points))
                  if j not in ((i-1) % n, i)
                  for l, r in pairwise(graph) for z in _clearance(l, r, p, q)), default=None)
    # The remaining chain connects the two outer endpoints, so it crosses this strip.
    if height is None or height <= 0:
        raise ArithmeticError("missing vertical clearance")
    speed = max(a, c, abs(b), abs(d))
    slope = max(abs(b)/a, abs(d)/c)
    limit = min(F(1, 2), min(a, c)/(16*speed), height/(2*speed*(1+slope)))
    return dict(vertex=i, axis=e, graph=graph, height=height, speed=speed,
                slope=slope, edge_gap=limit)


def _inspect(chart, corners):
    points = [_frame(chart["axis"], p) for p in corners]
    left, mid, right = chart["graph"]
    if points[0][0] >= points[2][0]:
        raise ArithmeticError("diagonal projection is reversed")
    for i, (x, y) in enumerate(points):
        if not left[0] < x < right[0]:
            raise ArithmeticError("point outside chart")
        a, b = (left, mid) if x <= mid[0] else (mid, right)
        f, = _heights(a, b, x)
        if (i != 3 and y != f) or (i == 3 and not f < y < f+chart["height"]):
            raise ArithmeticError("point on wrong side of chart")
    return dict(chart=chart["vertex"], projected=points)


def _windings(poly, times, other):
    u, p, q = times
    front, back = _arc(poly, u, p), _arc(poly, p, u)
    sample = _inward(poly, q, (front[0], front[-1]))
    k = tuple(direct_winding(front, z) for z in (sample, other))
    short = tuple(direct_winding(back, z) for z in (sample, other))
    if any(i+j != 1 for i, j in zip(k, short)):
        raise ArithmeticError("complementary winding sum failed")
    from_angles = (_defect(poly, u, q, p, None)+_defect(poly, p, u, q, None),
                   -_defect(poly, u, p, None, other)+_defect(poly, p, u, None, other))
    if k != from_angles:
        raise ArithmeticError("arc and endpoint readings disagree")
    return dict(forward=k, complementary=short, from_angles=from_angles)


def _contacts(poly, h, key, charts, certified):
    n = len(poly)-1
    gap = n-h if key == "S" else h
    test = "x" if key == "S" else "y"
    knots = sorted({F(i) for i in range(n+1)} | {(i-gap) % n for i in range(n)})
    for lo, hi in pairwise(knots):
        a, b = (_target(poly, r, r+gap, test) for r in (lo, hi))
        direction = sub(b, a)
        for j, (l, r) in enumerate(pairwise(poly)):
            if not intersects(a, b, l, r):
                continue
            edge = sub(r, l)
            det = cross(direction, edge)
            if not det:
                raise Irregular("stationary or collinear contact")
            t = cross(sub(l, a), edge)/det
            v = cross(sub(l, a), direction)/det
            if not (0 < t < 1 and 0 < v < 1):
                raise Irregular("contact at a vertex or moving breakpoint")
            u = lo+t*(hi-lo)
            second, hit = (u+gap) % n, j+v
            p, q = (second, hit) if key == "S" else (hit, second)
            U, P, Q = (_at(poly, w) for w in (u, p, q))
            if _target(poly, u, q, "y") != P:
                raise ArithmeticError("wrong right angle")
            R = tuple(x+y-z for x, y, z in zip(U, Q, P))
            where = _loc(poly, R)
            if where == 0:
                raise Irregular("square on this loop")
            if where < 0:
                continue
            bad_p = _bad(poly, p, u, q, R)
            bad_u = _bad(poly, u, p, q, R)
            selected = not (bad_u or bad_p) if key == "S" else bad_p
            row = dict(times=(u, p, q), corners=(U, P, Q, R), bad_P=bad_p, bad_U=bad_u,
                       selected=selected, entry=1 if det < 0 else -1)
            first = _defect(poly, p, q, None, R)
            second = -_defect(poly, p, u, None, R)
            if bad_p != bool(first or second):
                raise ArithmeticError("right-angle tests disagree")
            row["turns_pi_over_4"] = (1+8*first, 1+8*second)
            if key == "S":
                row.update(_windings(poly, (u, p, q), R))
                if selected and row["forward"] != (0, 0):
                    raise ArithmeticError("good endpoints with nonzero winding")
            elif certified:
                i = int(u+h/2+F(1, 2)) % n
                row.update(_inspect(charts[i], row["corners"]))
            if certified and selected:
                raise ArithmeticError(f"selected {key} contact inside a certified range")
            yield row


def check(data, details=False):
    raw, scale, ori = _polygon(data, None)
    if ori != "ccw":
        raise ValueError("supply a counterclockwise polygon")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    n = len(poly)-1
    charts = [_chart(poly, i) for i in range(n)]
    limit = min(row["edge_gap"] for row in charts)/n
    gap = point([data.get("gap", limit), 0])[0]
    if not 0 < gap < 1:
        raise ValueError("gap must lie strictly between zero and one")
    bounds = {"S": F(1, n), "D": limit}
    out = dict(status="Proof draft", test="A121", lemma="L144", gap=gap,
               certified_through=bounds,
               scope="S at 1-gap, D at gap. No comparison across a square is assumed.")
    if details:
        out["charts"] = charts
    for key in ("S", "D"):
        certified = gap <= bounds[key]
        result = dict(forward_gap=1-gap if key == "S" else gap, covered=certified)
        try:
            rows = list(_contacts(poly, n*gap, key, charts, certified))
        except Irregular as err:
            result.update(regular=False, reason=str(err))
        else:
            selected = [r for r in rows if r["selected"]]
            result.update(regular=True, contacts=len(rows), selected=len(selected),
                          degree=sum(row["entry"] for row in selected))
            if details:
                result["hits"] = rows
        out[key] = result
    if "supports" in data:
        result = support_check(data)
        out["support_loop"] = {k: v for k, v in result.items() if k in ("regular", "reason", "S", "D")}
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon, optional short gap and supports, or - for stdin")
    parser.add_argument("--gap", help="override h in laps, reading S at 1-h and D at h")
    parser.add_argument("--details", action="store_true", help="include graph charts and exact contacts")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        data = json.loads(raw, parse_float=F)
        if args.gap is not None:
            if not isinstance(data, dict):
                raise ValueError("expected polygon data")
            data["gap"] = args.gap
        out = check(data, args.details)
    except (ValueError, OSError) as err:
        parser.error(str(err))
    print(json.dumps(out, indent=2, default=str))


if __name__ == "__main__":
    main()
