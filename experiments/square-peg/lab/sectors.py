#!/usr/bin/env python3
"""Proof draft L75. Check endpoint sectors and the exact real-time separation bound."""
import argparse
from fractions import Fraction as F
from itertools import combinations_with_replacement
import json
import sys

import components


def sub(x, y):
    return x[0]-y[0], x[1]-y[1]


def dot(x, y):
    return x[0]*y[0]+x[1]*y[1]


def point(path, i, u):
    p, q = path[i:i+2]
    return tuple(x+u*(y-x) for x, y in zip(p, q))


def _boundary(low, high):
    """Boundary segments of [0,1]^2 intersected with low <= v-u <= high."""
    for c in (0, 1):
        a, b = max(0, c+low), min(1, c+high)
        if a <= b:
            yield (c, a), (c, b)
        a, b = max(0, c-high), min(1, c-low)
        if a <= b:
            yield (a, c), (b, c)
    for c in (low, high):
        a, b = max(0, -c), min(1, 1-c)
        if a <= b:
            yield (a, a+c), (b, b+c)


def _separation(path, scale, gap):
    """Minimize the squared distance on every feasible pair of closed edges."""
    n, cutoff = len(path)-1, F(gap)
    best = None
    for i, j in combinations_with_replacement(range(n), 2):
        # For i == j choose u <= v. Otherwise i+u <= j+v automatically.
        low, high = cutoff-(j-i), n-cutoff-(j-i)
        for a, b in _boundary(low, high):
            p = sub(point(path, i, a[0]), point(path, j, a[1]))
            q = sub(point(path, i, b[0]), point(path, j, b[1]))
            v = sub(q, p)
            denom = dot(v, v)
            t = max(0, min(1, F(-dot(p, v), denom))) if denom else 0
            w = tuple(x+t*y for x, y in zip(p, v))
            s, r = (x+t*(y-x) for x, y in zip(a, b))
            candidate = F(dot(w, w), scale**2), i+s, j+r
            if best is None or candidate < best:
                best = candidate
    distance2, t1, t2 = best
    return distance2, [t1 % n, t2 % n]


def _endpoint(path, scale, indices, p):
    # The dot product is affine separately on each pair of edges.
    others = [i for i in indices if i != p]
    d, i, j = min((dot(sub(path[i], path[p]), sub(path[j], path[p])), i, j)
                  for i, j in combinations_with_replacement(others, 2))
    return dict(endpoint=p, vertex_pair=[i, j], min_dot=str(F(d, scale**2)),
                passes=d >= 0)


def _square(path, scale, orientation, bound):
    """Find an exact traversal-ordered sample at least as large as the bound."""
    n = len(path)-1
    stats = dict(interval_rejected=0, linear_systems=0, infeasible=0,
                 collapsed_only=0, positive_cells=0)
    sign = 1 if orientation == "ccw" else -1
    for _, vertices, _ in components._cells(path, stats):
        for times in vertices:
            offsets = [(sign*(t-times[0])) % n for t in times]
            if offsets == sorted(offsets):
                sample = components._sample(path, scale, times)
                if F(sample["side_squared"]) >= bound:
                    return sample
    return None


def sectors(data, *, witness=False):
    """Test a supplied cover, using one unit of traversal time per edge."""
    path, scale, orientation = components._polygon(data, None)
    n = len(path)-1
    intervals = data.get("intervals")
    if not isinstance(intervals, list) or not intervals:
        raise ValueError("intervals must be a nonempty list of vertex pairs")
    marks, covered, tests = set(), set(), []
    for pair in intervals:
        if (not isinstance(pair, list) or len(pair) != 2 or
                any(type(i) is not int or not 0 <= i < n for i in pair) or
                pair[0] == pair[1]):
            raise ValueError(f"each interval needs two different indices in 0..{n-1}")
        a, b = pair
        marks.update(pair)
        indices = [(a+k) % n for k in range((b-a) % n+1)]
        covered.update(indices[1:-1])
        tests.extend(_endpoint(path, scale, indices, p) for p in pair)

    missing = sorted(set(range(n))-covered)
    marks = sorted(marks)
    gap = min(b-a for a, b in zip(marks, marks[1:]+[marks[0]+n]))
    passes = not missing and all(row["passes"] for row in tests)
    report = dict(status="Proof draft", polygon_orientation=orientation,
                  period=n, marks=marks, tau_laps=str(F(gap, n)),
                  uncovered_vertices=missing, endpoint_tests=tests, passes=passes)
    if passes:
        distance2, times = _separation(path, scale, gap)
        report.update(cutoff_edge_time=str(F(gap)),
                      separation_squared=str(distance2),
                      minimizing_times=list(map(str, times)),
                      side_lower_bound_squared=str(distance2/2))
        if witness:
            report["square"] = _square(path, scale, orientation, distance2/2)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true",
                        help="also seek an exact square on a passing polygon")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as source:
                data = json.load(source, parse_float=F)
        print(json.dumps(sectors(data, witness=args.witness), indent=2))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
