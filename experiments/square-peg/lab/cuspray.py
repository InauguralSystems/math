#!/usr/bin/env python3
"""Proof draft A164. Compare three square-face counts with anchored rectangles."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import sys

from basecut import _ends, _read
from itinerary import Irregular
from observerbase import _cells


def _number(x):
    if type(x) not in (int, str):
        raise ValueError("use integers or rational strings")
    return F(x)


def _banks(data):
    rows = data.get("banks")
    if not isinstance(rows, list) or len(rows) < 2 or any(
            not isinstance(row, list) or len(row) != 3 for row in rows):
        raise ValueError("give rows [x, lower, upper]")
    rows = [tuple(map(_number, row)) for row in rows]
    if rows[0] != (0, 0, 0) or any(a[0] >= x or f >= b
                                   for a, (x, f, b) in pairwise(rows)):
        raise ValueError("start at the common tip, increase x and keep lower < upper")
    return rows


def _value(rows, x, k):
    if x <= 0:
        return F(0)
    for a, b in pairwise(rows):
        if x <= b[0]:
            return a[k]+(b[k]-a[k])*(x-a[0])/(b[0]-a[0])
    return rows[-1][k]


def _refine(knots, values):
    """Split at every strict sign change of the given affine pieces."""
    result = set(knots)
    for a, b in pairwise(sorted(knots)):
        for u, v in zip(values(a), values(b)):
            if u*v < 0:
                result.add(a+(b-a)*u/(u-v))
    return sorted(result)


def _face(rows, q):
    f = lambda z: _value(rows, z, 1)
    b = lambda z: _value(rows, z, 2)
    y = b(q)
    if q+y-min([f(q)]+[r[1] for r in rows if r[0] <= q]) >= rows[-1][0]:
        raise ValueError("right cut too close for the projection bound")

    def coordinates(x):
        h = y-f(x)
        return h, q-h, y+q-x, x-h, f(x)+q-x

    def breaks(x):
        h, s, _, z, _ = coordinates(x)
        return [h]+[p-r[0] for p in (s, z) for r in rows]

    def entries(x):
        _, s, u, z, v = coordinates(x)
        return (s, u-f(min(s, z)), b(s)-u), (z, v-f(z), b(min(s, z))-v)

    knots = _refine({r[0] for r in rows} | {q}, breaks)
    knots = _refine(knots, lambda x: [a-b for group in entries(x)
                                       for a, b in combinations(group, 2)])
    events = {"horizontal": [], "diagonal": [], "vertical": []}
    for a, c in pairwise(knots):
        if coordinates((a+c)/2)[0] <= 0:
            continue
        u, v = map(min, entries(a))
        w, z = map(min, entries(c))
        # Coordinates along each ray and to its left. Include zeros at knots
        # on the nonpositive side for the crossing count only.
        for name, m, n, p, r in (("horizontal", u, v, w, z),
                                 ("diagonal", u, v-u, w, z-w),
                                 ("vertical", v, -u, z, -w)):
            if (not n and not m) or (not r and not p) or (
                    n*r <= 0 and n != r and m*r == n*p) or (
                    not n and not r and m*p <= 0):
                raise Irregular("square on the fixed cut")
            if (n > 0) != (r > 0):
                t = n/(n-r)
                if m+(p-m)*t > 0:
                    events[name].append(dict(x=a+t*(c-a), sign=1 if r > n else -1))
    return events


def check(data, details=False):
    rows = _banks(data)
    probes = data.get("anchors")
    if not isinstance(probes, list) or not probes:
        raise ValueError("supply at least one upper anchor")
    poly = [(x, f) for x, f, b in rows]+[(x, b) for x, f, b in reversed(rows)]
    end = len(rows)-1
    cells = None
    table = []
    for q in map(_number, probes):
        edge = next((i for i in range(end+1, len(poly)-1)
                     if poly[i][0] > q > poly[i+1][0]), None)
        if edge is None:
            raise ValueError("use an open upper edge")
        clock = edge+(poly[edge][0]-q)/(poly[edge][0]-poly[edge+1][0])
        events = _face(rows, q)
        if cells is None:
            cells = list(_cells(poly, wrap=True))
        hits = _read(_ends(poly, cells, clock, True), len(poly)-1-clock+end)
        signed = -sum(hit["sign"] for hit in hits)
        if any(sum(e["sign"] for e in path) != signed for path in events.values()):
            raise ArithmeticError(f"square-face degree mismatch at {q}")
        row = dict(q=q, degree=signed, rectangles=len(hits),
                   crossings={k: len(es) for k, es in events.items()})
        if details:
            row.update(hits=hits, events=events)
        table.append(row)
    return dict(status="Proof draft", rows=table)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, Irregular, OSError) as exc:
        print(f"cuspray: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
