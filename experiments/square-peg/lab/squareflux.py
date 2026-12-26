#!/usr/bin/env python3
"""Proof draft A113 / L136. Exact overlap areas and signed flux on orthogonal polygons."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise, product
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import direct_winding, dot, point, sub


def _move(p, velocity, t):
    return tuple(a+t*b for a, b in zip(p, velocity))


def _area(poly, offsets, t, ids):
    """Common area by the rectangular subdivision from all translated vertex coordinates."""
    lines = [sorted({p[k]-t*offsets[i][k] for p in poly for i in ids}) for k in (0, 1)]
    total = F(0)
    for (x, u), (y, v) in product(*map(pairwise, lines)):
        mid = ((x+u)/2, (y+v)/2)
        if all(direct_winding(poly[:-1], _move(mid, offsets[i], t)) for i in ids):
            total += (u-x)*(v-y)
    return total


def _balance(poly, offsets, t, ids):
    """Per-corner outward normal integral, computed on the original boundary."""
    result = {}
    for j in ids:
        shifts = [sub(offsets[i], offsets[j]) for i in ids if i != j]
        normal = (F(0), F(0))
        for a, b in pairwise(poly):
            dx, dy = sub(b, a)
            k = int(dx == 0)
            breaks = {F(0), F(1)}
            for shift in shifts:
                for p in poly[:-1]:
                    s = (p[k]-a[k]-t*shift[k])/(b[k]-a[k])
                    if 0 < s < 1:
                        breaks.add(s)
            for lo, hi in pairwise(sorted(breaks)):
                mid = _move(a, (dx, dy), (lo+hi)/2)
                if all(direct_winding(poly[:-1], _move(mid, shift, t)) for shift in shifts):
                    normal = _move(normal, (dy, -dx), hi-lo)
        result[j] = normal
    if any(sum(column) for column in zip(*result.values())):
        raise ArithmeticError("translation balance failed")
    return result


def _integrated(poly, offsets, cuts, ids):
    total = {i: (F(0), F(0)) for i in ids}
    for lo, hi in pairwise(cuts):
        for j, v in _balance(poly, offsets, (lo+hi)/2, ids).items():
            total[j] = _move(total[j], v, hi-lo)
    return total


def _pivot(normals, offsets, i):
    return sum(dot(sub(offsets[j], offsets[(i+2) % 4]), v)
               for j, v in normals.items() if j != i)


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    poly = [tuple(F(z, scale) for z in p) for p in raw]
    if orientation != "ccw" or any(a[0] != b[0] and a[1] != b[1] for a, b in pairwise(poly)):
        raise ValueError("supply a counterclockwise orthogonal polygon")
    x, y = point(data.get("direction"))
    if x*x+y*y != 1 or not x*y or abs(x) == abs(y):
        raise ValueError("use a unit direction off the axes and diagonals")
    length = data.get("side")
    if isinstance(length, bool) or not isinstance(length, (int, str, F)):
        raise ValueError("supply a nonnegative rational side length in side")
    r = F(length)
    if r < 0:
        raise ValueError("negative side length")
    v = [(F(0), F(0)), (x, y), (x-y, x+y), (-y, x)]
    ids = range(4)
    cuts = {r}
    for k in (0, 1):
        levels = {p[k] for p in poly}
        for i, j in combinations(ids, 2):
            for a, b in product(levels, repeat=2):
                t = (a-b)/(v[i][k]-v[j][k])
                if t > r:
                    cuts.add(t)
    cuts = sorted(cuts)
    area4 = _area(poly, v, r, ids)
    full = _integrated(poly, v, cuts, ids)
    pivots = []
    for i in ids:
        triple = [j for j in ids if j != i]
        area3 = _area(poly, v, r, triple)
        total = _pivot(_integrated(poly, v, cuts, triple), v, i)
        inside = _pivot(full, v, i)
        if total != area3:
            raise ArithmeticError("triangle area identity failed")
        pivots.append(dict(index=i, area3=area3, inside=inside, outside=total-inside))
    mean = sum(w["area3"] for w in pivots)/4
    inner = sum(w["inside"] for w in pivots)/2
    outer = sum(w["outside"] for w in pivots)/2
    if inner != area4 or outer != 2*mean-area4 or inner > outer:
        raise ArithmeticError("four-corner identity failed")
    out = dict(status="Proof draft", test="A113", lemma="L136", area4=area4,
               mean_area3=mean, inside_flux=inner, outside_flux=outer,
               difference=outer-inner, intervals=len(cuts)-1)
    if details:
        out.update(pivots=pivots, cuts=cuts)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="orthogonal polygon, unit direction and side length, or -")
    parser.add_argument("--details", action="store_true", help="report the four pivots and breakpoints")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F), args.details)
    except (OSError, ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
