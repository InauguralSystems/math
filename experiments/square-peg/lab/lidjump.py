#!/usr/bin/env python3
"""Proof draft A147. Signed hits on three parts of a supporting line."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import sys

from bridge import _arc, _avoid, _defect
from components import _polygon
from endpoint import cross, direct_winding, dot, sub
from faces import _gaps
from itinerary import Irregular, _at
from pocket import _corners, _crossings, _curves
from sight import _add, _line, _loc, _rot, _step, _target
from supportarc import _hull


def _input(data):
    pts, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a positive traversal")
    poly = [tuple(F(z, scale) for z in p) for p in pts]
    hull = [poly.index(z) for z in _hull(poly)]
    n = len(poly)-1
    gaps = [[i % n, j % n] for a, b in pairwise(hull+hull[:1]) for i, j in _gaps(poly, a, b)]
    gap = data.get("gap")
    if gap not in gaps or any(type(i) is not int for i in gap):
        raise ValueError("give a whole open gap by its vertex indices")
    a, b = gap
    return [poly[i % n] for i in range(a, a+n+1)], (b-a) % n


def _endpoints(poly, end):
    pocket = poly[:end+1]+[poly[0]]
    for v in (0, end):
        left, right, _ = _curves(poly, poly[v])
        for s, q, w, orient in _crossings(left, right):
            r = _add(poly[v], w)
            location = _loc(pocket, r)
            if location < 0:
                continue
            if location == 0:
                if _loc(poly, r) == 0:
                    raise Irregular("a square at a chord endpoint")
                continue
            j = direct_winding(_arc(poly, s, q), r)
            h = direct_winding(_arc(poly, v, s), r)
            if not (h or j):
                continue
            if not s % 1 or not q % 1:
                raise Irregular("endpoint hit at an edge vertex")
            yield dict(endpoint="A" if v == 0 else "B", pair=(h, j), sign=orient,
                       clocks=(s, q), pole=r)


def _sign(dr, direction, ds, dq):
    # Derivatives of the two signed distances in (positive R clock, P clock).
    u, v, _ = _corners((0, 0), dr)
    x, y, _ = _corners(direction, sub((0, 0), direction))
    det = cross((cross(ds, u), cross(dq, v)), (cross(ds, x), cross(dq, y)))
    if not det:
        raise Irregular("singular line contact")
    return 1 if det > 0 else -1


def _hits(poly, end):
    n = len(poly)-1
    edges = [sub(b, a) for a, b in pairwise(poly)]
    zero = (F(0), F(0))
    direction = sub(poly[end], poly[0])
    for i, j, k in product(range(n), range(n), range(end)):
        if i == j == k:
            continue  # No nondegenerate right triangle on one line.
        ds, dq, dr = edges[i], edges[j], edges[k]
        cols = (_target(ds, zero, "H"), _target(zero, dq, "H"), sub(zero, dr))
        result = _line(cols, sub(poly[k], _target(poly[i], poly[j], "H")))
        if result is None:
            continue
        start, speed, lo, hi = result
        s0, q0 = _step(poly[i], ds, start[0]), _step(poly[j], dq, start[1])
        p0 = _target(s0, q0, "A")
        dp = _target(_step(zero, ds, speed[0]), _step(zero, dq, speed[1]), "A")
        slope = cross(direction, dp)
        height = cross(direction, sub(p0, poly[0]))
        if not slope:
            if height:
                continue
            if lo != hi:
                raise Irregular("positive-dimensional intersection with the supporting line")
            t = lo
        else:
            t = -height/slope
        if not lo <= t <= hi:
            continue
        s, q, r = [v+x+t*y for v, x, y in zip((i, j, k), start, speed)]
        if not 0 < r < end or s % n == q % n:
            continue
        s, q = s % n, q % n
        defect = _defect(poly, r, s, q, None)
        p = _step(p0, dp, t)
        pole = _at(poly, r)
        z = dot(sub(p, poly[0]), direction)/dot(direction, direction)
        if z == 0 or z == 1:
            raise Irregular("line contact at an endpoint")
        if _corners(p, sub(pole, p))[:2] != (_at(poly, s), _at(poly, q)):
            raise ArithmeticError("square reconstruction failed")
        label = direct_winding(_avoid(poly, r, end, s)+[p], pole)
        if not defect and ((label == 1 and z < 1) or (label == 0 and z > 0)):
            continue
        if not all(v % 1 for v in (s, q, r)):
            raise Irregular("line contact at an edge vertex")
        yield dict(pair=(label, defect), part="before" if z < 0 else "after" if z > 1 else "lid",
                   position=z, clocks=(s, q, r), sign=_sign(dr, direction, ds, dq))


def check(data, details=False):
    poly, end = _input(data)
    endpoints = list(_endpoints(poly, end))
    hits = list(_hits(poly, end))
    a, b, counts = Counter(), Counter(), Counter()
    for row in endpoints:
        (a if row["endpoint"] == "A" else b)[row["pair"]] += row["sign"]
    for row in hits:
        counts[row["pair"], row["part"]] += row["sign"]
    keys = {(h+1, j) for h, j in a} | set(b) | {row["pair"] for row in hits}
    table = []
    for k, j in sorted(keys):
        x, y = a[k-1, j], b[k, j]
        expected = [x, y-x, -y]
        direct = [counts[(k, j), part] for part in ("before", "lid", "after")]
        for i, forbidden in enumerate(((1,), (0, 1), (0,))):
            if not j and k in forbidden:
                expected[i] = direct[i] = None
        if expected != direct:
            raise ArithmeticError("endpoint degrees disagree with supporting-line hits")
        table.append(dict(pair=(k, j), expected=expected, direct=direct))
    result = dict(status="Proof draft", gap=data["gap"], contacts=len(hits),
                  columns=["before", "lid", "after"], comparison=table,
                  equal_endpoint_degrees=all(a[key] == b[key] for key in a.keys() | b.keys()))
    if details:
        result.update(endpoints=endpoints, hits=sorted(hits, key=lambda z: z["position"]))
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
        print(f"lidjump: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
