#!/usr/bin/env python3
"""Proof draft A166. Trace the lower equation on affine graph pairs."""
import argparse
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import sys

from cuspray import _banks, _value
from prism import _clip


def _area(rows, k, a, b):
    if b < a:
        return -_area(rows, k, b, a)
    cuts = [a]+[r[0] for r in rows if a < r[0] < b]+[b]
    return sum((v-u)*(_value(rows, u, k)+_value(rows, v, k))/2
               for u, v in pairwise(cuts))


def _walls(rows):
    """Return the nonempty parts of F=0 clipped to 0<=s,z and h>=0."""
    pieces = list(pairwise(rows))
    for (a, b), (c, d), (e, g) in product(pieces, repeat=3):
        cell = [(a[0], c[0]), (b[0], c[0]), (b[0], d[0]), (a[0], d[0])]

        def h(p):
            return _value(rows, p[0], 2)-_value(rows, p[1], 1)

        def z(p):
            return p[1]-h(p)

        def equation(p):
            return _value(rows, p[1], 1)+p[0]-p[1]-_value(rows, z(p), 1)

        for fn in (h, lambda p: p[0]-h(p), lambda p: z(p)-e[0],
                   lambda p: g[0]-z(p), equation, lambda p: -equation(p)):
            cell = _clip(cell, fn)
            if not cell:
                break
        if cell:
            yield cell


def _point(rows, ell, q, x):
    height = lambda v: _value(rows, v, 2)
    h = height(q)-_value(rows, x, 1)
    d = x-q
    s, z, y = q-h, x-h, height(q)-d
    if min(s, z, h) < 0 or y != _value(rows, z, 1)+h:
        raise ArithmeticError("wall reconstruction failed")
    action = _area(rows, 2, s, q)-_area(rows, 1, z, x)-(h*h-d*d)/2
    record = all(height(r)+ell*r >= height(s)+ell*s for r in
                 [q]+[p[0] for p in rows if s < p[0] < q])
    bound = ((1-ell)*h-(1+ell)*d)**2/(2*(1+ell*ell))
    gap = height(s)-y
    if gap > 0 and record and action <= bound:
        raise ArithmeticError("strict action bound failed")
    return dict(q=q, x=x, s=s, z=z, y=y, gap=gap, record=record,
                action=action, bound=bound)


def _case(data, details):
    rows = _banks(data)
    ell, large = [max(abs((b[k]-a[k])/(b[0]-a[0])) for a, b in pairwise(rows))
                  for k in (1, 2)]
    if ell > 1 or ell*large > 1:
        raise ValueError("use a lower constant at most one and product at most one")
    vertices, edges = {}, set()
    faces = 0
    for cell in _walls(rows):
        faces += int(len(cell) >= 3)
        for p in cell:
            if p not in vertices:
                vertices[p] = _point(rows, ell, *p)
        for p, r in pairwise(cell+cell[:1]):
            if p != r:
                edges.add(tuple(sorted((p, r))))
    folds = 0
    for p, r in edges:
        a, b = vertices[p], vertices[r]
        left, right = a["s"], b["s"]
        integral = (a["y"]+b["y"])*(right-left)/2-_area(rows, 2, left, right)
        if b["action"]-a["action"] != integral:
            raise ArithmeticError("action increment mismatch")
        folds += int((r[1]-p[1])*(right-left) < 0)
    result = dict(lower=ell, upper=large, vertices=len(vertices), edges=len(edges),
                  flat_cells=faces, reversed_edges=folds,
                  strict_records=sum(p["gap"] > 0 and p["record"] for p in vertices.values()))
    if details:
        result.update(points=[vertices[p] for p in sorted(vertices)], segments=sorted(edges))
    return result


def check(data, details=False):
    cases = data.get("cases")
    if not isinstance(cases, list) or not cases or not all(isinstance(c, dict) for c in cases):
        raise ValueError("supply graph cases")
    return dict(status="Proof draft", rows=[_case(c, details) for c in cases])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, OSError) as exc:
        print(f"cuspaction: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
