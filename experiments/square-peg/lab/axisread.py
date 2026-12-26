#!/usr/bin/env python3
"""Proof draft A150. A signed observer count using only rational endpoints."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from bridge import _arc, _avoid, _defect
from endpoint import cross, dot, sub, wraps
from itinerary import Irregular, _at
from lidjump import _endpoints
from raysweep import ZERO, _above, _chart, _segments, _squares
from sight import _add, _loc, _rot, _step


def _observers(data):
    items = data.get("observers")
    if not isinstance(items, list) or not items:
        raise ValueError("supply nonempty observers")
    for raw in items:
        if (not isinstance(raw, list) or len(raw) != 3
                or any(type(t) not in (int, str) for t in raw)):
            raise ValueError("use [x, y, fraction] with integer or rational entries")
        try:
            x, y, b = map(F, raw)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError("invalid observer") from exc
        if y > 0 or (y == 0 and x >= 1) or not 0 <= b < 1:
            raise ValueError("use x < 1 on the line or y < 0, and 0 <= fraction < 1")
        yield (x, y), b


def _orientation(edges, speed, dp):
    """Compare the increasing segment parameter with the oriented two-zero set."""
    ds, dq, dr = edges
    rows = []
    for r, p in ((dr, ZERO), (ZERO, (1, 0)), (ZERO, (0, 1))):
        normal = _rot(sub(p, r))
        rows.append((cross(ds, _add(p, normal)), cross(dq, _add(r, normal))))
    tangent = (speed[2], *dp)
    det = sum(tangent[k]*cross(rows[(k+1) % 3], rows[(k+2) % 3]) for k in range(3))
    if not det:
        raise Irregular("singular triangle orientation")
    return 1 if det > 0 else -1


def _partition(filled, p, dp, v, dv, lo, hi):
    """Split at vertical headings and at changes of the exterior region."""
    cuts = {lo, hi}
    if dv[0]:
        cuts.add(-v[0]/dv[0])
    for x in (F(0), F(1)):
        if dp[0]:
            t = (x-p[0])/dp[0]
            if p[1]+t*dp[1] <= 0:
                cuts.add(t)
    for a, b in pairwise(filled):
        edge = sub(b, a)
        det = cross(dp, edge)
        if det:
            u = cross(sub(a, p), dp)/det
            if 0 <= u <= 1:
                cuts.add(cross(sub(a, p), edge)/det)
        elif dp != ZERO and not cross(sub(a, p), dp):
            for z in (a, b):
                cuts.add(dot(sub(z, p), dp)/dot(dp, dp))
    return pairwise(sorted(t for t in cuts if lo <= t <= hi))


def _pieces(poly, end):
    filled = poly[end:]+[poly[end]]
    n = len(poly)-1
    for ids, edges, (start, speed, lo, hi), v0, dv in _segments(poly, end):
        r0 = _step(poly[ids[2]], edges[2], start[2])
        dr = _step(ZERO, edges[2], speed[2])
        p0, dp = _add(r0, v0), _add(dr, dv)
        for left, right in _partition(filled, p0, dp, v0, dv, lo, hi):
            t = (left+right)/2
            v, p = _step(v0, dv, t), _step(p0, dp, t)
            if v[0] >= 0 or (p[1] <= 0 and 0 <= p[0] <= 1):
                continue
            loc = _loc(filled, p)
            if loc == 0:
                raise Irregular("triangle path along the filled boundary")
            if loc > 0:
                continue
            s, q, r = [(i+a+t*b) % n for i, a, b in zip(ids, start, speed)]
            if not 0 < r < end:
                continue
            path = [(F(1, 2), F(0))]+_arc(poly, r, end)[::-1]
            if wraps([sub(p, z) for z in path]) != int(p[1] < 0 and p[0] > 1):
                continue
            pole = _at(poly, r)
            directions = [sub(z, pole) for z in _avoid(poly, r, end, s)]+[v]
            pair = wraps(directions)-1, _defect(poly, r, s, q, None)
            if not any(pair):
                continue
            if not all(w % 1 for w in (s, q, r)):
                raise Irregular("selected triangle moves along a vertex")
            bound = tuple((_step(r0, dr, u), _step(v0, dv, u)) for u in (left, right))
            yield pair, _orientation(edges, speed, dp), ids, bound


def _side(r, v, z, b):
    # Use max(P_y,0) to keep the observer angle continuous off J.
    p = _add(r, v)
    m = _step(r, sub((p[0], max(0, p[1])), r), b)
    w = dot(v, sub(m, z))
    if not w:
        raise Irregular("observer equality at a segment end")
    return int(w < 0)


def check(data, details=False):
    observers = list(_observers(data))
    poly, end = _chart(data)
    endpoint = Counter()
    for row in _endpoints(poly, end):
        if row["endpoint"] == "A":
            endpoint[row["pair"]] += row["sign"]
    squares = list(_squares(poly, end))
    pieces = list(_pieces(poly, end))
    rows = []
    for z, b in observers:
        expected, direct = Counter(), Counter()
        for k in endpoint:
            expected[k] = -endpoint[k]
        for hit in squares:
            v = hit["vector"]
            m = _step(_at(poly, hit["clocks"][3]), v, b)
            above = _above(v, hit["turns"], _rot(sub(m, z)))
            expected[hit["pair"]] += hit["sign"]*int(above)
        terms = []
        for pair, sign, edges, bounds in pieces:
            start, finish = [_side(r, v, z, b) for r, v in bounds]
            weight = sign*(finish-start)
            direct[pair] += weight
            if weight:
                terms.append(dict(pair=pair, edges=edges, orientation=sign,
                                  above=(start, finish), weight=weight, bounds=bounds))
        keys = sorted(expected.keys() | direct.keys())
        if any(expected[k] != direct[k] for k in keys):
            raise ArithmeticError(f"observer degrees disagree at {z}, fraction {b}")
        row = dict(observer=z, fraction=b, degrees=[
            dict(pair=k, endpoint_A=endpoint[k], predicted=expected[k],
                 direct=direct[k]) for k in keys])
        if details:
            row["terms"] = terms
        rows.append(row)
    return dict(status="Proof draft", gap=data["gap"], selected_squares=len(squares),
                pieces=len(pieces), readings=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (Irregular, ValueError, ArithmeticError, OSError) as exc:
        print(f"axisread: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
