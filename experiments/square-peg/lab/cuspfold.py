#!/usr/bin/env python3
"""Proof draft A167. Invert the generated point on piecewise linear graph pairs."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from cuspray import _banks, _number, _refine, _value


def _fiber(rows, s, y):
    """All solutions in 0<=q,x,z<=c with h>=0, including closed intervals."""
    c = rows[-1][0]
    if not 0 <= s <= c:
        raise ValueError("probe outside the chart")
    f = lambda t: _value(rows, t, 1)
    b = lambda t: _value(rows, t, 2)

    def coords(z):
        h = y-f(z)
        return h, s+h, z+h

    def cuts(z):
        h, q, x = coords(z)
        return [h]+[t-row[0] for t in (q, x) for row in rows]

    def tests(z):
        h, q, x = coords(z)
        return f(x)-f(z)-(z-s), b(q)-y-(z-s)

    def valid(z):
        h, q, x = coords(z)
        return h >= 0 and q <= c and x <= c and not any(tests(z))

    nodes = _refine(_refine({r[0] for r in rows}, cuts), tests)
    points = [(z, z) for z in nodes if valid(z)]
    parts = [(a, b) for a, b in pairwise(nodes) if valid((a+b)/2)]
    intervals = []
    for a, b in sorted(points+parts):
        if intervals and intervals[-1][1] == a:
            intervals[-1][1] = b
        else:
            intervals.append([a, b])
    return intervals


def _case(data, details):
    rows = _banks(data)
    lower, upper = [[(b[k]-a[k])/(b[0]-a[0]) for a, b in pairwise(rows)]
                    for k in (1, 2)]
    drop, rise = max(F(0), -min(lower)), max(F(0), max(upper))
    if max(map(abs, lower)) > 1 or rise*drop > 1:
        raise ValueError("need a 1-Lipschitz lower bank and drop times rise at most one")
    factors = data.get("scales")
    if not isinstance(factors, list) or not factors:
        raise ValueError("supply positive graph scales")
    probes = data.get("probes")
    if not isinstance(probes, list) or not probes or any(
            not isinstance(p, list) or len(p) != 2 for p in probes):
        raise ValueError("give one or more generated points [s,Y]")
    results = []
    for factor in map(_number, factors):
        if not 0 < factor <= 1:
            raise ValueError("scales must lie in (0,1]")
        graph = [(x, f*factor, b*factor) for x, f, b in rows]
        for p in probes:
            s, y = map(_number, p)
            intervals = _fiber(graph, s, y)
            if factor < 1 and intervals and intervals[0][0] != intervals[-1][1]:
                raise ArithmeticError("multiple preimages after contraction")
            event = dict(scale=factor, s=s, y=y, intervals=intervals)
            if details:
                ends = []
                for z in sorted({z for pair in intervals for z in pair}):
                    h = y-_value(graph, z, 1)
                    q, x = s+h, z+h
                    if (h != _value(graph, q, 2)-_value(graph, x, 1)
                            or x-q != _value(graph, x, 1)-_value(graph, z, 1)):
                        raise ArithmeticError("fiber reconstruction failed")
                    ends.append(dict(q=q, x=x, z=z, h=h))
                event["endpoints"] = ends
            results.append(event)
    return dict(drop=drop, rise=rise, upper_min=min(upper), fibers=results)


def check(data, details=False):
    cases = data.get("cases")
    if not isinstance(cases, list) or not cases or not all(isinstance(c, dict) for c in cases):
        raise ValueError("supply graph cases")
    return dict(status="Proof draft", rows=[_case(c, details) for c in cases])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, OSError) as exc:
        print(f"cuspfold: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
