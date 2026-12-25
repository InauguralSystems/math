#!/usr/bin/env python3
"""Proof draft A102 / L125. Exact fixed-slice parallelograms on Jordan polygons."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement
import json
from math import isqrt
import sys

from components import _polygon
from search import _cube_vertices, _number, _reduce


def _cells(poly, u):
    """Closed ordered time boxes, with one lap of lifted edge indices."""
    n = len(poly)-1
    signs = (1, -1, 1, -1)
    for i in range(n):
        for tail in combinations_with_replacement(range(i, i+n+1), 3):
            edges = (i,) + tail
            # With t_j = edges_j + x_j, a+c = (-t0+t1-t2+t3)/n.
            rhs = n*u + sum(s*k for s, k in zip(signs, edges))
            if abs(rhs) > 2:
                continue
            rows = [[-s*rhs.denominator for s in signs] + [rhs.numerator]]
            for axis in (0, 1):
                starts = [poly[k % n][axis] for k in edges]
                slopes = [poly[k % n+1][axis]-x for k, x in zip(edges, starts)]
                rows.append([s*x for s, x in zip(signs, slopes)] +
                            [-sum(s*x for s, x in zip(signs, starts))])
            reduced, pivots = _reduce(rows)
            if reduced is None:
                continue
            vertices = sorted(set(_cube_vertices(reduced, len(pivots))))
            if not vertices:
                continue
            times = [tuple(k+x for k, x in zip(edges, v)) for v in vertices]
            # The order cannot change inside this convex section. An ordered
            # collision forces the opposite side to vanish and u to be 0 or 1.
            a, b, y, z = times[0]
            if a < b < y < z < a+n:
                yield edges, times


def _sign(x, y, r):
    """Sign of x+y sqrt(r), using only rational comparisons."""
    if not y or not r:
        return (x > 0)-(x < 0)
    if not x or (x > 0) == (y > 0):
        return 1 if y > 0 else -1
    v = x*x-y*y*r
    return ((v > 0)-(v < 0)) * (1 if x > 0 else -1)


def _roots(poly):
    """Roots in [0,1] as (x,y,r) for x+y sqrt(r). Sample an identity."""
    c, b, a = map(F, poly)
    if not a:
        if b:
            t = -c/b
            if 0 <= t <= 1:
                yield t, 0, 0
        elif not c:
            for t in (F(0), F(1, 2), F(1)):
                yield t, 0, 0
        return
    h, r = -b/(2*a), (b*b-4*a*c)/(4*a*a)
    if r < 0:
        return
    root = F(isqrt(r.numerator), isqrt(r.denominator))
    for s in ((1,) if not r else (-1, 1)):
        if _sign(h, s, r) >= 0 and _sign(1-h, -s, r) >= 0:
            yield (h+s*root, 0, 0) if root*root == r else (h, s, r)


def _value(poly, root):
    c, b, a = map(F, poly)
    h, s, r = root
    return [c+b*h+a*(h*h+s*s*r), s*(b+2*a*h)]


def _tests(poly, scale, edges, times):
    n = len(poly)-1
    def at(k, t):
        return tuple((x+(t-k)*(y-x))/scale for x, y in
                      zip(poly[k % n], poly[k % n+1]))
    points = [at(k, t) for k, t in zip(edges, times)]
    a, b, y, z = points
    e, f = (tuple(v-u for u, v in zip(a, p)) for p in (b, z))
    if any(x+v != w+h for x, v, w, h in zip(a, y, b, z)):
        raise ArithmeticError("parallelogram residual")
    return (e[0]*f[0]+e[1]*f[1],
            e[0]**2+e[1]**2-f[0]**2-f[1]**2,
            e[0]*f[1]-e[1]*f[0])


def _witnesses(poly, scale, edges, times):
    lo, hi = times[0], times[-1]
    mid = [(x+y)/2 for x, y in zip(lo, hi)]
    values = [_tests(poly, scale, edges, t) for t in (lo, mid, hi)]
    polys = []
    for x, y, z in zip(*values):
        a = 2*(x+z-2*y)
        polys.append((x, z-x-a, a))
    for eq in polys[:2]:
        for root in _roots(eq):
            dot, diff, area = [_value(f, root) for f in polys]
            if _sign(*area, root[2]) <= 0:
                continue
            rect = not _sign(*dot, root[2])
            rhomb = not _sign(*diff, root[2])
            if not (rect or rhomb):
                raise ArithmeticError("quadratic residual")
            kind = "square" if rect and rhomb else "rectangle" if rect else "rhombus"
            h, s, r = root
            clocks = [[x+(y-x)*h, (y-x)*s] for x, y in zip(lo, hi)]
            yield kind, dict(edges=edges, radicand=r, times=clocks, area=area,
                             dot=dot, squared_length_difference=diff)


def check(data):
    poly, scale, orientation = _polygon(data, None)
    if orientation == "cw":
        poly.reverse()
    n = len(poly)-1
    u = _number(data.get("u", "1/2"))
    if not 0 < u < 1:
        raise ValueError("u must lie strictly between 0 and 1")
    graph = defaultdict(set)
    samples = defaultdict(dict)
    large = cells = 0
    for edges, times in _cells(poly, u):
        cells += 1
        keys = [tuple(t % n for t in row) for row in times]
        for v in keys:
            graph[keys[0]].add(v)
            graph[v].add(keys[0])
        if len(times) > 2:
            large += 1
            continue
        for kind, sample in _witnesses(poly, scale, edges, times):
            samples[keys[0]].setdefault(kind, sample)

    seen, parts = set(), []
    for start in sorted(graph):
        if start in seen:
            continue
        stack, vertices, witnesses = [start], set(), {}
        while stack:
            v = stack.pop()
            if v in seen:
                continue
            seen.add(v)
            vertices.add(v)
            stack.extend(sorted(graph[v]-seen))
            for key, witness in samples.get(v, {}).items():
                witnesses.setdefault(key, witness)
        invariant = (all(v[1:]+v[:1] in vertices for v in vertices)
                     if u == F(1, 2) else None)
        parts.append(dict(vertices=len(vertices), cyclic_invariant=invariant,
                          witnesses=witnesses))
    return dict(status="Proof draft", test="A102", lemma="L125",
                orientation=orientation, period=n, u=u, cells=cells,
                unsupported_cells=large, witness_search_complete=not large,
                components=parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon and optional u in JSON, or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as src:
                data = json.load(src, parse_float=F)
        print(json.dumps(check(data), default=str, indent=2))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
