#!/usr/bin/env python3
"""Proof draft A96 / L119. Lift a closed polygon arc to squares with three corners inside."""
import argparse
from fractions import Fraction as F
from itertools import pairwise, product
import json
from math import lcm
import sys

from circuit import _cells, _incidence
from components import _polygon
from directional import distance2
from endpoint import direct_winding, intersects, sub
from supportarc import _lines


def _solve(rows, dim=3):
    """Strict Fourier-Motzkin elimination with equality substitution and a rational lift.

    A row (eq, (a,...,b)) means a*x + ... + b = 0 for eq, > 0 otherwise.
    """
    pos, neg, rest = [], [], []
    pivot = None
    for eq, line in rows:
        if not any(line[:-1]):
            if (eq and line[-1] != 0) or (not eq and line[-1] <= 0):
                return None
        elif not line[0]:
            rest.append((eq, line[1:]))
        elif eq and pivot is None:
            pivot = line if line[0] > 0 else tuple(-u for u in line)
        elif line[0] > 0:
            pos.append((eq, line))
        else:
            neg.append((eq, line))
    if dim == 0:
        return ()

    def cancel(p, q):
        return tuple(p[0]*b-q[0]*a for a, b in zip(p[1:], q[1:]))

    if pivot:
        rest.extend((eq, cancel(pivot, line)) for eq, line in pos+neg)
    elif dim > 1:
        rest.extend((False, cancel(p, q)) for _, p in pos for _, q in neg)
    tail = _solve(rest, dim-1)
    if tail is None:
        return None

    def bound(line):
        value = line[-1]+sum(a*x for a, x in zip(line[1:-1], tail))
        return F(-value, line[0])

    if pivot:
        x = bound(pivot)
    else:
        lo = max((bound(line) for _, line in pos), default=None)
        hi = min((bound(line) for _, line in neg), default=None)
        if lo is not None and hi is not None:
            if hi <= lo:
                return None
            x = (lo+hi)/2
        elif lo is not None:
            x = lo+1
        elif hi is not None:
            x = hi-1
        else:
            x = F(0)
    return (x, *tail)


def _corners(p, x, y):
    u, v = p
    return (u+x, v+y), (u+x-y, v+y+x), (u-y, v+x)


def _rows(lines, start, end, corner):
    """Substitute the moving square into a slab cell or its open vertical seam."""
    ox, oy = start
    dx, dy = sub(end, start)
    for eq, (a, b, c) in lines:
        X, Y = ((a, b), (a+b, b-a), (b, -a))[corner]
        yield eq, (a*dx+b*dy, X, Y, a*ox+b*oy+c)


def _nodes(path, cells):
    # Clock strata alternate between vertices and relative edge interiors.
    systems = []
    for h in cells:
        systems.append([(len(h) == 2 and i == 0, line)
                        for i, line in enumerate(_lines(h)) if len(h) != 2 or i != 1])
    samples = {}
    for k in range(2*len(path)-1):
        i = k//2
        a, b = path[i], path[i+k%2]
        clock = [(k % 2 == 0, (1, 0, 0, 0))]
        if k % 2:
            clock.append((False, (-1, 0, 0, 1)))
        groups = [[list(_rows(lines, a, b, r)) for lines in systems] for r in range(3)]
        for j, first in enumerate(groups[0]):
            for l, last in enumerate(groups[2]):
                pair = clock+first+last
                if _solve(pair) is None:
                    continue
                for m, middle in enumerate(groups[1]):
                    point = _solve(pair+middle)
                    if point is not None:
                        t, x, y = point
                        samples[k, j, m, l] = (t+i, x, y)
    return samples


def _graph(samples, cells, last):
    graph = {key: [] for key in samples}
    supers = _incidence(cells)
    for key in graph:
        k, j, m, l = key
        clocks = [k]
        if k % 2 == 0:
            clocks += [u for u in (k-1, k+1) if 0 <= u <= last]
        for top in product(clocks, supers[j], supers[m], supers[l]):
            if top != key and top in graph:
                graph[key].append(top)
                graph[top].append(key)
    return graph


def _route(graph, last):
    """Search from all possible starting squares. A component can backtrack in time."""
    queue = [key for key in graph if key[0] == 0]
    parent = dict.fromkeys(queue)
    for key in queue:
        if key[0] == last:
            route = []
            while key is not None:
                route.append(key)
                key = parent[key]
            return route[::-1], len(parent)
        for other in graph[key]:
            if other not in parent:
                parent[other] = key
                queue.append(other)
    return [], len(parent)


def _pivot(path, t):
    i = min(int(t), len(path)-2)
    return tuple(a+(t-i)*(b-a) for a, b in zip(path[i], path[i+1]))


def verify(poly, path, sample):
    """Check [time,dx,dy] segments independently of the feasibility and graph code."""
    if not sample or sample[0][0] != 0 or sample[-1][0] != len(path)-1:
        return False
    if any(t < 0 or t > len(path)-1 for t, _, _ in sample):
        return False
    corners = [_corners(_pivot(path, t), x, y) for t, x, y in sample]
    if not all(direct_winding(poly[:-1], z) for z in corners[0]):
        return False
    for i, (left, right) in enumerate(pairwise(sample)):
        lo, hi = sorted((left[0], right[0]))
        if hi > lo//1+1:
            return False
        for a, b in zip(corners[i], corners[i+1]):
            if any(intersects(a, b, c, d) for c, d in pairwise(poly)):
                return False
    return True


def _clearance(poly, path, sample):
    corners = [_corners(_pivot(path, t), x, y) for t, x, y in sample]

    def values():
        for first, second in pairwise(corners):
            for p, q in zip(first, second):
                for a, b in pairwise(poly):
                    for u, v, w in ((p, a, b), (q, a, b), (a, p, q), (b, p, q)):
                        yield distance2([sub(v, u), sub(w, u)])
    return min(values())


def check(data):
    poly, scale, orientation = _polygon(data, None)
    n = len(poly)-1
    arc = data.get("arc")
    if not isinstance(arc, list) or len(arc) != 2 or any(
            type(t) is not int or not 0 <= t < n for t in arc):
        raise ValueError("arc must contain two zero-based vertex indices")
    start, end = arc
    step = 1 if orientation == "ccw" else -1
    length = ((end-start)*step) % n or n
    indices = [(start+i*step) % n for i in range(length+1)]
    cells = _cells(poly)[True]
    den = lcm(*(a.denominator for h in cells for p in h for a in p))
    cells = [tuple((int(x*den), int(y*den)) for x, y in h) for h in cells]
    path = [(poly[i][0]*den, poly[i][1]*den) for i in indices]
    samples = _nodes(path, cells)
    graph = _graph(samples, cells, 2*length)
    route, reached = _route(graph, 2*length)
    strata = {key[0] for key in graph}
    result = dict(status="Proof draft", test="A96", lemma="L119", orientation=orientation,
                  arc_vertices=indices, interior_cells=len(cells), feasible_cells=len(graph),
                  missing_vertices=[p for j, p in enumerate(indices) if 2*j not in strata],
                  crossing=bool(route))
    if route:
        raw = [(F(x, scale), F(y, scale)) for x, y in poly]
        path = [raw[i] for i in indices]
        sample = [[t, F(x, scale*den), F(y, scale*den)] for t, x, y in
                  (samples[key] for key in route)]
        if not verify(raw, path, sample):
            raise ArithmeticError("failed to verify square motion")
        result.update(sample=sample, clearance_squared=_clearance(raw, path, sample))
    else:
        result["reachable_cells"] = reached
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        print(json.dumps(check(data), default=str, indent=2))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
