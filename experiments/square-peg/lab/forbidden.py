#!/usr/bin/env python3
"""Proof draft A104 / L127. Equal-radius pair obstructions at polygon vertices."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
import sys

from components import _polygon
from endpoint import cross, dot, sub
from halfturn import _roots, _sign


def _add(p, t, v):
    return tuple(x+t*y for x, y in zip(p, v))


def _cuts(edges, maximum):
    """Partition squared radii by vertex, tangent and quarter-turn events."""
    cuts = {F(0), F(maximum, 2), F(maximum)}
    for p, v in edges:
        cuts.add(F(dot(p, p)))
        t = F(-dot(p, v), dot(v, v))
        if 0 < t < 1:
            z = _add(p, t, v)
            cuts.add(dot(z, z))
        for a, b in edges:
            q, w = (-a[1], a[0]), (-b[1], b[0])
            den = cross(v, w)
            if not den:
                # On a common line the same radial branches coincide up
                # to a vertex or a tangency, both already recorded.
                continue
            delta = sub(q, p)
            t, u = F(cross(delta, w), den), F(cross(delta, v), den)
            if 0 <= t <= 1 and 0 <= u <= 1:
                z = _add(p, t, v)
                cuts.add(dot(z, z))
    return sorted(cuts)


def _points(edges, radius2):
    for j, (p, v) in enumerate(edges):
        poly = dot(p, p)-radius2, 2*dot(p, v), dot(v, v)
        for h, s, r in _roots(poly):
            if not _sign(1-h, -s, r):  # Use [0,1) once per edge.
                continue
            yield (j, h, s, r), (_add(p, h, v), (s*v[0], s*v[1]), r)


def _dot_sign(first, second):
    """Sign of (a+b sqrt(r)) + (c+d sqrt(r)) sqrt(s)."""
    x, y, r = first
    z, w, s = second
    a, b, c, d = dot(x, z), dot(y, z), dot(x, w), dot(y, w)
    m, n = _sign(a, b, r), _sign(c, d, r)
    if not n or not s or m == n:
        return m
    if not m:
        return n
    return m*_sign(a*a+b*b*r-s*(c*c+d*d*r), 2*(a*b-s*c*d), r)


def _mark(poly, scale, k):
    ring = [sub(p, poly[k]) for p in poly]
    maximum = max(dot(p, p) for p in ring)
    edges = [(p, sub(q, p)) for p, q in pairwise(ring)]
    cuts = _cuts(edges, maximum)
    witnesses = {}
    for lo, hi in pairwise(cuts):
        for radius2 in ((lo+hi)/2, hi):
            for (t, p), (u, q) in combinations(_points(edges, radius2), 2):
                sign = _dot_sign(p, q)
                if not sign or (sign > 0 and 2*radius2 >= maximum):
                    continue
                kind = "acute" if sign > 0 else "obtuse"
                witnesses.setdefault(kind, dict(squared_radius=radius2/(scale*scale),
                                                clocks=[t, u], dot_sign=sign))
    return dict(vertex=k, max_squared=F(maximum, scale*scale), intervals=len(cuts)-1,
                pair_witnesses=witnesses, excludes=[name for name in ("acute", "obtuse")
                                                  if name not in witnesses])


def _criteria(x, y):
    results = {}
    for i, j in combinations(x, 2):
        mid = next((k for k in y if i < k < j), None)
        out = next((k for k in y if k < i or k > j), None)
        if mid is not None and out is not None:
            results["alternating"] = [i, mid, j, out]
            break
    if min(len(x), len(y)) >= 3:
        results["three_each"] = [x[:3], y[:3]]
    # Every polygon vertex has a graph neighborhood.
    if x and y:
        results["local_graphs"] = [x[0], y[0]]
    return results


def check(data):
    poly, scale, orientation = _polygon(data, None)
    n = len(poly)-1
    indices = data.get("vertices", list(range(n)))
    if not isinstance(indices, list) or not indices or any(
            type(j) is not int or not 0 <= j < n for j in indices):
        raise ValueError("vertices must be a nonempty list of zero-based vertex indices")
    marks = [_mark(poly, scale, j) for j in sorted(set(indices))]
    x, y = ([m["vertex"] for m in marks if name in m["excludes"]]
            for name in ("acute", "obtuse"))
    return dict(status="Proof draft", test="A104", lemma="L127", orientation=orientation,
                marks=marks, no_acute=x, no_obtuse=y, criteria=_criteria(x, y))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon with optional vertex indices in JSON, or -")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as src:
                data = json.load(src, parse_float=F)
        print(json.dumps(check(data), default=str, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
