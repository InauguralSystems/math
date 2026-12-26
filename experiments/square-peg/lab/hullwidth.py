#!/usr/bin/env python3
"""Exact invariant chord width in the hull square gauge (L287 graph).

Run python3 -B hullwidth.py examples/box.json or pass - for stdin.
An array of polygon objects, e.g. ../observer/curves.json, is also accepted.
Coordinates can be integers, decimals or quoted fractions. The ratio
width is dimensionless. A value >= 1 meets the sufficient square criterion.
A smaller value is inconclusive. This does not search for square vertices.

For the convex hull H, B_H consists of u admitting a translate of
{0,u,iu,u+iu} in H. We compute the polygon polar to B_H by eliminating
the square center, then use its support function as the chord norm.
The output path is an exchange of ordered vertex indices by sliding
one endpoint at a time. replay(data, path) checks that lower bound.
"""
import argparse
from fractions import Fraction as F
from functools import cmp_to_key
from itertools import combinations, pairwise, product
import json
from math import gcd, lcm
from pathlib import Path
import sys

from chordwidth import _moves, _witness
from components import _polygon
from directional import det, hull, sub
from endpoint import dot


def _balances(boundary):
    """Minimal nonnegative balances of the outward hull normals."""
    normals = []
    for a, b in pairwise(boundary):
        x, y = sub(b, a)
        g = gcd(x, y)
        normals.append((y//g, -x//g))
    heights = [dot(v, p) for v, p in zip(normals, boundary)]
    for i, j in combinations(range(len(normals)), 2):
        a, b = normals[i], normals[j]
        if a == (-b[0], -b[1]):
            yield (a, b), heights[i]+heights[j]
    for i, j, k in combinations(range(len(normals)), 3):
        a, b, c = normals[i], normals[j], normals[k]
        x, y, z = det(b, c), det(c, a), det(a, b)
        if min(x, y, z) > 0:  # normals in cyclic counterclockwise order
            vectors = tuple((w*p, w*q) for w, (p, q) in zip((x, y, z), (a, b, c)))
            yield vectors, x*heights[i]+y*heights[j]+z*heights[k]


def _quadrant(boundary):
    # For n.c <= h on H, a square with center c requires
    # n.c + (|n.u| + |n.iu|)/2 <= h. Farkas reduces feasibility to
    # nonnegative normal balances. Extreme rays have at most three
    # terms (two linear equations). For two or three numbers summing
    # to zero, half the sum of absolute values equals the max absolute
    # value. Thus each balance with weighted normals a and height d
    # imposes max_a |a.u| + max_b |b.iu| <= d.
    for vectors, d in _balances(boundary):
        # All signed combinations are quarter turns of a + i*b, allowing
        # a and b to exchange roles. Keep one representative per orbit.
        for (x, y), (p, q) in product(vectors, repeat=2):
            x, y = x-q, y+p
            if x or y:
                while x <= 0 or y < 0:
                    x, y = -y, x
                yield x, y, d


def _chain(rows):
    # Monotone chain on homogeneous points. The determinant has the
    # ordinary turn sign since all three denominators are positive.
    out = []
    for p, q, r in rows:
        while len(out) >= 2:
            a, b, c = out[-2]
            x, y, z = out[-1]
            if a*(y*r-z*q) + b*(z*p-x*r) + c*(x*q-y*p) > 0:
                break
            out.pop()
        out.append((p, q, r))
    return out


def _polar(points):
    # Reduce before expanding rotation orbits. Stay in integers for
    # the cubic-size candidate list, including the lexicographic sort.
    def compare(u, v):
        x, y, d = u
        p, q, r = v
        return x*r-p*d or y*r-q*d

    rows = sorted(_quadrant(hull(points)), key=cmp_to_key(compare))
    quarter = _chain(rows) + _chain(reversed(rows))
    representatives = ((F(a, d), F(b, d)) for a, b, d in quarter)
    return hull(p for x, y in representatives
                for p in ((x, y), (-y, x), (-x, -y), (y, -x)))


def _supports(polar, a, b):
    # min_{u on segment} max_{p in polar} p.u equals
    # max_p min(p.u0,p.u1) by bilinear minimax. The latter is affine
    # on each half cut by p.(b-a)=0, so include the new vertices.
    edge = sub(b, a)
    points = polar[:-1]
    for p, q in pairwise(polar):
        u, v = dot(p, edge), dot(q, edge)
        if u*v < 0:
            points.append(tuple((u*y-v*x)/(u-v) for x, y in zip(p, q)))
    # Clear denominators once per moving edge for the inner loop.
    for x, y in points:
        d = lcm(x.denominator, y.denominator)
        i, j = int(d*x), int(d*y)
        yield i, j, min(dot((i, j), a), dot((i, j), b)), d


def _weight(p, supports):
    num, den = 0, 1
    for x, y, h, d in supports:
        value = h-x*p[0]-y*p[1]
        if value*den > num*d:
            num, den = value, d
    return F(num, den)


def _edges(closed, polar):
    n = len(closed)-1
    for j, (a, b) in enumerate(pairwise(closed)):
        supports = list(_supports(polar, a, b))
        for i in range(n):
            if i not in (j, (j+1) % n):
                yield _weight(closed[i], supports), i, j


def _exchange(n, edges):
    """Descending connectivity sweep, adding both orientations together."""
    parent = list(range(n*n))
    size = [1]*(n*n)

    def root(pair):
        i, j = pair
        k = i*n+j
        while parent[k] != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k

    for level, i, j in edges:
        for a, b in _moves(i, j, n):
            x, y = root(a), root(b)
            if x != y:
                if size[x] < size[y]:
                    x, y = y, x
                parent[y] = x
                size[x] += size[y]
        if root((i, j)) == root((j, i)):
            return level, _witness((i, j), n, edges, level)
    raise AssertionError("the full graph must permit exchange")


def measure(data):
    """Return w_H and an exchange attaining it, including exact ties."""
    closed, _, _ = _polygon(data, None)  # scaling H and chords together cancels
    polar = _polar(closed)
    edges = sorted(_edges(closed, polar), reverse=True)
    level, path = _exchange(len(closed)-1, edges)
    return dict(width=level, meets_square_criterion=level >= 1, path=path)


def replay(data, path):
    """Recompute the minimum along one valid path, without optimizing it."""
    closed, _, _ = _polygon(data, None)
    n = len(closed)-1
    if not isinstance(path, (list, tuple)) or len(path) < 2:
        raise ValueError("expected a path of ordered vertex pairs")
    for pair in path:
        if (not isinstance(pair, (list, tuple)) or len(pair) != 2 or
                any(type(i) is not int or not 0 <= i < n for i in pair) or
                pair[0] == pair[1]):
            raise ValueError("each pair must index two distinct vertices")
    if tuple(path[0]) != tuple(reversed(path[-1])):
        raise ValueError("path must end at the exchanged pair")

    polar = _polar(closed)
    cache = {}
    values = []
    for (i, j), (k, l) in pairwise(path):
        if j == l:
            i, j, k, l = j, i, l, k
        if i != k or (l-j) % n not in (1, n-1):
            raise ValueError("each move must slide one endpoint along one edge")
        edge = j if (l-j) % n == 1 else l
        if edge not in cache:
            cache[edge] = list(_supports(polar, closed[edge], closed[edge+1]))
        values.append(_weight(closed[i], cache[edge]))
    return min(values)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        data = json.loads(raw, parse_float=F)
        if isinstance(data, list):
            result = [dict(measure(item), id=item.get("id", i)) for i, item in enumerate(data)]
        else:
            result = measure(data)
        print(json.dumps(result, default=str))
    except (OSError, ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
