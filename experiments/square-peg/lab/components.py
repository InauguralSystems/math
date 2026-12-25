#!/usr/bin/env python3
"""Exact connected components of labeled inscribed squares on a Jordan polygon."""

import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import json
from math import gcd
import sys

import search


def _turn(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def _meet(a, b, c, d):
    # The box check handles disjoint collinear segments.
    for k in (0, 1):
        if max(a[k], b[k]) < min(c[k], d[k]) or max(c[k], d[k]) < min(a[k], b[k]):
            return False
    return (_turn(a, b, c)*_turn(a, b, d) <= 0 and
            _turn(c, d, a)*_turn(c, d, b) <= 0)


def _polygon(data, max_cases):
    """Normalize the closing vertex after parsing rationals, then check simplicity."""
    if not isinstance(data, dict) or len({"polygon", "xy"} & data.keys()) != 1 or \
            {"P", "P1", "P2", "Q", "T"} & data.keys():
        raise ValueError("give one Jordan polygon under polygon or xy")
    raw = data.get("polygon", data.get("xy"))
    _, scale, paths = search._paths(dict(Q=raw, T=raw, P=raw))
    path = paths["Q"]
    if path[0] == path[-1]:
        path.pop()
    n = len(path)
    if n < 3:
        raise ValueError("a polygon requires at least three vertices")
    if max_cases is not None and n**4 > max_cases:
        raise ValueError(f"{n**4} segment combinations exceed --max-cases {max_cases}")
    if len(set(path)) < n:
        raise ValueError("repeated vertex or zero-length edge")
    path.append(path[0])
    for i in range(n):
        a, b, c = path[(i-1) % n], path[i], path[i+1]
        if _turn(a, b, c) == 0 and sum((u-v)*(w-v) for u,v,w in zip(a,b,c)) > 0:
            raise ValueError(f"adjacent collinear edges overlap at vertex {i}")
    for i, j in combinations(range(n), 2):
        if j == i+1 or (i == 0 and j == n-1):
            continue
        if _meet(path[i], path[i+1], path[j], path[j+1]):
            raise ValueError(f"nonadjacent edges {i} and {j} intersect")
    area2 = sum(x*v-y*u for (x,y), (u,v) in zip(path, path[1:]))
    return path, scale, "ccw" if area2 > 0 else "cw"


def _cells(path, stats):
    # Public cyclic order is X,Z,Y,W counterclockwise. search.py gives the
    # name W to our Z and vice versa, so this is its X,W,Y,Z order.
    labels = "XWYZ"
    n = len(path)-1
    groups = [search._segments(path, label) for label in labels]
    for combo in search._candidates(groups, stats):
        stats["linear_systems"] += 1
        rows = [[s[2][i] for s in combo] + [-sum(s[1][i] for s in combo)]
                for i in range(4)]
        reduced, pivots = search._reduce(rows)
        if reduced is None:
            stats["infeasible"] += 1
            continue
        indices = tuple(s[0] for s in combo)
        corners = sorted(set(search._cube_vertices(reduced, len(pivots))))
        if not corners:
            stats["infeasible"] += 1
            continue
        lifts = [tuple(i + t for i, t in zip(indices, ts)) for ts in corners]
        vertices = [tuple(t % n for t in lift) for lift in lifts]
        collapsed = [v[0] == v[2] for v in vertices]
        if any(collapsed):
            if not all(len(set(v)) == 1 for v in vertices):
                raise ArithmeticError("unexpected mixture of collapsed and positive squares")
            stats["collapsed_only"] += 1
            continue
        if any(len(set(v)) != 4 for v in vertices):
            raise ArithmeticError("partial vertex collision")
        stats["positive_cells"] += 1
        yield indices, vertices, [lift[0] for lift in lifts]


def _partition(graph, period):
    """Potential differences around cycles generate the winding subgroup."""
    labels, potentials, parts = {}, {}, []
    for root in sorted(graph):
        if root in labels:
            continue
        cid = len(parts)
        labels[root] = cid
        potentials[root] = 0
        stack, members = [root], []
        winding = 0
        while stack:
            u = stack.pop()
            members.append(u)
            for v, weight in graph[u]:
                proposed = potentials[u] + weight
                if v not in labels:
                    labels[v] = cid
                    potentials[v] = proposed
                    stack.append(v)
                else:
                    turns, remainder = divmod(proposed-potentials[v], period)
                    if remainder:
                        raise ArithmeticError("inconsistent edge lift modulo the period")
                    winding = gcd(winding, int(turns))
        parts.append((sorted(members), winding))
    return labels, parts


def _rotate(times):
    return times[1:] + times[:1]


def _sample(path, scale, times):
    points = [search._point(path, int(t), t % 1, scale) for t in times]
    x, z, y, w = points
    if search._residual((x, y, w, z)) or _turn(x, z, y) <= 0:
        raise ArithmeticError("invalid counterclockwise square sample")
    return dict(times=list(map(str, times)),
                vertices={label: list(map(str, p)) for label, p in zip("XZYW", points)},
                side_squared=str(sum((a-b)**2 for a,b in zip(x,z))))


def components(data, *, max_cases=None, graph=False):
    """Analyze all positive labeled squares. Return a JSON-ready report."""
    path, scale, orientation = _polygon(data, max_cases)
    n = len(path)-1
    stats = dict(combinations=n**4, interval_rejected=0, linear_systems=0,
                 infeasible=0, collapsed_only=0, positive_cells=0)
    adjacency = defaultdict(list)
    cells = []
    for indices, vertices, lifts in _cells(path, stats):
        u = vertices[0]
        adjacency.setdefault(u, [])
        for v, end in zip(vertices[1:], lifts[1:]):
            d = end - lifts[0]  # use the local lift, even on the closing edge
            adjacency[u].append((v, d))
            adjacency[v].append((u, -d))
        cells.append((indices, vertices, lifts))

    labels, parts = _partition(adjacency, n)
    counts = [0] * len(parts)
    dimensions = [0] * len(parts)
    for _, vertices, _ in cells:
        cid = labels[vertices[0]]
        counts[cid] += 1
        # The two diagonal times determine the square, hence dimension <= 2.
        dimensions[cid] = max(dimensions[cid], min(2, len(vertices)-1))
    rotations, records = [], []
    for cid, (members, winding) in enumerate(parts):
        image = {labels[_rotate(v)] for v in members}
        if len(image) != 1:
            raise ArithmeticError("relabeling did not preserve connectivity")
        nxt = image.pop()
        rotations.append(nxt)
        sample = members[0]
        order = "".join(c for t, c in sorted(((t-sample[0]) % n, c)
                                             for t, c in zip(sample, "XZYW")))
        records.append(dict(id=cid, vertex_count=len(members), cell_count=counts[cid],
                            dimension=dimensions[cid], isolated=len(members) == 1,
                            winding_gcd=winding,
                            separates=bool(winding), R=nxt, traversal_order=order,
                            sample=_sample(path, scale, sample)))

    orbits = []
    for start, record in enumerate(records):
        orbit, current = [], start
        for _ in range(4):
            if current not in orbit:
                orbit.append(current)
            current = rotations[current]
        if current != start or any(records[i]["winding_gcd"] != record["winding_gcd"] for i in orbit):
            raise ArithmeticError("inconsistent relabeling orbit")
        record["half_turn_invariant"] = rotations[rotations[start]] == start
        if start == min(orbit):
            orbits.append(orbit)
    stats.update(vertices=len(adjacency), components=len(parts), unlabeled_components=len(orbits),
                 separating_components=sum(r["separates"] for r in records))
    result = dict(polygon_edges=n, polygon_orientation=orientation, labels="XZYW",
                  counts=stats, components=records, R_orbits=orbits)
    if graph:
        keys = sorted(adjacency)
        ids = {key: i for i, key in enumerate(keys)}
        result["vertices"] = [dict(times=list(map(str, v)), component=labels[v]) for v in keys]
        result["cells"] = [dict(segments=list(combo), vertices=[ids[v] for v in vertices],
                                first_time_lifts=list(map(str, lifts)))
                           for combo, vertices, lifts in cells]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="a polygon JSON file or - for standard input")
    parser.add_argument("--graph", action="store_true", help="include all vertices and positive cells")
    parser.add_argument("--max-cases", type=int, help="limit the number of edge quadruples before pruning")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=Fraction)
        else:
            with open(args.input, encoding="utf-8") as f:
                data = json.load(f, parse_float=Fraction)
        report = components(data, max_cases=args.max_cases, graph=args.graph)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
