#!/usr/bin/env python3
"""Proof draft A135. Strict tests on a hull gap, including both endpoints."""
import argparse
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import direct_winding, intersects
from faces import _gaps
from pocket import _corners
from supportarc import _at, _eliminate_x, _hull, _lines


def height_cut(poly, x0, toward, epsilon, radius):
    """Case 2 height choice on a closed rational polygon with support y=0.

    Use a local box of half-width radius. Require the top to miss the disk
    and the local disk to stay on the outer side, with no vertical contact.
    The returned points are the start, bend and foot in the original frame.
    """
    if toward not in (-1, 1) or not 0 < epsilon < radius or poly[0] != poly[-1]:
        raise ValueError("expected a closed polygon, direction +1 or -1 and 0 < epsilon < radius")
    points = [(toward*(F(x)-x0), F(y)) for x, y in poly]
    if (0, 0) not in points or any(y < 0 for _, y in points):
        raise ValueError("the marked endpoint must be on the lower support")
    top = (-epsilon, radius), (radius, radius)
    if any(intersects(a, b, *top) for a, b in pairwise(points)) or direct_winding(points[:-1], top[0]):
        raise ValueError("the top of the test box must miss the disk")

    # A maximum lies on the boundary. Clip every edge to the vertical strip
    # before comparing heights, including both ends of any horizontal tie.
    candidates = [(x, y) for x, y in points if -epsilon <= x <= radius and y < radius]
    for (x, y), (u, v) in pairwise(points):
        for c in (-epsilon, radius):
            if min(x, u) < c < max(x, u):
                h = y+(v-y)*(c-x)/(u-x)
                if h < radius:
                    candidates.append((c, h))
    if any(x >= 0 and (x, y) != (0, 0) for x, y in candidates):
        raise ValueError("use the local maximum case with no vertical contact")
    x, y = max(candidates, key=lambda p: (p[1], p[0]))
    if not y:
        raise ValueError("no positive local height")
    return (x0+toward*x, y), (x0+toward*y, y), (x0+toward*y, F(0))


def _strict(rows):
    """Fourier-Motzkin for strict inequalities. The intersection is bounded."""
    lower = upper = None
    for b, c, weights in _eliminate_x(rows):
        if not b:
            if c <= 0:
                return None, weights
            continue
        value = -c/b
        if b > 0 and (lower is None or value > lower[0]):
            lower = value, {i: v/b for i, v in weights.items()}
        if b < 0 and (upper is None or value < upper[0]):
            upper = value, {i: v/(-b) for i, v in weights.items()}
        if lower and upper and lower[0] >= upper[0]:
            cert = dict(lower[1])
            for i, v in upper[1].items():
                cert[i] = cert.get(i, 0)+v
            return None, cert
    y = (lower[0]+upper[0])/2
    left = max(-(b*y+c)/a for a, b, c in rows if a > 0)
    right = min(-(b*y+c)/a for a, b, c in rows if a < 0)
    return ((left+right)/2, y), None


def _rows(hull, chamber, v, target):
    probes = [_corners(v, w) for w in [(0, 0), (1, 0), (0, 1)]]
    for name, (o, x, y) in zip("SQR", zip(*probes)):
        for line in _lines(chamber if name in ("R", target) else hull):
            c = _at(line, o)
            yield name, (_at(line, x)-c, _at(line, y)-c, c)


def _test(hull, chamber, v, target=None):
    names, rows = zip(*_rows(hull, chamber, v, target))
    w, cert = _strict(rows)
    if cert is None:
        if min(_at(row, w) for row in rows) <= 0:
            raise ArithmeticError("strict witness failed")
        return dict(feasible=True, V=v, w=w)
    a, b, c = (sum(m*rows[i][j] for i, m in cert.items()) for j in range(3))
    if a or b or c > 0 or min(cert.values()) <= 0:
        raise ArithmeticError("strict certificate failed")
    return dict(feasible=False, V=v, constant=c,
                certificate=[dict(corner=names[i], row=rows[i], weight=m)
                             for i, m in sorted(cert.items())])


def _case(hull, chamber, a, b, details):
    # Test all extreme points and both ends of the open arc, even on subdivided faces.
    general = [_test(hull, chamber, v) for v in dict.fromkeys([a, b]+hull)]
    extra = {target: _test(hull, chamber, b, target) for target in "SQ"}
    failed = [t for t in general if not t["feasible"]]
    result = dict(survives=not failed and any(t["feasible"] for t in extra.values()),
                  failed_vertices=sorted(t["V"] for t in failed),
                  at_final_endpoint={k: t["feasible"] for k, t in extra.items()})
    if details:
        result.update(general=general, strengthened=extra)
    return result


def check(data, details=False):
    poly, scale, direction = _polygon(data, None)
    if direction != "ccw":
        raise ValueError("use a positive traversal")
    poly = [tuple(F(t, scale) for t in p) for p in poly]
    n = len(poly)-1
    hull = _hull(poly)
    indices = [poly.index(v) for v in hull]
    gaps = []
    for i, j in zip(indices, indices[1:]+indices[:1]):
        for lo, hi in _gaps(poly, i, j):
            arc = [poly[t % n] for t in range(lo, hi+1)]
            item = dict(gap=(lo % n, hi % n))
            for key in ("original", "reflected"):
                def orient(points):
                    return points if key == "original" else [(x, -y) for x, y in reversed(points)]
                g = orient(arc)
                item[key] = _case(orient(hull), _hull(g), g[0], g[-1], details)
            gaps.append(item)
    left = [(g["gap"], k) for g, k in product(gaps, ("original", "reflected"))
            if g[k]["survives"]]
    return dict(status="Proof draft", gaps=gaps, survivors=left,
                excludes_odd_D_assuming_no_square=not left)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, OSError, ArithmeticError) as exc:
        print(f"lid: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
