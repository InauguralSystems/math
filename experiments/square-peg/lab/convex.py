#!/usr/bin/env python3
"""Proof draft A32 (L55). Check two polygonal paths with endpoint clamping."""
import argparse
from fractions import Fraction as F
from itertools import product
import json
from math import lcm
from pathlib import Path
import sys

from elliptic import SIGNS, _edges, _face, _path
from search import _cube_vertices, _number, _reduce


def _extend(path, distance):
    """A horizontal extension represents a time clamped at an endpoint."""
    x, y = path[0]
    u, v = path[-1]
    return [(x-distance, y), *path, (u+distance, v)]


def _artificial(path, i):
    return i == 0 or i == len(path)-2


def _candidates(paths, left, right, D):
    # Enumerate by first artificial slot. The center must be within D of
    # that endpoint, even when the rest of the passages are very long.
    for first, (mu, _) in enumerate(SIGNS):
        path = paths[first]
        if mu > 0:
            lo, hi = max(left, path[-2][0]-D), right
        else:
            lo, hi = left, min(right, path[1][0]+D)
        if lo > hi:
            continue
        groups = []
        for i, (p, (m, _)) in enumerate(zip(paths, SIGNS)):
            # Cover all centers from lo through hi, including contacts.
            edges = _edges(p, lo if m > 0 else hi, m, F(0), hi-lo+D)
            groups.append([e for e in edges if i > first or _artificial(p, e[0]) == (i == first)])
        yield from product(*groups)


def _terms(mu, nu, x, y):
    """Contributions to four times (W_x, U_x-V_y, V_x+U_y, W_y)."""
    return mu*nu*x, mu*x-nu*y, nu*x+mu*y, mu*nu*y


def _rows(edges):
    # Eliminate the free center by using c = average of the four abscissas.
    base, slope = [], []
    for (mu, nu), (_, x, y, dx, dy) in zip(SIGNS, edges):
        base.append(_terms(mu, nu, x, y))
        slope.append(_terms(mu, nu, dx, dy))
    for values, changes in zip(zip(*base), zip(*slope)):
        row = (*changes, -sum(values))
        scale = lcm(*(q.denominator for q in row))
        yield [int(q*scale) for q in row]


def _center(edges, parameters):
    return sum(e[1]+t*e[3] for e, t in zip(edges, parameters))/4


def _clamps(upper, lower, left, right, D):
    paths = (upper, upper, lower, lower)
    report = {"systems": 0, "singular": 0, "violation": None}
    for edges in _candidates(paths, left, right, D):
        report["systems"] += 1
        rows, pivots = _reduce(_rows(edges))
        rank = len(pivots)
        report["singular"] += rank < 4
        if rows is None:
            continue
        vertices = [(_center(edges, t), t) for t in _cube_vertices(rows, rank)]
        if not vertices:
            continue
        a, u = min(vertices)
        b, v = max(vertices)
        if b < left or a > right:
            continue
        # A family may meet the center interval only between its vertices.
        c = max(a, left)
        weight = (c-a)/(b-a) if b > a else F(0)
        parameters = [s+weight*(t-s) for s, t in zip(u, v)]
        report["violation"] = {
            "x": c, "segments": [e[0] for e in edges], "parameters": parameters,
            "clamped_slots": [i for i, (p, e) in enumerate(zip(paths, edges))
                              if _artificial(p, e[0])]}
        break
    return report


def check(data):
    if not isinstance(data, dict):
        raise ValueError("expected an object with upper, lower and centers")
    raw = data.get("centers")
    if not isinstance(raw, (list, tuple)) or len(raw) != 2:
        raise ValueError("centers must be [left test, right test]")
    left, right = map(_number, raw)
    if left >= right:
        raise ValueError("test centers must increase strictly")
    axis = _number(data.get("axis", 0))
    upper, lower = _path(data, "upper"), _path(data, "lower")
    reasons = []
    for name, path, sign in (("upper", upper, 1), ("lower", lower, -1)):
        if path[0][0] > path[-1][0]:
            path.reverse()
        if not path[0][0] < left or not right < path[-1][0]:
            reasons.append(f"{name} endpoints must strictly straddle both centers")
        heights = [sign*(y-axis) for _, y in path]
        if min(heights) < 0 or 0 in heights[1:-1] or max(heights) == 0:
            reasons.append(f"{name} must stay strictly on its side of the axis except at the ends")

    D = (max(y for _, y in upper)-min(y for _, y in lower))/2
    faces, clamps, pattern = [], None, None
    if not reasons:
        a, b = _extend(upper, D), _extend(lower, D)
        faces = [_face(a, b, c, F(0), D) for c in (left, right)]
        x, y = (face["W_y"] for face in faces)
        if x is None or y is None:
            raise ArithmeticError("no fixed point for a horizontal face")
        if x[0] > 0 and y[1] < 0:
            pattern = "+-"
        elif x[1] < 0 and y[0] > 0:
            pattern = "-+"
        else:
            reasons.append("the W_y ranges must have strictly opposite signs")
        clamps = _clamps(a, b, left, right, D)
        if clamps["violation"] is not None:
            reasons.append("W_y can vanish with an endpoint clamped")
    return {"test": "A32", "proof": "Proof draft",
            "status": "inconclusive" if reasons else "certified", "reasons": reasons,
            "centers": [left, right], "axis": axis, "extension": D,
            "slots": ["++", "-+", "+-", "--"], "faces": faces,
            "pattern": pattern, "clamps": clamps}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=str))
    return 0 if result["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
