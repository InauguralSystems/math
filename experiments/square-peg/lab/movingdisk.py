#!/usr/bin/env python3
"""Proof draft A154. Exact certificates for a disk moving along a Jordan polygon."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import dot, point, sub
from sight import _loc


def _norm2(v):
    return dot(v, v)


def _margin(a, b, p, q):
    """Minimum |a(u)-p(t)|^2-r(u)^2 on a parameter square, including its edges."""
    origin, radius = a
    x, y, z = sub(origin, p), sub(b[0], origin), sub(p, q)
    dr = b[1]-radius
    aa, ab, bb = _norm2(y)-dr*dr, dot(y, z), _norm2(z)
    e, f = dot(x, y)-radius*dr, dot(x, z)
    c = _norm2(x)-radius*radius
    det = aa*bb-ab*ab
    candidates = [(i, j) for i in range(2) for j in range(2)]
    for i in range(2):
        if bb:
            candidates.append((i, -(f+ab*i)/bb))
        if aa:
            candidates.append((-(e+ab*i)/aa, i))
    if det:
        candidates.append(((ab*f-bb*e)/det, (ab*e-aa*f)/det))
    # A singular interior minimum also occurs on the boundary along a null line.
    return min((c+u*(aa*u+2*ab*t+2*e)+t*(bb*t+2*f), u, t)
               for u, t in candidates if 0 <= u <= 1 and 0 <= t <= 1)


def _ratio_ok(q2):
    return q2 <= 3 or (q2-3)**2 <= 8


def _shift_ok(q2, z):
    """Is the squared side z in local radius units at or below the upper cut?"""
    if z < 0 or z > 4 or not _ratio_ok(q2):
        return False
    if z <= 2 or (z-2)**2 <= 2:
        return True
    return q2-1 <= z or (q2-1-z)**2 <= z*(4-z)


def _core_ok(r, d2, side):
    if side > 2*r:
        return False
    x = side*side
    # diameter >= side - sqrt(4*r^2 - side^2).
    if d2 >= x:
        return True
    excess = 2*x+d2-4*r*r
    return excess <= 0 or excess**2 <= 4*x*d2


def _disk(row):
    if not isinstance(row, list) or len(row) != 3:
        raise ValueError("give a disk as [x, y, radius]")
    r = point([row[2], 0])[0]
    if r <= 0:
        raise ValueError("radii must be positive")
    return point(row[:2]), r


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    rows = data.get("disks")
    if not isinstance(rows, list) or len(rows) != len(poly)-1:
        raise ValueError("supply one disk per polygon vertex without the closing repeat")
    disks = [_disk(v) for v in rows]
    side = point([data.get("side"), 0])[0]
    if side <= 0:
        raise ValueError("the requested side must be positive")
    if _loc(poly, disks[0][0]) != 1:
        raise ValueError("the center path must start inside")
    margins = []
    for i, (a, b) in enumerate(pairwise(disks+disks[:1])):
        margin, j, u, t = min((v, j, u, t) for j, (p, q) in enumerate(pairwise(poly))
                              for v, u, t in [_margin(a, b, p, q)])
        if margin < 0:
            raise ValueError(f"disk path {i} crosses edge {j} at parameters {u}, {t}")
        margins.append(dict(path=i, edge=j, margin=margin, parameters=[u, t]))
    ratios = [_norm2(sub(x, o))/(r*r) for x, (o, r) in zip(poly, disks)]
    q2 = max(ratios)
    if not _ratio_ok(q2):
        raise ValueError("ratio exceeds 1 + sqrt(2)")
    r = min(b for _, b in disks)
    big = max(b for _, b in disks)
    d2 = max(_norm2(sub(x, y)) for x, _ in disks for y, _ in disks)
    if any(not _shift_ok(q, side*side/(radius*radius))
           for q, (_, radius) in zip(ratios, disks)):
        raise ValueError("side exceeds the shifted observer bound")
    if not (_core_ok(r, d2, side) or side*side <= 2*big*big):
        raise ValueError("side exceeds the containment bound used here")
    out = dict(status="Proof draft", orientation=orientation, certified_side=side,
               radius_min=r, radius_max=big, center_diameter_squared=d2,
               ratio_squared=q2, minimum_margin=min(z["margin"] for z in margins))
    if details:
        out.update(edge_minima=margins, vertex_ratios_squared=ratios)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, ArithmeticError, OSError) as exc:
        print(f"movingdisk: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
