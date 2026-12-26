#!/usr/bin/env python3
"""Proof draft A157. Two rhombus degrees and the intervening right trapezoids."""
import argparse
from fractions import Fraction as F
from itertools import combinations_with_replacement, pairwise
import json
from pathlib import Path
import sys

from clocktrap import _pieces
from components import _polygon
from endpoint import cross, sub
from fourgood import _corrections
from itinerary import Irregular
from observerbase import _good, _scale
from rootcuts import X, cuts
from sight import _add


def _mul(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def _rays():
    for name, direction in [("acute", 1), ("obtuse", -1)]:
        z = (direction*2*X, X*X-1)
        yield name, 1+X*X, z, z
    for a, b in [(1, 0), (2, 1), (1, 1), (1, 2), (0, 1)]:
        yield f"legs {a},{b}", 1-X, (0, X-1-a*X), (0, X-1-b*X)


def _hits(poly, gap, factors, select=_good):
    pieces = ((int(left+width/2), int(left+width/2+gap), v, r, dv, dr)
              for left, width, v, r, dv, dr in _pieces(poly, gap))
    yield from _piece_hits(poly, pieces, factors, select=select)


def _piece_hits(poly, pieces, factors, strict=False, fixed_vertex=None, select=_good):
    """Solve on affine base pieces with increasing piece parameter."""
    n = len(poly)-1
    den, s, q = factors
    edges = [sub(b, a) for a, b in pairwise(poly)]
    for i, l, v, r, dv, dr in pieces:
        w, dw = sub(r, v), sub(dr, dv)
        u, z = _add(_scale(den, v), _mul(s, w)), _add(_scale(den, r), _mul(q, w))
        du = _add(_scale(den, dv), _mul(s, dw))
        dz = _add(_scale(den, dr), _mul(q, dw))
        for j, k in combinations_with_replacement(range(i, l+1), 2):
            if i == k or j == l or (l == i+n and (i == j or k == l)):
                continue
            ds, dq = edges[j % n], edges[k % n]
            a = cross(ds, du)
            b = cross(ds, sub(u, _scale(den, poly[j % n])))
            c = cross(dq, dz)
            d = cross(dq, sub(z, _scale(den, poly[k % n])))
            equation = a*d-c*b
            if not equation:
                raise Irregular(f"dependent target lines on {(i, j, k, l)}")
            for root in cuts(equation):
                sign = root.sign
                if sign(a):
                    top, bottom = -b, a
                elif sign(c):
                    top, bottom = -d, c
                elif sign(b) or sign(d):
                    continue
                else:
                    raise Irregular("underdetermined base clock")
                sd = sign(bottom)
                if min(sd*sign(top), sd*sign(bottom-top)) < 0:
                    continue
                scale = den*bottom
                pts = (_add(_scale(scale, v), _scale(den*top, dv)),
                       _add(_scale(bottom, u), _scale(top, du)),
                       _add(_scale(bottom, z), _scale(top, dz)),
                       _add(_scale(scale, r), _scale(den*top, dr)))
                ids = (i, j, k, l)
                clocks = []
                for idx, pt in zip(ids, pts):
                    edge = edges[idx % n]
                    dim = 0 if edge[0] else 1
                    clocks.append((pt[dim]-scale*poly[idx % n][dim])/edge[dim])
                if any(min(sd*sign(y), sd*sign(scale-y)) < 0 for y in clocks):
                    continue
                if any(ids[m] == ids[m+1] and sd*sign(clocks[m+1]-clocks[m]) <= 0
                       for m in range(3)):
                    continue
                if any(not sign(y) or not sign(scale-y)
                       for position, y in enumerate(clocks) if position != fixed_vertex):
                    raise Irregular("hit at polygon vertex")
                if not select(poly, ids, pts, scale, sign):
                    continue
                if strict and (not sign(top) or not sign(bottom-top)):
                    raise Irregular("hit at base piece endpoint")
                direction = -sign(equation.derivative())
                if not direction:
                    raise Irregular("multiple selected hit")
                while not root.lo or root.hi == 1 or root.hi-root.lo > F(1, 10000):
                    root.refine()
                yield dict(edges=[e % n for e in ids], sign=direction,
                           coefficients=list(equation), interval=[root.lo, root.hi])


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a positive polygon")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    gaps = data.get("gaps")
    if not isinstance(gaps, list) or not gaps or any(type(g) not in (int, str) for g in gaps):
        raise ValueError("use gaps given by integers or rational strings")
    labels = [x for orb in _corrections(data, poly) for x in orb["labels"]]
    rows = []
    for gap in map(F, gaps):
        if not 0 < gap < len(poly)-1:
            raise ValueError("gap outside an open lap")
        if any(h["gap"] == gap for h in labels):
            raise Irregular("selected square at gap")
        predicted = sum(h["sign"] for h in labels if h["gap"] < gap)
        probes = []
        for name, *factors in _rays():
            hits = list(_hits(poly, gap, factors))
            direct = sum(h["sign"] for h in hits)
            if direct != predicted:
                raise ArithmeticError(f"mismatch at {gap}, {name}: {direct} vs {predicted}")
            row = dict(path=name, direct=direct, contacts=len(hits))
            if details:
                row["hits"] = hits
            probes.append(row)
        rows.append(dict(gap=gap, predicted=predicted, probes=probes))
    return dict(status="Proof draft", rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, OSError, Irregular) as exc:
        print(f"rhombfan: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
