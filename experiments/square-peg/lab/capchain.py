#!/usr/bin/env python3
"""Proof draft A160. Certify gaps in the contacts accessible from a deep point."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from math import ceil, floor
from pathlib import Path
import sys

from capwidth import _arc
from components import _meet, _polygon
from endpoint import dot, point, sub
from itinerary import _at
from midarc import _nearest
from sight import _loc


def _access(poly, path, r2):
    """Every point except the final center must have clearance strictly above r."""
    for u in path[:-1]:
        if _nearest(poly, u)[0] <= r2:
            raise ValueError("path vertex too close to the boundary")
    for u, v in pairwise(path):
        e = sub(v, u)
        m = dot(e, e)
        if not m:
            raise ValueError("zero path step")
        for a, b in pairwise(poly):
            if _meet(u, v, a, b):
                raise ValueError("path crosses the boundary")
            w = sub(a, u)
            d = dot(w, e)
            if 0 < d < m and m*(dot(w, w)-r2) <= d*d:
                raise ValueError("path interior too close to a boundary vertex")


def _gap(poly, root, path, x, details):
    if not isinstance(path, list) or not path:
        raise ValueError("supply at least one point after the root")
    steps = [root]+list(map(point, path))
    o = steps[-1]
    r2, times = _nearest(poly, o)
    if r2 == 0 or len(times) < 2:
        raise ValueError("need at least two contacts at positive distance")
    _access(poly, steps, r2)
    n = len(poly)-1
    if x in times:
        raise ValueError("the marked clock is a contact")
    # Lift about the same marked clock on all scales, including across zero.
    a = max(t if t < x else t-n for t in times)
    b = min(t if t > x else t+n for t in times)
    pts = [_at(poly, a)]+[poly[j % n] for j in range(floor(a)+1, ceil(b))]+[_at(poly, b)]
    if _loc(pts+[pts[0]], root) != -1:
        raise ValueError("the selected cap contains the root")
    row = dict(center=o, radius_squared=r2, start=a, end=b,
               **_arc([sub(z, o) for z in pts], r2, [F(0), F(1, 8)], details))
    if details:
        row.update(contacts=times, endpoints=[pts[0], pts[-1]])
    return row


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [tuple(F(x, scale) for x in v) for v in raw]
    root = point(data.get("root"))
    if _loc(poly, root) != 1:
        raise ValueError("the root must lie inside")
    x = point((data.get("clock"), 0))[0] % (len(poly)-1)
    paths = data.get("paths")
    if not isinstance(paths, list) or not paths:
        raise ValueError("supply paths in order of decreasing radius")
    rows = [_gap(poly, root, path, x, details) for path in paths]
    for a, b in pairwise(rows):
        if a["radius_squared"] <= b["radius_squared"]:
            raise ValueError("radii must strictly decrease")
        if a["start"] > b["start"] or a["end"] < b["end"]:
            raise ArithmeticError("certified gaps failed nesting")
    return dict(status="Proof draft", clock=x, gaps=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, OSError) as exc:
        print(f"capchain: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
