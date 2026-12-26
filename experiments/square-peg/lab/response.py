"""Rational upper bounds on side size and action change. See notes/response.md.

Use a polygon JSON file or - for stdin. The inner and outer radii, when
specified, must enclose the support of the perturbation. No action is computed.
"""

import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from search import _number


def _tree(points):
    """Cover consecutive closed polygon edges by a binary tree of boxes."""
    n = len(points) - 1
    if n == 1:
        x, y = zip(*points)
        return n, (min(x), max(x), min(y), max(y)), ()
    left, right = _tree(points[:n//2+1]), _tree(points[n//2:])
    a, b = left[1], right[1]
    return n, (min(a[0], b[0]), max(a[1], b[1]),
               min(a[2], b[2]), max(a[3], b[3])), (left, right)


def _range2(p, q, r, s, error):
    """Squared norm range from coordinate bounds on Q-P, R-S and -i(S-P)."""
    x0 = max(q[0]-p[1], r[0]-s[1], s[2]-p[3]) - error
    x1 = min(q[1]-p[0], r[1]-s[0], s[3]-p[2]) + error
    y0 = max(q[2]-p[3], r[2]-s[3], p[0]-s[1]) - error
    y1 = min(q[3]-p[2], r[3]-s[2], p[1]-s[0]) + error
    if x0 > x1 or y0 > y1:
        return None
    return (max(0, x0, -x1)**2 + max(0, y0, -y1)**2,
            max(x0*x0, x1*x1) + max(y0*y0, y1*y1))


def measure(data, gradient, delta=0, inner=0, outer=None, parts=1):
    """Bound squared magnitudes using all ordered edge boxes, allowing repeats."""
    g, delta, inner = map(_number, (gradient, delta, inner))
    outer = None if outer is None else _number(outer)
    if min(g, delta, inner) < 0 or (outer is not None and outer < inner):
        raise ValueError("use nonnegative bounds and ordered support radii")
    if type(parts) is not int or parts < 1:
        raise ValueError("parts must be a positive integer")

    closed, scale, _ = _polygon(data, None)
    error = g + 2*delta
    # Work in common integer units even at rational subdivision points.
    d = error.denominator
    units = scale * parts * d
    path = [tuple(d*((parts-t)*x + t*y) for x, y in zip(a, b))
            for a, b in pairwise(closed) for t in range(parts)]
    root = _tree(path + [path[0]])
    lo = (inner*units)**2
    hi = None if outer is None else (outer*units)**2
    tolerance = int(units*error)
    best = 0
    stack = [(root,)*4]
    while stack:
        nodes = stack.pop()
        bounds = _range2(*(node[1] for node in nodes), tolerance)
        if bounds is None:
            continue
        low, high = bounds
        if hi is not None:
            high = min(high, hi)
        if high <= best or high < max(lo, low):
            continue
        i = max(range(4), key=lambda k: nodes[k][0])
        if nodes[i][0] == 1:
            best = high
        else:
            for child in nodes[i][2]:
                stack.append(nodes[:i] + (child,) + nodes[i+1:])
    upper = F(best, units**2)
    return {"error": error, "side_squared_upper": upper,
            "action_change_squared_upper": g*g*upper}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    parser.add_argument("--gradient", required=True)
    parser.add_argument("--delta", default="0")
    parser.add_argument("--inner", default="0")
    parser.add_argument("--outer")
    parser.add_argument("--parts", type=int, default=1)
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        result = measure(json.loads(raw, parse_float=F), args.gradient, args.delta,
                         args.inner, args.outer, args.parts)
        print(json.dumps(result, default=str))
    except (OSError, ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
