"""Certify an inscribed square throughout a coordinate error tube (HULLWALK.md)."""

import argparse
from fractions import Fraction
from itertools import pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from directional import det, hull, sub
from search import _number


def _setup(data, error):
    closed, scale, _ = _polygon(data, None)
    points = closed[:-1]
    error = _number(data.get("error", 0) if error is None else error)
    if error < 0:
        raise ValueError("error must be nonnegative")
    # Each supporting line has slack for three coordinate errors
    # in a corner and one in the hull. Clear the denominator once.
    eps = error * scale
    lines = []
    for u, v in pairwise(hull(points)):
        x, y = sub(v, u)
        slack = 4 * eps.numerator * (abs(x)+abs(y))
        lines.append((u, (eps.denominator*x, eps.denominator*y), slack))
    return points, lines, error


def _corners(points, state):
    a, b = (points[j] for j in state)
    x, y = sub(b, a)
    return (a[0]+y, a[1]-x), (b[0]+y, b[1]-x)


def _safe(lines, start, end):
    """Is there no step parameter allowing both corners in the relaxed hull?"""
    lo, hi = 0, 1
    for base, edge, slack in lines:
        for p, q in zip(start, end):
            a = det(edge, sub(p, base)) + slack
            b = det(edge, sub(q, base)) + slack
            if a < 0 and b < 0:
                return True
            if a < 0:
                lo = max(lo, Fraction(-a, b-a))
            elif b < 0:
                hi = min(hi, Fraction(a, a-b))
            if lo > hi:
                return True
    return False


def _root_path(parent, node):
    path = []
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]


def _cycle(graph, n):
    """A conflict in a lift of the first clock gives an essential walk."""
    times, parent = {}, {}
    for root in graph:
        if root in times:
            continue
        parent[root], times[root] = None, root[0]
        todo = [root]
        while todo:
            a = todo.pop()
            for b, step in graph[a]:
                time = times[a]+step
                if b not in times:
                    parent[b], times[b] = a, time
                    todo.append(b)
                elif time != times[b]:
                    left, right = _root_path(parent, a), _root_path(parent, b)
                    j = 0
                    while j+1 < min(len(left), len(right)) and left[j+1] == right[j+1]:
                        j += 1
                    return left[j:]+right[j:][::-1], (time-times[b])//n
    return [], 0


def certify(data, error=None):
    """Find an essential walk. Failure says nothing about square existence."""
    points, lines, error = _setup(data, error)
    n = len(points)
    graph = {}
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            a = i, j
            start = _corners(points, a)
            moves = (((i+1) % n, j), 1), ((i, (j+1) % n), 0)
            for b, step in moves:
                if b[0] != b[1] and _safe(lines, start, _corners(points, b)):
                    graph.setdefault(a, []).append((b, step))
                    graph.setdefault(b, []).append((a, -step))
    walk, winding = _cycle(graph, n)
    return {"status": "certified" if winding else "inconclusive",
            "error": str(error), "winding": winding, "walk": walk}


def replay(data, walk, error=None):
    """Validate a supplied walk without searching. Return its signed winding."""
    points, lines, _ = _setup(data, error)
    n = len(points)
    if not isinstance(walk, (tuple, list)) or not walk or walk[0] != walk[-1]:
        raise ValueError("expected a closed walk")
    for state in walk:
        if (not isinstance(state, (tuple, list)) or len(state) != 2
                or any(type(i) is not int or not 0 <= i < n for i in state)
                or state[0] == state[1]):
            raise ValueError("expected two distinct vertex indices")
    total = 0
    for a, b in pairwise(walk):
        di, dj = ((y-x) % n for x, y in zip(a, b))
        if (di, dj) not in ((1, 0), (n-1, 0), (0, 1), (0, n-1)):
            raise ValueError("one clock must move by one edge")
        if not _safe(lines, _corners(points, a), _corners(points, b)):
            raise ValueError("step fails the hull test")
        total += -1 if di == n-1 else di
    if total == 0 or total % n:
        raise ValueError("expected nonzero winding")
    return total//n


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    parser.add_argument("--error", help="override the coordinate tolerance")
    parser.add_argument("--replay", help="read a saved certificate and check its walk")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        data = json.loads(raw, parse_float=Fraction)
        if args.replay:
            record = json.loads(Path(args.replay).read_text(), parse_float=Fraction)
            error = args.error if args.error is not None else record["error"]
            winding = replay(data, record["walk"], error)
            if record["status"] != "certified" or record["winding"] != winding:
                raise ValueError("certificate and replay disagree")
            print(json.dumps(dict(status="verified", error=str(_number(error)), winding=winding)))
        else:
            print(json.dumps(certify(data, args.error)))
    except (OSError, ValueError, TypeError, KeyError, ArithmeticError) as exc:
        parser.error(str(exc))
