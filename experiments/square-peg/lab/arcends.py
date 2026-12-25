#!/usr/bin/env python3
"""Proof draft A105 / L128. Exact shape tests anchored at either end of a polygon arc."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, pairwise
import json
import sys

from components import _polygon
from halfturn import _sign
from search import _cube_vertices, _point, _reduce
from shapearcs import _witnesses


def _vertices(poly, edges, first):
    """Vertices of the closed ordered cell, including its collision face."""
    n = len(poly)-1
    signs = (1, -1, 1, -1)
    rows = [[1, 0, 0, 0, 0] if first else [0, 0, 0, 1, 1]]
    for axis in (0, 1):
        base = [poly[k % n][axis] for k in edges]
        slopes = [poly[k % n+1][axis]-x for k, x in zip(edges, base)]
        rows.append([s*x for s, x in zip(signs, slopes)]+[-sum(s*x for s, x in zip(signs, base))])
    # The box alone doesn't enforce time order within a repeated edge.
    ties = [[int(j == i)-int(j == i+1) for j in range(4)]+[0]
            for i, (x, y) in enumerate(pairwise(edges)) if x == y]
    times = set()
    for size in range(len(ties)+1):
        for active in combinations(ties, size):
            reduced, pivots = _reduce(rows+list(active))
            if reduced is None:
                continue
            for v in _cube_vertices(reduced, len(pivots)):
                t = tuple(k+x for k, x in zip(edges, v))
                if all(a <= b for a, b in pairwise(t)):
                    times.add(t)
    return sorted(times)


def _segments(poly, edges, times):
    """Test the boundary and one linear section of any two-dimensional cell."""
    if len(times) <= 2:
        yield times
        return
    yield from combinations(times, 2)
    # The three free edges are parallel. Cut the cell by v dot (f - i e)=0.
    # This includes any square and any rectangle ray ending at e=0.
    n = len(poly)-1
    j = edges[1] % n
    vx, vy = (y-x for x, y in zip(poly[j], poly[j+1]))

    def level(t):
        a, b, _, z = [_point(poly, k % n, u-k, 1) for k, u in zip(edges, t)]
        return vx*(z[0]-a[0]+b[1]-a[1])+vy*(z[1]-a[1]-b[0]+a[0])

    values = [(t, level(t)) for t in times]
    cut = [t for t, h in values if h == 0]
    for (p, x), (q, y) in combinations(values, 2):
        if x*y < 0:
            cut.append(tuple(a+(b-a)*x/(x-y) for a, b in zip(p, q)))
    if cut:
        yield min(cut), max(cut)


def _anchors(times, left, right, r=0):
    out = []
    for name, (x, y), end in (("A", times[0], left), ("Z", times[-1], right)):
        if not _sign(x-end, y, r):
            out.append(name)
    return out


def check(data):
    poly, scale, orientation = _polygon(data, None)
    n = len(poly)-1
    arc = data.get("arc")
    if (not isinstance(arc, list) or len(arc) != 2 or
            any(type(k) is not int or not 0 <= k < n for k in arc) or arc[0] == arc[1]):
        raise ValueError("arc must give two distinct vertex indices in [0,n)")
    start, end = arc
    left = start
    if orientation == "cw":
        poly.reverse()
        left = (-end) % n
    right = left+(end-start) % n
    graph, samples = defaultdict(set), defaultdict(dict)
    cells = planar = clipped = 0
    for free in combinations_with_replacement(range(left, right), 3):
        for first in (True, False):
            edges = (left,)+free if first else free+(right-1,)
            times = _vertices(poly, edges, first)
            valid = [t for t in times if all(a < b for a, b in pairwise(t))]
            if not valid:
                continue
            cells += 1
            planar += len(times) > 2
            clipped += len(valid) < len(times)
            # A collision is exactly t_A=t_B on the ordered locus. Delete
            # that face for connectivity, but retain its endpoints for sampling.
            origin = valid[0]
            for v in valid:
                graph[origin].add(v)
                graph[v].add(origin)
            for segment in _segments(poly, edges, times):
                for key, w in _witnesses(poly, scale, edges, segment, (), ()):
                    w["anchors"] = _anchors(w["times"], left, right, w["radicand"])
                    if not w["anchors"] or any(
                            _sign(x-u, y-v, w["radicand"]) <= 0
                            for (u, v), (x, y) in pairwise(w["times"])):
                        raise ArithmeticError("invalid anchored witness")
                    samples[origin].setdefault(key, w)

    seen, parts = set(), []
    repeated = None
    for start in sorted(graph):
        if start in seen:
            continue
        stack, vertices, hits = [start], set(), {}
        while stack:
            v = stack.pop()
            if v in seen:
                continue
            seen.add(v)
            vertices.add(v)
            stack.extend(sorted(graph[v]-seen))
            for key, w in samples.get(v, {}).items():
                hits.setdefault(key, w)
        shared = min((t for t in vertices if t[0] == left and t[3] == right), default=None)
        if shared is not None and repeated is None:
            repeated = shared[1:3]
        anchors = sorted({a for t in vertices for a in _anchors([(x, 0) for x in t], left, right)})
        parts.append(dict(vertices=len(vertices), anchors=anchors,
                          both_ends_times=shared, witnesses=hits))
    return dict(status="Proof draft", test="A105", lemma="L128",
                orientation=orientation, period=n, normalized_arc=[left, right],
                cells=cells, planar_cells=planar, cells_touching_collisions=clipped,
                repeated_chord_times=repeated, witness_search_complete=True, components=parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon and arc indices in JSON, or - for stdin")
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
