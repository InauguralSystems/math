#!/usr/bin/env python3
"""Proof draft A21 (L44). Test both faces of the five-variable square criterion."""
import argparse
from fractions import Fraction
from itertools import pairwise, product
import json
from math import lcm, prod
from pathlib import Path
import sys

from endpoint import point
from search import _cube_vertices, _number, _reduce


# The first two slots use the upper path, the last two the lower path.
SIGNS = ((1, 1), (-1, 1), (1, -1), (-1, -1))


def _path(data, name):
    raw = data.get(name)
    if not isinstance(raw, (list, tuple)) or len(raw) < 2:
        raise ValueError(f"{name} must contain at least two vertices")
    return [point(p) for p in raw]


def _edges(path, c, mu, d, D):
    """Only retain edges meeting the closed horizontal range for this slot."""
    lo, hi = (c+d, c+D) if mu > 0 else (c-D, c-d)
    for index, ((x, y), (u, v)) in enumerate(pairwise(path)):
        if min(x, u) <= hi and max(x, u) >= lo:
            yield index, x, y, u-x, v-y


def _rows(edges, c):
    # 4(x_i-c) + sum_j (nu_i mu_j - mu_i nu_j) y_j = 0.
    for i, (mu, nu) in enumerate(SIGNS):
        coefficients = [nu*m-mu*n for m, n in SIGNS]
        row = [k*edge[4] for k, edge in zip(coefficients, edges)]
        row[i] += 4*edges[i][3]
        row.append(4*(c-edges[i][1])-sum(k*e[2] for k, e in zip(coefficients, edges)))
        scale = lcm(*(q.denominator for q in row))
        yield [int(q*scale) for q in row]


def _value(edges, parameters, c):
    """Reconstruct the points and check all four horizontal equations."""
    points = [(x+t*dx, y+t*dy) for (_, x, y, dx, dy), t in zip(edges, parameters)]
    u = sum(mu*y for (mu, _), (_, y) in zip(SIGNS, points))/4
    v = sum(nu*y for (_, nu), (_, y) in zip(SIGNS, points))/4
    if any(x-c != mu*v-nu*u for (mu, nu), (x, _) in zip(SIGNS, points)):
        raise ArithmeticError("nonzero horizontal residual")
    return sum(mu*nu*y for (mu, nu), (_, y) in zip(SIGNS, points))/4


def _face(upper, lower, c, d, D):
    paths = (upper, upper, lower, lower)
    groups = [list(_edges(path, c, mu, d, D)) for path, (mu, _) in zip(paths, SIGNS)]
    total = prod(len(path)-1 for path in paths)
    systems = prod(map(len, groups))
    counts = {"combinations": total, "x_rejected": total-systems,
              "linear_systems": systems, "singular": 0, "feasible": 0, "vertices": 0}
    low = high = None
    for edges in product(*groups):
        rows, pivots = _reduce(_rows(edges, c))
        rank = len(pivots)
        counts["singular"] += rank < 4
        if rows is None:
            continue
        # A singular system can have a whole polytope of solutions. Every
        # linear extremum on this compact set occurs at a cube-slice vertex.
        vertices = set(_cube_vertices(rows, rank))
        counts["feasible"] += bool(vertices)
        counts["vertices"] += len(vertices)
        indices = tuple(e[0] for e in edges)
        for parameters in vertices:
            record = (_value(edges, parameters, c), indices, parameters)
            if low is None or record < low:
                low = record
            if high is None or record > high:
                high = record
    result = {"x": c, "counts": counts, "W_y": None, "extrema": []}
    if low is not None:
        result["W_y"] = [low[0], high[0]]
        result["extrema"] = [
            {"segments": list(indices), "parameters": list(parameters)}
            for _, indices, parameters in (low, high)
        ]
    return result


def check(data):
    if not isinstance(data, dict):
        raise ValueError("expected an object with lower, upper and centers")
    lower, upper = _path(data, "lower"), _path(data, "upper")
    raw = data.get("centers")
    if not isinstance(raw, (list, tuple)) or len(raw) != 2:
        raise ValueError("centers must be [left test, right test]")
    left, right = map(_number, raw)
    if left >= right:
        raise ValueError("test centers must increase strictly")

    bottom, top = [y for _, y in lower], [y for _, y in upper]
    d, D = (min(top)-max(bottom))/2, (max(top)-min(bottom))/2
    reasons = []
    if d <= 0:
        reasons.append("the upper path must lie strictly above the entire lower path")
    for name, path in (("lower", lower), ("upper", upper)):
        a, b = sorted((path[0][0], path[-1][0]))
        if a >= left-D or b <= right+D:
            reasons.append(f"{name} endpoints need strict clearance on both sides")

    faces = []
    pattern = None
    if not reasons:
        faces = [_face(upper, lower, c, d, D) for c in (left, right)]
        for face, name in zip(faces, ("left", "right")):
            if face["W_y"] is None:
                raise ArithmeticError(f"horizontal equations have no solution on the {name} face")
        a, b = (face["W_y"] for face in faces)
        if a[0] > 0 and b[1] < 0:
            pattern = "+-"
        elif a[1] < 0 and b[0] > 0:
            pattern = "-+"
        else:
            reasons.append("the two W_y ranges need strictly opposite signs")
    return {"test": "A21", "proof": "Proof draft",
            "status": "inconclusive" if reasons else "certified", "reasons": reasons,
            "centers": [left, right], "half_gap": [d, D], "pattern": pattern,
            "slots": ["++", "-+", "+-", "--"], "faces": faces}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=Fraction))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=str))
    return 0 if result["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
