#!/usr/bin/env python3
"""A41 / L64. Status: Proof draft. Test first-corner lifts of labelled CCW squares."""
import argparse
from collections import deque
from fractions import Fraction as F
import json
from math import gcd
from pathlib import Path
import sys

from components import _cells, _polygon
from search import _point


def graph(polygon, scale, stats, details):
    """Retain the gluing data needed to exhibit lifts and concrete closed walks."""
    n = len(polygon)-1
    ids, vertices, neighbors, pieces = {}, [], [], []
    for edges, keys, first in _cells(polygon, stats):
        stats["family_polytopes"] += int(len(keys) > 1)
        group = []
        for key in keys:
            if key not in ids:
                a, b, c, d = (_point(polygon, int(t), t-int(t), scale) for t in key)
                x, y = b[0]-a[0], b[1]-a[1]
                if c != (b[0]-y, b[1]+x) or d != (a[0]-y, a[1]+x):
                    raise ArithmeticError("square equations disagree with CCW corner order")
                ids[key] = len(vertices)
                vertices.append(key)
                neighbors.append([])
            group.append(ids[key])
        # A star suffices inside each convex polytope. Keep isolated vertices.
        u = group[0]
        for v, t in zip(group[1:], first[1:]):
            shift = t//n - first[0]//n
            neighbors[u].append((v, shift))
            neighbors[v].append((u, -shift))
        if details:
            pieces.append(dict(edges=edges, vertices=group))
    return vertices, neighbors, pieces


def loop_witness(u, v, parent, vertices, n):
    """Tree path to u, edge u -> v, then reverse tree path from v."""
    def to_root(i):
        chain = []
        while i is not None:
            chain.append(i)
            i = parent[i]
        return chain

    walk = to_root(u)[::-1]+to_root(v)
    lifted = [vertices[walk[0]]]
    half = F(n, 2)
    for i in walk[1:]:
        previous = lifted[-1]
        # The two ends of each graph edge lie in a common unit box, n >= 3.
        delta = tuple((x-y+half) % n-half for x, y in zip(vertices[i], previous))
        if any(abs(t) > 1 for t in delta):
            raise ArithmeticError("edge leaves its parameter box")
        lifted.append(tuple(x+d for x, d in zip(previous, delta)))
    turns = [(b-a)//n for a, b in zip(lifted[0], lifted[-1])]
    if not turns[0] or len(set(turns)) != 1:
        raise ArithmeticError("inconsistent labelled loop")
    return dict(winding=turns[0], lifted_times=lifted)


def analyze(vertices, neighbors, n):
    shifts, parent, labels = [None]*len(vertices), [None]*len(vertices), [None]*len(vertices)
    components = []
    for root in range(len(vertices)):
        if shifts[root] is not None:
            continue
        shifts[root] = 0
        queue = deque([root])
        size = period = 0
        witness = None
        while queue:
            u = queue.popleft()
            size += 1
            labels[u] = len(components)
            for v, weight in neighbors[u]:
                expected = shifts[u]+weight
                if shifts[v] is None:
                    shifts[v], parent[v] = expected, u
                    queue.append(v)
                elif (error := expected-shifts[v]):
                    period = gcd(period, error)
                    if witness is None:
                        witness = loop_witness(u, v, parent, vertices, n)
                        if witness["winding"] != error:
                            raise ArithmeticError("wrong first-corner lift")
        components.append(dict(vertex_count=size, winding_gcd=period, loop=witness))
    return components, shifts, labels


def check(data, *, details=False, max_cases=None):
    polygon, scale, _ = _polygon(data, max_cases)
    n = len(polygon)-1
    stats = dict(combinations=n**4, interval_rejected=0, linear_systems=0,
                 infeasible=0, collapsed_only=0, positive_cells=0, family_polytopes=0)
    vertices, neighbors, pieces = graph(polygon, scale, stats, details)
    stats["polytopes"] = stats.pop("positive_cells")
    if not vertices:
        raise ArithmeticError("no positive square found on a simple polygon")
    components, shifts, labels = analyze(vertices, neighbors, n)
    winding = sum(c["winding_gcd"] != 0 for c in components)
    stats.update(vertices=len(vertices), components=len(components), winding_components=winding)
    result = dict(test="A41", lemma="L64", status="Proof draft", edges=n, counts=stats,
                  outcome="inconclusive" if winding else "certified",
                  certified=not winding, components=components)
    if details:
        result["vertices"] = [dict(times=t, component=c, tree_shift=k)
                              for t, c, k in zip(vertices, labels, shifts)]
        result["polytopes"] = pieces
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--details", action="store_true", help="include all parameter vertices and cells")
    parser.add_argument("--max-cases", type=int, help="reject larger products before searching")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        result = check(json.loads(raw, parse_float=F), details=args.details, max_cases=args.max_cases)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=str))
    return 0 if result["certified"] else 1


if __name__ == "__main__":
    sys.exit(main())
