#!/usr/bin/env python3
"""Proof draft A95 / L118. Filter polygon gaps by cones, diameter and side charges."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
import sys

import localize
from components import _polygon
from endpoint import cross, sub


def _hits(a, b, v, w):
    """Does [a,b] meet the open cone from v to w, based at zero?"""
    lo, hi = F(0), F(1)
    for x, y in ((cross(v, a), cross(v, b)), (cross(a, w), cross(b, w))):
        # Require (1-t)x + ty > 0. Strict feasibility on [0,1]
        # implies a whole interval by continuity, so check positive length.
        if max(x, y) <= 0:
            return False
        if x <= 0:
            lo = max(lo, F(-x, y-x))
        if y <= 0:
            hi = min(hi, F(x, x-y))
    return lo < hi


def _cone(poly, i):
    """Return a vertex on the clockwise bounding ray of an empty 45-degree cone."""
    directions = [sub(q, poly[i]) for q in poly]
    # Each nonincident edge sweeps a closed angular interval with vertex ends.
    # An empty cone can slide clockwise to the start of a complementary gap.
    # A ray hitting the disk must hit its boundary again at its last point.
    for j, v in enumerate(directions[:-1]):
        if i != j:
            x, y = v
            w = (x-y, x+y)  # sqrt(2) times rotation through pi/4
            if not any(_hits(a, b, v, w) for a, b in pairwise(directions)):
                return j
    return None


def _diameter2(points):
    return max((x-u)**2 + (y-v)**2 for (x, y), (u, v) in combinations(points, 2))


def _large(d2, total2):
    # 0 <= d2 <= total2, so the left side before squaring is positive.
    return (3*total2-d2)**2 < 8*total2**2


def check(data):
    poly, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("supply a counterclockwise polygon")
    n = len(poly)-1
    total2 = _diameter2(poly[:-1])
    starts = [_cone(poly, i) for i in range(n)]
    marks = [i for i, j in enumerate(starts) if j is not None]
    base = localize.check(dict(polygon=poly))
    sides = [row for row in base["charges"] if row["kind"] == "side"]
    pockets = [row["arc"] for row in base["nonsupport"]]
    cells = {i for a, b in pockets for i in localize._open_arc(n, a, b)}
    support = sorted(set(range(n))-cells)
    if not set(support).issubset(marks):
        raise ArithmeticError("support vertex missing its cone")

    def gap(a, b):
        arc = (a, b)
        # Diameter of a union of whole segments is attained at two endpoints.
        d2 = _diameter2([poly[(a+k) % n] for k in range((b-a) % n + 1)])
        report = localize._arc_report(n, arc, sides)
        names = report["blocks"]["first"]
        large = _large(d2, total2)
        return dict(arc=arc, diameter_squared=F(d2, scale**2), large=large,
                    confined=names, signs=report["quarter_turn_blocked"],
                    meets_both=large and bool(names))

    # Keep all finite-mark arcs for comparison. A whole supporting edge
    # cannot contain a bad P, even if both numerical tests pass there.
    gaps, hull = [], []
    for a, b in pairwise(marks+marks[:1]):
        (gaps if n+a in cells else hull).append(gap(a, b))
    return dict(status="Proof draft", test="A95", lemma="L118", vertices=n,
                diameter_squared=F(total2, scale**2), support_vertices=support,
                cone_marks=marks, cone_start_vertices=starts,
                nonsupport=[gap(a, b) for a, b in pockets], gaps=gaps, hull_edges=hull,
                candidates=[r["arc"] for r in gaps if r["meets_both"]],
                scope="Necessary conditions only. No bad degree or square absence is inferred.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="counterclockwise polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
