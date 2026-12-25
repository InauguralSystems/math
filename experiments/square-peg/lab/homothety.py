#!/usr/bin/env python3
"""Proof draft A48 (L71). Two homothetic square levels on polygonal paths."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from annuli import det, dot, norm2, span, twelfths
from endpoint import point, sub
from search import _number, search


def gauge_range(path):
    """Exact range of max(|x|,|y|) along the segments, in frame coordinates."""
    values = [max(abs(x), abs(y)) for x, y in path]
    lo, hi = min(values), max(values)
    for (x, y), (u, v) in pairwise(path):
        # 2*g = |x+y| + |x-y|. Only diagonal crossings add candidates.
        for a, b in ((x+y, u+v), (x-y, u-v)):
            if a*b < 0:
                lo = min(lo, abs(F(a*u-b*x, a-b)))
    return lo, hi


def level(row):
    if not isinstance(row, dict):
        raise ValueError("each level must give a radius and a path")
    radius = _number(row.get("radius"))
    path = row.get("path")
    if radius <= 0 or not isinstance(path, (list, tuple)) or len(path) < 2:
        raise ValueError("expected a positive radius and at least two path vertices")
    return radius, [point(p) for p in path]


def check(data, *, witness=False):
    if (not isinstance(data, dict) or not isinstance(data.get("levels"), (list, tuple))
            or len(data["levels"]) != 2):
        raise ValueError("expected exactly two levels")
    center = point(data.get("center", [0, 0]))
    axis = point(data.get("axis", [1, 0]))
    scale2 = norm2(axis)
    if not scale2:
        raise ValueError("axis must be nonzero")
    levels = sorted(map(level, data["levels"]), key=lambda row: row[0])
    (r, first), (R, second) = levels
    gap = min(R-r, 3*r-R)
    tolerance = gap/32 if gap > 0 else None
    reports = []
    for radius, path in levels:
        offsets = (sub(p, center) for p in path)
        frame = [(dot(axis, q)/scale2, det(axis, q)/scale2) for q in offsets]
        lo, hi = gauge_range(frame)
        error = max(radius-lo, hi-radius)
        turns = twelfths(span(frame)) if lo > 0 else None
        reports.append(dict(radius=radius, gauge_range=[lo, hi], max_error=error,
                            gauge_ok=tolerance is not None and error <= tolerance,
                            floor_twelfths=turns, angle_ok=turns is not None and turns >= 18))
    certified = all(row["gauge_ok"] and row["angle_ok"] for row in reports)
    bound = scale2*(R+r-gap/4)**2/2 if certified else None
    out = dict(test="A48", lemma="L71", proof="Proof draft", levels=reports,
               center=center, axis=axis, ratio_ok=gap > 0, tolerance=tolerance,
               status="certified" if certified else "inconclusive",
               side_squared_strictly_greater_than=bound)
    if witness:
        # Search order X,Y,Z,W corresponds to A,C,D,B.
        report = search(dict(Q=first, T=second, P1=second, P2=first))
        square = max(report["squares"], key=lambda s: F(s["side_squared"]), default=None)
        out["witness"] = None
        if square:
            out["witness"] = dict(square, exceeds_bound=(
                F(square["side_squared"]) > bound if certified else None))
        if certified and (not square or
                report["finite_list_complete"] and not out["witness"]["exceeds_bound"]):
            raise ArithmeticError("polygonal search disagrees with the square-level test")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON input or - for standard input")
    parser.add_argument("--witness", action="store_true", help="also run exact square search")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data, witness=args.witness)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(out, indent=2, default=str))
    return 0 if out["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
