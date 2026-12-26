#!/usr/bin/env python3
"""Proof draft A76 / L99. Interior quarter turns and diagonal contact counts."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

import bridge
import circuit
from components import _polygon
from endpoint import direct_winding, intersects
from itinerary import _at


def verify(poly, loop):
    """Check the original closed polygon and an exact, piecewise affine loop."""
    n = len(poly)-1
    if len(loop) < 2 or loop[-1][1:] != loop[0][1:]:
        return False
    turn = loop[-1][0]-loop[0][0]
    if not turn or turn % 1:
        return False
    for t, a, b, c, d in loop:
        x, y = _at(poly, (t % 1)*n)
        if (x+y-b, y+a-x) != (c, d):
            return False
    for left, right in pairwise(loop):
        lo, hi = sorted((left[0]*n, right[0]*n))
        if hi > lo//1+1:
            return False
        for i in (1, 3):
            if any(intersects(left[i:i+2], right[i:i+2], a, b) for a, b in pairwise(poly)):
                return False
    return all(direct_winding(poly[:-1], loop[0][i:i+2]) for i in (1, 3))


def interior(data):
    path, scale, _ = _polygon(data, None)
    cells = circuit._cells(path)[True]
    regions = cells, cells
    graph = circuit._graph(path, regions, "quarter", 1)
    count, generator, walk = circuit._circuits(graph)
    result = dict(components=count, winding_gcd=generator)
    if walk:
        loop = []
        for key, t in walk:
            point = circuit._witness(path, regions, key, "quarter", 1, scale)
            point[0] += t
            loop.append(point)
        raw = [(F(x, scale), F(y, scale)) for x, y in path]
        if not verify(raw, loop):
            raise ArithmeticError("invalid quarter-turn walk")
        result.update(sample=loop, winding=int(loop[-1][0]-loop[0][0]),
                      clearance_squared=circuit._clearance(raw, loop))
    return result


def audit(hits):
    groups = defaultdict(lambda: dict(x=0, z=0, y=0))
    x = defaultdict(int)
    for h in hits:
        groups[h["component"], h["labels"]][h["gap"]] += h["entry"]
        if h["gap"] == "x":
            x[h["x_defects"]] += h["entry"]
    diagonal, side = [], []
    for (component, labels), counts in sorted(groups.items()):
        row = dict(component=component, labels=labels, **counts)
        if counts["y"]:
            diagonal.append(row)
        if counts["x"] + counts["z"]:
            side.append(row)
    candidates, stray = set(), []
    for w, count in sorted(x.items()):
        if w == bridge.ZERO or not count:
            continue
        r, u, p, v = w
        if r == u == 0 and p in (0, 1):
            candidates.add((p, v))
        elif p == v == 0 and r in (0, -1):
            candidates.add((-r, u-r))
        else:
            stray.append(dict(defects=w, count=count))
    pairs = [dict(g=g, n=n, first=x[0, 0, g, n], second=x[-g, n-g, 0, 0])
             for g, n in sorted(candidates)]
    origin = x[bridge.ZERO]
    failed = bool(diagonal or side or stray or origin % 2 == 0 or
                  any(v["first"] != v["second"] for v in pairs))
    return dict(nonzero_diagonal=diagonal, unpaired_legs=side, x_zero=origin,
                off_origin_pairs=pairs, unexpected=stray, violated=failed)


def check(data):
    result = dict(status="Proof draft", test="A76", lemma="L99", loop=interior(data))
    if not result["loop"]["winding_gcd"]:
        return dict(result, applied=False, reason="no winding interior quarter turn")
    counts = bridge.check(data)
    if not counts["regular"]:
        return dict(result, applied=False, reason=counts["reason"])
    return dict(result, applied=True, gap=counts["gap"], **audit(counts["hits"]))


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
        result = check(data)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
