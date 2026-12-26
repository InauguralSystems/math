#!/usr/bin/env python3
"""Proof draft A64 / L87. Exact winding circuits of comparison points."""
import argparse
from fractions import Fraction as F
from itertools import product, pairwise
from math import gcd, lcm
import json
import sys

from components import _polygon, _turn
from directional import distance2
from endpoint import cross, dot, sub, direct_winding, intersects
from supportarc import _hull


MODES = ("inside", "quarter", "diagonal")


def _column(poly, x, bound):
    ys = {-bound, bound}
    for a, b in pairwise(poly):
        if a[0] == b[0] == x:
            ys.update((a[1], b[1]))
        elif min(a[0], b[0]) <= x <= max(a[0], b[0]):
            ys.add(a[1]+F((b[1]-a[1])*(x-a[0]), b[0]-a[0]))
    for low, high in pairwise(sorted(ys)):
        z = (x, (low+high)/2)
        if not any(intersects(a, b, z, z) for a, b in pairwise(poly)):
            yield bool(direct_winding(poly[:-1], z)), ((x, low), (x, high))


def _cells(poly):
    """Open trapezoids in slabs and open seam intervals at vertex abscissas."""
    bound = 8*max(abs(a) for p in poly for a in p)+1
    xs = sorted({-bound, bound, *(p[0] for p in poly)})
    cells = {True: [], False: []}
    for x in xs[1:-1]:
        for side, seam in _column(poly, x, bound):
            cells[side].append(seam)
    for x, y in pairwise(xs):
        edges = [(-bound, -bound), (bound, bound)]
        for a, b in pairwise(poly):
            if min(a[0], b[0]) <= x and max(a[0], b[0]) >= y:
                slope = F(b[1]-a[1], b[0]-a[0])
                edges.append(tuple(a[1]+slope*(u-a[0]) for u in (x, y)))
        edges.sort(key=sum)
        for i, (low, high) in enumerate(pairwise(edges)):
            corners = [(x, low[0]), (x, high[0]), (y, low[1]), (y, high[1])]
            cells[bool(i % 2)].append(tuple(_hull(corners)))
    return cells


def _incidence(cells):
    """All supercells, including the cell itself."""
    out = [[i] for i in range(len(cells))]
    for i, line in enumerate(cells):
        if len(line) != 2:
            continue
        for j, hull in enumerate(cells):
            if len(hull) > 2 and all(_turn(a, b, z) >= 0 for a, b in
                                     zip(hull, hull[1:]+hull[:1]) for z in line):
                out[i].append(j)
    return out


def _residual(t, p, q, mode, sign):
    if mode == "inside":
        a, b = sub(t, p), sub(q, p)
    elif mode == "quarter":
        a, b = sub(q, t), sub(p, t)
    else:
        a, b = sub(q, p), sub(p, t)
    return a[0]+sign*b[1], a[1]-sign*b[0]


def _feasible(points):
    """Is zero in the relative interior of the convex hull?"""
    unique = set(points)
    if len(unique) == 1:
        return (0, 0) in unique
    a = next(v for v in unique if v != (0, 0))
    if all(cross(a, v) == 0 for v in unique):
        return any(dot(a, v) < 0 for v in unique)
    hull = _hull(unique)
    return len(hull) > 2 and all(cross(x, y) > 0 for x, y in zip(hull, hull[1:]+hull[:1]))


def _weights(points):
    """Start with one copy of each vector, cancel the sum in the positive cone."""
    target = tuple(-sum(z) for z in zip(*points))
    weights = [F(1)]*len(points)
    if target != (0, 0):
        for i, a in enumerate(points):
            if not cross(a, target) and dot(a, target) > 0:
                weights[i] += F(dot(a, target), dot(a, a))
                break
            for j, b in enumerate(points):
                d = cross(a, b)
                if d and cross(target, b)*d >= 0 and cross(a, target)*d >= 0:
                    weights[i] += F(cross(target, b), d)
                    weights[j] += F(cross(a, target), d)
                    break
            else:
                continue
            break
        else:
            raise ArithmeticError("failed to distribute positive weights")
    total = sum(weights)
    return [w/total for w in weights]


def _witness(poly, regions, key, mode, sign, scale):
    n = len(poly)-1
    u, j, k = key
    clocks = [u] if u < n else [u-n, u-n+1]
    triples = list(product(clocks, regions[0][j], regions[1][k]))
    weights = _weights([_residual(poly[t], p, q, mode, sign) for t, p, q in triples])
    avg = [sum(w*x for w, x in zip(weights, coord)) for coord in
           zip(*((t, *p, *q) for t, p, q in triples))]
    return [avg[0]/n]+[v/scale for v in avg[1:]]


def _graph(poly, regions, mode, sign):
    n = len(poly)-1
    boundary = [(p,) for p in poly[:-1]]+list(pairwise(poly))
    supers = [[i, n+i, n+(i-1) % n] for i in range(n)] + [[i+n] for i in range(n)]
    up, vp = map(_incidence, regions)
    graph = {}
    for a, t in enumerate(boundary):
        for b, p in enumerate(regions[0]):
            for c, q in enumerate(regions[1]):
                if _feasible(_residual(*triple, mode, sign) for triple in product(t, p, q)):
                    graph[a, b, c] = []
    for key in graph:
        a, b, c = key
        for top in product(supers[a], up[b], vp[c]):
            if top != key and top in graph:
                shift = -int(a == 0 and top[0] == 2*n-1)
                graph[key].append((top, shift))
                graph[top].append((key, -shift))
    return graph


def _circuits(graph):
    """Spanning-forest lap potentials give generators and a sample based loop."""
    reached = {}
    total = 0
    count = 0
    witness = []
    parent = {}

    def route(key):
        path = []
        while key is not None:
            path.append((key, reached[key]))
            key = parent[key]
        return path

    for root in graph:
        if root in reached:
            continue
        count += 1
        reached[root] = 0
        parent[root] = None
        queue = [root]
        for key in queue:
            for other, shift in graph[key]:
                value = reached[key]+shift
                if other not in reached:
                    reached[other] = value
                    parent[other] = key
                    queue.append(other)
                turn = value-reached[other]
                total = gcd(total, turn)
                if turn and not witness:
                    witness = route(key)[::-1]+[(k, t+turn) for k, t in route(other)]
    return count, total, witness


def verify(poly, mode, sign, loop):
    """Independently verify each affine piece, including stationary U."""
    n = len(poly)-1
    if len(loop) < 2 or loop[-1][1:] != loop[0][1:]:
        return False
    turn = loop[-1][0]-loop[0][0]
    if not turn or turn % 1:
        return False
    for t, a, b, c, d in loop:
        j = int((t % 1)*n)
        x = (t*n) % 1
        u = tuple(p+x*(q-p) for p, q in zip(poly[j], poly[j+1]))
        if _residual(u, (a, b), (c, d), mode, sign) != (0, 0):
            return False
    for a, b in pairwise(loop):
        lo, hi = sorted((a[0]*n, b[0]*n))
        if hi > lo//1+1:
            return False
        for i in (1, 3):
            if any(intersects(a[i:i+2], b[i:i+2], p, q) for p, q in pairwise(poly)):
                return False
    return (bool(direct_winding(poly[:-1], loop[0][1:3])) and
            bool(direct_winding(poly[:-1], loop[0][3:])) == (mode == "inside"))


def _clearance(poly, loop):
    # Disjoint segments have a minimizing pair with at least one endpoint.
    def distances(a, b, p, q):
        for x in (a, b):
            yield distance2([sub(x, p), sub(x, q)])
        for x in (p, q):
            yield distance2([sub(x, a), sub(x, b)])

    return min(d for left, right in pairwise(loop) for i in (1, 3)
               for p, q in pairwise(poly)
               for d in distances(left[i:i+2], right[i:i+2], p, q))


def check(data):
    poly, scale, orientation = _polygon(data, None)
    raw = [(F(x, scale), F(y, scale)) for x, y in poly]
    cells = _cells(poly)
    den = lcm(*(a.denominator for group in cells.values() for h in group for p in h for a in p))
    scaled = {k: [tuple((int(x*den), int(y*den)) for x, y in h) for h in group]
              for k, group in cells.items()}
    poly = [(x*den, y*den) for x, y in poly]
    rows = []
    for mode, sign in product(MODES, (1, -1)):
        regions = scaled[True], scaled[mode == "inside"]
        graph = _graph(poly, regions, mode, sign)
        count, generator, circuit = _circuits(graph)
        row = dict(mode=mode, sign=sign, cells=len(graph), components=count,
                   winding_gcd=generator)
        if circuit:
            loop = []
            for key, t in circuit:
                sample = _witness(poly, regions, key, mode, sign, scale*den)
                sample[0] += t
                loop.append(sample)
            if not verify(raw, mode, sign, loop):
                raise ArithmeticError("circuit failed affine verification")
            row.update(winding=int(loop[-1][0]-loop[0][0]), sample=loop,
                       clearance_squared=_clearance(raw, loop))
        rows.append(row)
    return dict(status="Proof draft", test="A64", lemma="L87", orientation=orientation,
                certified=any(row["winding_gcd"] for row in rows), tests=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="simple polygon JSON, or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
