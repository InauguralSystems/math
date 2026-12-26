#!/usr/bin/env python3
"""Certify crossings of distinct rectangle families in the (J,beta) plane."""
import argparse
from fractions import Fraction as F
from itertools import combinations, permutations, product
import json
from math import lcm, prod
from pathlib import Path

from components import _polygon
from diamphase import _pairs, _range
from endpoint import dot, sub
from search import _cube_vertices, _number, _reduce
from squarephase import _gap, _prefix
from variation import lerp


def _term(label, p, angle):
    """Contributions to X+Z-W-Y and W-Y-R_{-beta}(X-Z), scaled to integers."""
    a, b, d = angle
    x, y = p
    u, v = a*x+b*y, -b*x+a*y
    x, y = d*x, d*y
    return ((x, y, -u, -v), (x, y, u, v), (-x, -y, x, y), (-x, -y, -x, -y))[label]


def _rows(raw, edges, angle):
    first = [_term(j, raw[i], angle) for j, i in enumerate(edges)]
    last = [_term(j, raw[i+1], angle) for j, i in enumerate(edges)]
    return [[q[k]-p[k] for p, q in zip(first, last)] + [-sum(p[k] for p in first)]
            for k in range(4)]


def _det(rows):
    total = 0
    for p in permutations(range(4)):
        inversions = sum(i > j for i, j in combinations(p, 2))
        total += (-1)**inversions*prod(row[j] for row, j in zip(rows, p))
    return total


def _branch(poly, prefix, edges, ts, points, rows, scale, J):
    # At a fixed-angle solution, differentiation with respect to beta
    # gives the same matrix with final two right sides -i(W-Y).
    x, z, w, y = points
    u, v = sub(w, y)
    factor = lcm(u.denominator, v.denominator)
    rhs = (0, 0, int(v*factor), -int(u*factor))
    system = [[factor*c for c in row[:4]]+[scale*b] for row, b in zip(rows, rhs)]
    reduced, pivots = _reduce(system)
    if len(pivots) != 4:
        raise ArithmeticError("singular derivative")
    speeds = [F(row[4], row[j]) for j, row in enumerate(reduced)]
    dx, dz = [tuple(t*c for c in sub(poly[i+1], poly[i])) for i, t in zip(edges[:2], speeds)]
    slope = dot(sub(x, z), sub(dx, dz))/2
    B = derivative = F(0)
    for i, t, speed, sign in zip(edges, ts, speeds, (-1, -1, 1, 1)):
        df = prefix[i+1]-prefix[i]
        B += sign*(prefix[i]+t*df)
        derivative += sign*speed*df
    if derivative != -J:
        raise ArithmeticError("clockwise phase derivative")
    return dict(edges=edges, clocks=[i+t for i, t in zip(edges, ts)], points=points,
                determinant=F(_det(rows), scale**4), clock_speeds=speeds, dJ_dbeta=slope,
                B=B, g=_gap(B, prefix[-1])/prefix[-1], dB_dbeta=derivative)


def check(data):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    prefix = _prefix(poly)
    cos, sin, J = (_number(data.get(k)) for k in ("cos_beta", "sin_beta", "J"))
    if not (cos > 0 and sin > 0 and cos*cos+sin*sin == 1 and J > 0):
        raise ValueError("use an acute angle with rational cosine and sine, and J > 0")
    d = lcm(cos.denominator, sin.denominator)
    angle = int(d*cos), int(d*sin), d
    # Each diagonal is oriented independently. Do not prescribe a traversal order.
    pairs = sorted({p for i, j in _pairs(poly, 4*J) for p in ((i, j), (j, i))})
    branches = []
    singular = boundary = 0
    for first, second in product(pairs, repeat=2):
        edges = first+second
        rows = _rows(raw, edges, angle)
        reduced, pivots = _reduce(rows)
        if reduced is None:
            continue
        corners = list(_cube_vertices(reduced, len(pivots)))
        if not corners:
            continue
        points = [[lerp(poly[i], poly[i+1], t) for i, t in zip(edges, ts)] for ts in corners]
        lo, hi = _range([sub(p[0], p[1]) for p in points])
        if not lo <= 4*J <= hi:
            continue
        if len(pivots) < 4:
            singular += 1
            continue
        ts, p = corners[0], points[0]
        if any(t in (0, 1) for t in ts):
            boundary += 1
            continue
        # Simultaneous reversal (Z,X,Y,W) preserves the projected curve.
        if p[0] < p[1]:
            branches.append(_branch(poly, prefix, edges, ts, p, rows, scale*d, J))

    crossings = []
    for i, j in combinations(range(len(branches)), 2):
        a, b = branches[i], branches[j]
        diff = a["dJ_dbeta"]-b["dJ_dbeta"]
        if diff and a["g"] != b["g"] and set(a["points"]).isdisjoint(b["points"]):
            crossings.append(dict(branches=[i, j], slope_difference=diff))
    isolated = bool(crossings) and len(branches) == 2 and singular == boundary == 0
    return dict(status="Experimental", order="XZWY", area=prefix[-1], J=J,
                cos_beta=cos, sin_beta=sin, singular_cells=singular, boundary_cells=boundary,
                branches=branches, crossings=crossings, isolated_crossing=isolated)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text(), parse_float=F)), default=str, indent=2))
    except (ValueError, ArithmeticError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
