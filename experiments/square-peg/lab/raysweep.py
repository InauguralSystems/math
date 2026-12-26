#!/usr/bin/env python3
"""Proof draft A148. Exterior squares at a prescribed lifted heading."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import sys

from bridge import _arc, _avoid, _defect
from endpoint import cross, dot, point, sub, wraps
from itinerary import Irregular, _at
from lidjump import _endpoints, _input
from pocket import _direct
from sight import _add, _line, _loc, _rot, _step, _target

ZERO = (F(0), F(0))


def _chart(data):
    raw, end = _input(data)
    e = sub(raw[end], raw[0])
    scale = dot(e, e)
    poly = [(dot(e, sub(p, raw[0]))/scale, cross(e, sub(p, raw[0]))/scale) for p in raw]
    return poly, end


def _rays(data):
    values = data.get("rays")
    if not isinstance(values, list) or not values:
        raise ValueError("supply a nonempty list of rays")
    for z in values:
        if not isinstance(z, list) or any(type(u) not in (int, str) for u in z):
            raise ValueError("use integers or quoted rational components")
        v = point(z)
        if v == ZERO or v[0] > 0 > v[1]:
            raise ValueError("rays must be nonzero with argument between 0 and 270 degrees")
        yield v


def _above(v, turns, ray):
    """Compare arg(v) in [0,2 pi) plus whole turns to the input angle."""
    if turns:
        return turns > 0
    def lower(w):
        return w[1] < 0 or w[1] == 0 and w[0] < 0
    if lower(v) != lower(ray):
        return lower(v)
    det = cross(ray, v)
    if not det:
        raise Irregular("prescribed angle at an inscribed square")
    return det > 0


def _squares(poly, end):
    data = dict(polygon=[[str(x), str(y)] for x, y in poly[:-1]])
    for row in _direct(data, poly, end, len(poly)-1, [(0, end)]):
        p, _, _, r = row["times"]
        directions = [sub(z, _at(poly, r)) for z in _arc(poly, end, p)]
        yield dict(pair=row["pair"], sign=row["sign"], clocks=row["times"],
                   vector=directions[-1], turns=wraps(directions)-1)


def _segments(poly, end):
    """A linear family of right triangles in three closed edges."""
    edges = [sub(b, a) for a, b in pairwise(poly)]
    for i, j, k in product(range(len(edges)), range(len(edges)), range(end)):
        if i == j == k:
            continue
        ds, dq, dr = edges[i], edges[j], edges[k]
        cols = (_target(ds, ZERO, "H"), _target(ZERO, dq, "H"), sub(ZERO, dr))
        result = _line(cols, sub(poly[k], _target(poly[i], poly[j], "H")))
        if result is None:
            continue
        start, speed, lo, hi = result
        s0, q0 = _step(poly[i], ds, start[0]), _step(poly[j], dq, start[1])
        v0 = sub(s0, q0)
        dv = sub(_step(ZERO, ds, speed[0]), _step(ZERO, dq, speed[1]))
        yield (i, j, k), (ds, dq, dr), result, v0, dv


def _hits(poly, end, segments, ray):
    filled = poly[end:]+[poly[end]]
    for ids, (ds, dq, dr), (start, speed, lo, hi), v0, dv in segments:
        z, slope = cross(ray, v0), cross(ray, dv)
        if not slope:
            if z or max(dot(ray, _step(v0, dv, t)) for t in (lo, hi)) <= 0:
                continue
            if lo != hi:
                raise Irregular("constant direction on a segment")
            t = lo
        else:
            t = -z/slope
        if not lo <= t <= hi:
            continue
        v = _step(v0, dv, t)
        if dot(ray, v) <= 0:
            continue
        s, q, r = [(i+a+t*b) % (len(poly)-1) for i, a, b in zip(ids, start, speed)]
        if not 0 < r < end:
            continue
        pole = _at(poly, r)
        p = _add(pole, v)
        if p[1] <= 0 and 0 <= p[0] <= 1:
            continue
        loc = _loc(filled, p)
        if loc > 0:
            continue
        if loc == 0:
            raise Irregular("square at the prescribed geometric direction")
        # Transport P-R as R moves from the lid midpoint to B, then back along G.
        path = [(F(1, 2), F(0))]+_arc(poly, r, end)[::-1]
        turns = wraps([sub(p, z) for z in path])-int(p[1] < 0 and p[0] > 1)
        if turns != 0:
            continue
        # Continue the lift from B to S avoiding R, then subtract pi/4 along SP.
        directions = [sub(z, pole) for z in _avoid(poly, r, end, s)]+[v]
        h = wraps(directions)-1
        j = _defect(poly, r, s, q, None)
        if not (h or j):
            continue
        if not all(w % 1 for w in (s, q, r)):
            raise Irregular("selected vertex contact")
        normal = _rot(ray)
        det = cross((cross(ds, dr), cross(dq, dr)),
                    (cross(ds, _add(ray, normal)), cross(dq, normal)))
        if not det:
            raise Irregular("singular selected contact")
        yield dict(pair=(h, j), sign=1 if det > 0 else -1, clocks=(s, q, r), p=p)


def check(data, details=False):
    poly, end = _chart(data)
    rays = list(_rays(data))
    degrees = {"A": Counter(), "B": Counter()}
    for row in _endpoints(poly, end):
        degrees[row["endpoint"]][row["pair"]] += row["sign"]
    squares = list(_squares(poly, end))
    a, b = degrees["A"], degrees["B"]
    total = Counter(b)
    for row in squares:
        total[row["pair"]] += row["sign"]
    if any(total[k] != a[k] for k in total.keys() | a.keys()):
        raise ArithmeticError("inscribed squares disagree with endpoint change")
    segments = list(_segments(poly, end))
    rows = []
    for ray in rays:
        hits = list(_hits(poly, end, segments, ray))
        expected, direct = Counter(), Counter()
        for k in a:
            expected[k] = -a[k]
        for row in squares:
            expected[row["pair"]] += row["sign"]*int(_above(row["vector"], row["turns"], ray))
        for row in hits:
            direct[row["pair"]] += row["sign"]
        keys = sorted(expected.keys() | direct.keys())
        if any(expected[k] != direct[k] for k in keys):
            raise ArithmeticError(f"heading degree mismatch on {ray}")
        out = dict(ray=ray, contacts=len(hits), degrees=[
            dict(pair=k, endpoint_A=a[k], endpoint_B=b[k], predicted=expected[k],
                 direct=direct[k]) for k in keys])
        if details:
            out["hits"] = hits
        rows.append(out)
    result = dict(status="Proof draft", gap=data["gap"], selected_squares=len(squares), rays=rows)
    if details:
        result["squares"] = squares
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (Irregular, ValueError, ArithmeticError, OSError) as exc:
        print(f"raysweep: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
