#!/usr/bin/env python3
"""Proof draft A92 / L115. Exact quarter-turn map on a piecewise linear graph."""
import argparse
from fractions import Fraction as F
from itertools import pairwise, product
import json
import sys

from endpoint import point, sub, cross


def _pieces(graph):
    """Extend horizontally at each end. Mark an infinite bound with None."""
    if not isinstance(graph, list) or len(graph) < 2:
        raise ValueError("supply a graph with at least two vertices")
    points = list(map(point, graph))
    yield None, points[0][0], F(0), points[0][1]
    for (x, y), (z, w) in pairwise(points):
        if x >= z:
            raise ValueError("graph abscissas must be strictly increasing")
        slope = (w-y)/(z-x)
        yield x, z, slope, y-slope*x
    yield points[-1][0], None, F(0), points[-1][1]


def _inside(x, piece):
    lo, hi = piece[:2]
    return (lo is None or x >= lo) and (hi is None or x <= hi)


def _height(x, pieces):
    _, _, a, c = next(p for p in pieces if _inside(x, p))
    return a*x+c


def _columns(a, b, inverse):
    # Columns for the two parameters x, X. The inverse query fixes C.
    if inverse:
        return (-a, 1), (1+b, b-1)
    return (1-a, 1+a), (b, -1)


def _solve(cols, z):
    u, v = cols
    det = cross(u, v)
    return cross(z, v)/det, cross(u, z)/det


def _apply(cols, x, X):
    u, v = cols
    return (u[0]*x+v[0]*X, u[1]*x+v[1]*X)


def _read(z, pieces, inverse):
    answers = set()
    for p, q in product(pieces, repeat=2):
        a, c = p[2:]
        b, d = q[2:]
        offset = d-c, d if inverse else c
        x, X = _solve(_columns(a, b, inverse), sub(z, offset))
        if _inside(x, p) and _inside(X, q):
            answers.add((x, X))
    if len(answers) != 1:
        raise ArithmeticError("the graph coordinates were not unique")
    x, X = answers.pop()
    y, Y = _height(x, pieces), _height(X, pieces)
    P, D = (x, y), (X, Y)
    Q, C = (x+Y-y, y+x-X), (X+Y-y, Y+x-X)
    if (C if inverse else Q) != z:
        raise ArithmeticError("affine reconstruction failed")
    if (Q[1] > _height(Q[0], pieces)) != (x > X):
        raise ArithmeticError("wrong side of graph")
    return dict(P=P, Q=Q, C=C, D=D, above=x > X, horizontal_drop=x-X)


def _bounds(L):
    """Check all corners of the box for two divided differences and a direction."""
    # 1-2L-L^2 bounds the negative of both Jacobians from below.
    if 1-2*L-L*L <= 0:
        raise ValueError("slope bound must satisfy 2L + L^2 < 1")
    extremes = []
    for a, b, e in product((-L, L), repeat=3):
        q, c = _columns(a, b, False), _columns(a, b, True)
        dx, dy = _apply(q, *_solve(c, (e, 1)))
        if dx <= 0 or dy <= 0:
            raise ArithmeticError("inverse cone is not in the first quadrant")
        extremes.append((dy/dx, a, b, e))
    slope, a, b, e = min(extremes)
    if slope != (1-L)/(1+L):
        raise ArithmeticError("unexpected inverse direction bound")
    return dict(slope_bound=L, determinant_lower=1-2*L-L*L,
                inverse_min_slope=slope, minimizing_slopes=[a, b, e],
                slope_margin=slope-L, intermediate_slope=(slope+L)/2)


def check(data):
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    pieces = list(_pieces(data.get("graph")))
    L = max(abs(p[2]) for p in pieces)
    report = dict(status="Proof draft", test="A92", lemma="L115",
                  bounds=_bounds(L), cells=len(pieces)**2)
    area_q = area_c = F(0)
    for p, q in product(pieces, repeat=2):
        a, b = p[2], q[2]
        u, v = (cross(*_columns(a, b, inv)) for inv in (False, True))
        if u != v or u >= 0:
            raise ArithmeticError("Jacobian check failed")
        if None not in p[:2]+q[:2]:
            size = (p[1]-p[0])*(q[1]-q[0])
            area_q -= size*u
            area_c -= size*v
    report.update(area_Q=area_q, area_C=area_c)
    for key in ("forward", "inverse"):
        queries = data.get(key, [])
        if not isinstance(queries, list):
            raise ValueError("queries must be lists of points")
        report[key] = [_read(point(z), pieces, key == "inverse") for z in queries]
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="graph JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
