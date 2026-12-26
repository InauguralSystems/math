#!/usr/bin/env python3
"""Proof draft A159. Exact width tests on arcs cut by a common interior disk."""
import argparse
from fractions import Fraction as F
import json
from math import ceil
from pathlib import Path
import sys

from components import _polygon
from endpoint import dot, point, sub
from itinerary import _at
from midarc import _nearest
from sight import _loc, _rot
from supportarc import _hull, _lines


def _sign(a, b, d):
    """Sign of a + b sqrt(d), with d nonnegative."""
    if not b or not d:
        return (a > 0)-(a < 0)
    if b < 0:
        return -_sign(-a, -b, d)
    if a >= 0:
        return 1
    v = b*b*d-a*a
    return (v > 0)-(v < 0)


def _allowed(clauses, r2):
    """Some |z|² = r2 satisfying every clause, each a union of u.z < h."""
    cuts = set(cut for clause in clauses for cut in clause)
    if not all(clauses):
        return False
    events = False
    for u, h in cuts:
        m = dot(u, u)
        d = r2*m-h*h
        if d < 0:
            continue
        events = True
        # m z = h u +/- sqrt(d) i u. Test just counterclockwise of z.
        for sign in (-1, 1):
            def holds(cut):
                v, k = cut
                x, y = dot(v, u), dot(v, _rot(u))
                value = _sign(h*x-m*k, sign*y, d)
                if value:
                    return value < 0
                derivative = _sign(h*y, -sign*x, d)
                return derivative < 0 if derivative else k > 0

            if all(any(map(holds, clause)) for clause in clauses):
                return True
    return not events and all(any(h > 0 for _, h in clause) for clause in clauses)


def _fits(hull, r2, t):
    """Allow separate heights above the cut on the two parallel rays."""
    if len(hull) < 3:
        return False
    c = (1-t*t)/(1+t*t)
    h = 2*c+2*t/(1+t*t)
    clauses = []
    for sign in (-1, 1):
        # The projection straddles [-c*r, c*r] strictly.
        clauses.append([((sign*x, sign*y), -c*r2) for x, y in hull if x or y])
        for a, b, k in _lines(hull):
            # Either this inequality improves along -i*z or it holds at height h.
            w = sign*c
            clauses.append([((b, -a), 0), ((b*h-a*w, -a*h-b*w), k)])
    return _allowed(clauses, r2)


def _arc(pts, r2, probes, details):
    hull = _hull(pts)
    symmetric = _hull(pts+[(-x, -y) for x, y in pts])
    area = sum(k for _, _, k in _lines(symmetric))*F(1, 2)
    radius2 = max(dot(v, v) for v in pts)
    blocked = []
    if any(k*k <= r2*(a*a+b*b) for a, b, k in _lines(symmetric)):
        blocked.append("slab")
    if _sign(area-4*r2, -2*r2, 5) <= 0:
        blocked.append("area")
    if _sign(radius2-3*r2, -2*r2, 2) <= 0:
        blocked.append("radius")
    for t in probes:
        if not _fits(hull, r2, t):
            blocked.append(f"pair@{t}")
    result = dict(exclusions=blocked)
    if details:
        result.update(hull=hull, symmetric_area=area, maximum_radius_squared=radius2)
    return result


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [tuple(F(x, scale) for x in v) for v in raw]
    o = point(data.get("center"))
    if _loc(poly, o) != 1:
        raise ValueError("center must be strictly inside")
    r2, times = _nearest(poly, o)
    if len(times) < 2:
        raise ValueError("need at least two distinct nearest contacts")
    probes = data.get("probes", [0, "1/8", "1/5", "1/4"])
    if not isinstance(probes, list):
        raise ValueError("give a list of rational probes")
    probes = sorted({point((x, 0))[0] for x in probes})
    if any(not 0 <= x < 1 for x in probes):
        raise ValueError("probes must lie in [0,1)")
    rows = []
    n = len(poly)-1
    for a, b in zip(times, times[1:]+[times[0]+n]):
        pts = [_at(poly, a)]+[poly[j % n] for j in range(int(a)+1, ceil(b))]+[_at(poly, b)]
        rows.append(dict(start=a, end=b, **_arc([sub(v, o) for v in pts], r2, probes, details)))
    return dict(status="Proof draft", radius_squared=r2, arcs=rows,
                criterion_met=all(bool(row["exclusions"]) for row in rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, OSError) as exc:
        print(f"capwidth: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
