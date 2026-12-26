"""Compute the invariant chord length squared of a rational polygon (L287).

Pass a JSON file or - for stdin, using {"polygon": [[0,0],[3,0],[0,1]]}.
The output includes a path of ordered vertex indices to its reversal.
Each step slides one endpoint on an edge. Its squared length never falls
below the reported threshold. The L290 sufficient test is 2*w² >= D².
A false flag is inconclusive. The comparison uses no square search.
"""

import argparse
from collections import deque
from fractions import Fraction
import json
from pathlib import Path
import sys

from components import _polygon


def _dist2(p, a, b):
    """Squared distance to a nontrivial closed segment, in integer units."""
    x, y = p[0]-a[0], p[1]-a[1]
    u, v = b[0]-a[0], b[1]-a[1]
    dot, length = x*u+y*v, u*u+v*v
    if dot <= 0:
        return Fraction(x*x+y*y)
    if dot >= length:
        return Fraction((x-u)**2+(y-v)**2)
    return Fraction((x*v-y*u)**2, length)


def _moves(i, j, n):
    k = (j+1) % n
    return (((i, j), (i, k)), ((j, i), (k, i)))


def _witness(start, n, edges, level):
    """Recover a path at the winning threshold, including tied edges."""
    links = {}
    for weight, i, j in edges:
        if weight < level:
            break
        for a, b in _moves(i, j, n):
            links.setdefault(a, []).append(b)
            links.setdefault(b, []).append(a)
    target = start[::-1]
    prev = {start: None}
    queue = deque([start])
    while target not in prev:
        current = queue.popleft()
        for other in links[current]:
            if other not in prev:
                prev[other] = current
                queue.append(other)
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    return path[::-1]


def measure(data):
    """Return exact squared width, supporting path and L286 range data."""
    closed, scale, _ = _polygon(data, None)
    points = closed[:-1]
    n = len(points)
    edges = sorted(((_dist2(p, a, b), i, j)
                    for i, p in enumerate(points)
                    for j, (a, b) in enumerate(zip(points, closed[1:]))
                    if i not in (j, (j+1) % n)), reverse=True)
    parent = list(range(n*n))
    size = [1] * (n*n)

    def root(vertex):
        x, y = vertex
        k = x*n+y
        while parent[k] != k:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k

    for level, i, j in edges:
        # Add each edge together with its exchanged copy. Only the
        # components incident to this orbit can become invariant now.
        for a, b in _moves(i, j, n):
            x, y = root(a), root(b)
            if x == y:
                continue
            if size[x] < size[y]:
                x, y = y, x
            parent[y] = x
            size[x] += size[y]
        if root((i, j)) == root((j, i)):
            break
    else:
        raise AssertionError("the full ordered vertex graph must allow exchange")

    path = _witness((i, j), n, edges, level)
    area2 = abs(sum(x*v-y*u for (x, y), (u, v) in zip(points, closed[1:])))
    diam2 = max((x-u)**2+(y-v)**2 for x, y in points for u, v in points)
    return {"width_squared": level / scale**2,
            "diameter_squared": Fraction(diam2, scale**2),
            "meets_square_criterion": 2*level >= diam2,
            "area_over_diameter_squared": Fraction(area2**2, 4*diam2*scale**2),
            "path": path}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        print(json.dumps(measure(json.loads(raw, parse_float=Fraction)), default=str))
    except (OSError, ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
