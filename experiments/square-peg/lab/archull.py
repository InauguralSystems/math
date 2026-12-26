#!/usr/bin/env python3
"""Proof draft A136. Exact simultaneous interior test for a moving arc hull."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import sys

from components import _polygon, _turn
from endpoint import sub
from sight import _add, _roots, _rot, _step
from supportarc import _hull


def _samples(polys):
    """One rational in every complementary interval of a list of quadratics."""
    rationals = {F(0), F(1)}
    quadratics = set()
    for a, b, c in polys:
        if a:
            quadratics.add((b/a, c/a))
        elif b and 0 < -c/b < 1:
            rationals.add(-c/b)
    irrational = []
    for b, c in sorted(quadratics):
        for r in _roots(F(1), b, c):
            if 0 < r < 1:
                if isinstance(r, F):
                    rationals.add(r)
                else:
                    irrational.append(r)
    # Each irrational has a unique monic minimal polynomial. All roots in this
    # list are now distinct, even across different quadratic number fields.
    roots = sorted(rationals)+irrational
    scale = 1
    while True:
        cells = sorted((scale*r).__floor__() for r in roots)
        if all(v-u >= 2 for u, v in pairwise(cells)):
            return [F(u+v+1, 2*scale) for u, v in pairwise(cells)]
        scale *= 2


def _targets(a, d):
    offset = _rot(sub(a, d))
    return _add(a, offset), _add(d, offset)


def _polys(hull, p, q, anchor, moving):
    """The fixed part of the hull plus one moving point. Recover all signs."""
    def probes(t):
        z = _step(p, sub(q, p), t)
        a, d = (anchor, z) if moving == "d" else (z, anchor)
        b, c = _targets(a, d)
        for x, y in combinations(hull, 2):
            yield _turn(x, y, z)
            yield _turn(x, y, b)
            yield _turn(x, y, c)
        for x in hull:
            yield _turn(x, z, b)
            yield _turn(x, z, c)

    for low, c, high in zip(probes(-1), probes(0), probes(1), strict=True):
        yield (high+low)/2-c, (high-low)/2, c


def _inside(hull, pt):
    return len(hull) >= 3 and all(_turn(x, y, pt) > 0 for x, y in zip(hull, hull[1:]+hull[:1]))


def _edge(arc, p, q, anchor, moving):
    base = _hull(arc)
    samples = _samples(_polys(base, p, q, anchor, moving))
    for t in samples:
        z = _step(p, sub(q, p), t)
        whole = _hull(base+[z])
        a, d = (anchor, z) if moving == "d" else (z, anchor)
        b, c = _targets(a, d)
        if _inside(whole, b) and _inside(whole, c):
            return len(samples), dict(parameter=t, square=(a, b, c, d), hull=whole)
    return len(samples), None


def _marks(data, n):
    marks = data.get("marks")
    if not isinstance(marks, list) or len(marks) < 3 or any(
            type(m) is not int or not 0 <= m < n for m in marks):
        raise ValueError("give at least three vertex indices under marks")
    if sorted(set(marks)) != marks:
        raise ValueError("marks must be strictly increasing")
    return marks


def check(data, details=False):
    path, scale, direction = _polygon(data, None)
    if direction != "ccw":
        raise ValueError("use a positive traversal")
    poly = [tuple(F(t, scale) for t in p) for p in path[:-1]]
    n = len(poly)
    marks = _marks(data, n)
    loop = [marks[-1]-n]+marks+[marks[0]+n]
    edges = []
    for lo, mid, hi in zip(loop, loop[1:], loop[2:]):
        for j in range(lo, hi):
            if j < mid:
                arc = [poly[t % n] for t in range(j+1, hi+1)]
                moving, anchor = "a", poly[hi % n]
            else:
                arc = [poly[t % n] for t in range(lo, j+1)]
                moving, anchor = "d", poly[lo % n]
            pieces, failure = _edge(arc, poly[j % n], poly[(j+1) % n], anchor, moving)
            edges.append(dict(mark=mid, moving=moving, edge=j % n, intervals=pieces,
                              violation=failure))
    failures = [item for item in edges if item["violation"]]
    out = dict(status="Proof draft", marks=marks, edges=len(edges),
               intervals=sum(item["intervals"] for item in edges),
               failed_edges=len(failures), certifies_cyclic_square=not failures)
    if failures:
        out["first_violation"] = failures[0]
    if details:
        out["sweeps"] = edges
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, OSError, ArithmeticError) as exc:
        print(f"archull: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
