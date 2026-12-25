#!/usr/bin/env python3
"""A63 / L86. Status: Proof draft. Translate a nonsupport arc into a polygon."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
import sys

from components import _polygon
from endpoint import cross, direct_winding, intersects, point, sub
from supportarc import _at, _hull, _lines


def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def inverse(a):
    x, y = a
    d = x*x+y*y
    return x/d, -y/d


def _edges(path):
    return pairwise(path + path[:1])


def _cuts(paths):
    """Abscissas at which segment incidence or vertical order can change."""
    segments = {tuple(sorted(edge)) for path in paths for edge in _edges(path)}
    xs = {p[0] for edge in segments for p in edge}
    for (a, b), (c, d) in combinations(segments, 2):
        if max(a[0], c[0]) >= min(b[0], d[0]):
            continue  # vertical segments and end-only contacts add no cuts
        u, v = sub(b, a), sub(d, c)
        det = cross(u, v)
        if det and intersects(a, b, c, d):
            xs.add(a[0] + u[0]*cross(sub(c, a), v)/det)
    return sorted(xs)


def _heights(path, x):
    for (a, b), (c, d) in _edges(path):
        if min(a, c) < x < max(a, c):
            yield b+(x-a)*(d-b)/(c-a)


def _bands(x, anchor, fixed, obstacles):
    """Midpoints of all strict fits in a slab, tagged by fixed-point location."""
    events = defaultdict(lambda: [0, 0, 0])
    for i, path in enumerate((anchor, fixed)):
        for y in _heights(path, x):
            events[y][i] ^= 1
    for obstacle in obstacles:
        ys = list(_heights(obstacle, x))
        if ys:
            events[min(ys)][2] += 1
            events[max(ys)][2] -= 1
    inside = other = blocked = 0
    for lo, hi in pairwise(sorted(events)):
        a, b, c = events[lo]
        inside ^= a
        other ^= b
        blocked += c
        if inside and not blocked:
            yield (x, (lo+hi)/2), "inside" if other else "outside"


def strictly_inside(poly, path):
    """Check whole segments, including tangencies and overlaps."""
    return (not any(intersects(a, b, c, d) for a, b in pairwise(path)
                    for c, d in _edges(poly)) and bool(direct_winding(poly, path[0])))


def translations(poly, arc, factor):
    """Moving path z+(1-1/factor)*arc and fixed point factor*z."""
    scale = sub((1, 0), inverse(factor))
    moving = [mul(scale, u) for u in arc]
    anchor = [sub(p, moving[0]) for p in poly]
    fixed = [mul(inverse(factor), p) for p in poly]
    # An edge pair meets precisely on its closed difference parallelogram.
    obstacles = [[sub(a, c), sub(b, c), sub(b, d), sub(a, d)]
                 for a, b in _edges(poly) for c, d in pairwise(moving)]
    cuts = _cuts([anchor, fixed] + obstacles)
    found = {}
    for left, right in pairwise(cuts):
        for z, side in _bands((left+right)/2, anchor, fixed, obstacles):
            if side in found:
                continue
            path = [(z[0]+p[0], z[1]+p[1]) for p in moving]
            q = mul(factor, z)
            if (not strictly_inside(poly, path) or
                    any(intersects(a, b, q, q) for a, b in _edges(poly)) or
                    bool(direct_winding(poly, q)) != (side == "inside")):
                raise ArithmeticError("translation witness failed direct verification")
            found[side] = dict(translation=z, fixed_point=q, moving_path=path)
        if len(found) == 2:
            break
    return dict(multiplier=scale, fits=bool(found), witnesses=found)


def check(data):
    path, denominator, orientation = _polygon(data, None)
    poly = [tuple(F(x, denominator) for x in p) for p in path[:-1]]
    lam = point(data.get("lambda"))
    if not lam[1]:
        raise ValueError("lambda must be nonreal")
    n = len(poly)
    faces = list(_lines(_hull(poly)))
    on = [{i for i, line in enumerate(faces) if not _at(line, p)} for p in poly]
    marks = [i for i in range(n) if on[i]]
    arcs = []
    for a, b in zip(marks, marks[1:]+[marks[0]+n]):
        if b == a+1 and on[a] & on[b % n]:
            continue
        ids = [i % n for i in range(a, b+1)]
        arc = [poly[i] for i in ids]
        fixed_r = translations(poly, arc, lam)
        fixed_l = translations(poly, arc, inverse(lam))
        excluded = set()
        for result, incident in ((fixed_r, "XU"), (fixed_l, "UV")):
            if "inside" in result["witnesses"]:
                excluded.add("VX")
            if "outside" in result["witnesses"]:
                excluded.add(incident)
        arcs.append(dict(indices=ids, fixed_R=fixed_r, fixed_L=fixed_l,
                         excluded_gaps=sorted(excluded),
                         all_degrees_zero=len(excluded) >= 2))
    return dict(status="Proof draft", test="A63", lemma="L86",
                polygon_orientation=orientation, support_vertices=marks,
                coefficient=lam, arcs=arcs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON path or - for standard input")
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
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
