#!/usr/bin/env python3
"""Certify a rectangle of prescribed side s on a simple polygon (L282).

Example from the lab directory:
  echo '{"polygon":[[0,0],[1,0],[1,1],[0,1]],"s":"1/2","pairs":[[0,1],[3,2]],"t":["1/3","1/2"]}' | python3 -B chordcylinder.py -
  python3 -B -m unittest test_chordcylinder

Use a JSON file or - for stdin. Edges are indexed from zero in input
order, with equal time per edge and affine traversal. An optional final
copy of the first vertex is ignored. Each pair gives the start and end
edge of a chord with vector s*(1-t^2,2t)/(1+t^2). Both chords use the
same closed t interval. Give integers, decimals or quoted fractions.

Both branches must stay on their edges with opposite shortest clock
signs in input order throughout. A strict sign change of h1-h2, h=z dot
e+s/2, proves a common perpendicular bisector by continuity. The starts
are distinct by simplicity and the signs. Companion bounds are squared.
Optional steps (default 12) bisect only after validating the full interval.
Inconclusive means this bracket failed. Parallel edges within a pair,
half-lap ties and tangencies without sign change are not covered.
"""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import cross, sub
from search import _number


class _NoBranch(Exception):
    """The chosen edge pair does not pass the interval test."""


def _pair(value, name):
    if not isinstance(value, (tuple, list)) or len(value) != 2:
        raise ValueError(f"{name} needs two entries")
    return value


def _value(poly, t):
    a, b, c = poly
    return a + t*(b + t*c)


def _range(poly, left, right):
    """Exact extrema of the numerator, including any interior vertex."""
    _, b, c = poly
    values = [_value(poly, left), _value(poly, right)]
    if c and left < (vertex := -b/(2*c)) < right:
        values.append(_value(poly, vertex))
    return min(values), max(values)


def _branch(path, pair, s, left, right):
    i, j = pair
    a, b = path[i], path[j]
    u, v = sub(path[i+1], a), sub(path[j+1], b)
    det = cross(u, v)
    if not det:
        raise _NoBranch("parallel edges")

    # For local edge times A/(1+t²), B/(1+t²), solve
    # A*u - B*v = (1+t²)*(b-a) - s*(1-t²,2t) coefficient by coefficient.
    x, y = sub(b, a)
    rhs = ((x-s, y), (0, -2*s), (x+s, y))
    start, end = (tuple(cross(r, w)/det for r in rhs) for w in (v, u))
    den = (1, 0, 1)
    for p in (start, end):
        if (_range(p, left, right)[0] < 0 or
                _range(tuple(d-z for d, z in zip(den, p)), left, right)[0] < 0):
            raise _NoBranch("chord endpoint leaves its edge")

    # The forward gap in edge units is (j-i)%n + (B-A)/(1+t²).
    # It is strictly between 0 and n since the endpoints differ (s>0).
    n = len(path)-1
    offset = (j-i) % n - F(n, 2)
    half_test = tuple(offset*d + q-p for d, p, q in zip(den, start, end))
    lo, hi = _range(half_test, left, right)
    if lo <= 0 <= hi:
        raise _NoBranch("half-lap tie")
    origin = [tuple(z*d + w*p for d, p in zip(den, start)) for z, w in zip(a, u)]
    return origin, 1 if hi < 0 else -1


def _companion_squared(delta, left, right):
    # At a root the difference of chord starts is the other side vector.
    lower = upper = 0
    for poly in delta:
        a, b = _range(poly, left, right)
        lower += 0 if a <= 0 <= b else min(a*a, b*b)
        upper += max(a*a, b*b)
    small, large = _range((F(1), F(0), F(1)), left, right)
    return lower/large**2, upper/small**2


def check(data):
    """Check one bracket. Return exact fractions, serializable using default=str."""
    raw, scale, orientation = _polygon(data, None)
    path = [(F(x, scale), F(y, scale)) for x, y in raw]
    s = _number(data.get("s"))
    left, right = map(_number, _pair(data.get("t"), "t"))
    steps = data.get("steps", 12)
    if s <= 0 or left >= right:
        raise ValueError("use positive s and strictly increasing t endpoints")
    if type(steps) is not int or steps < 0:
        raise ValueError("steps must be a nonnegative integer")
    pairs = _pair(data.get("pairs"), "pairs")
    for pair in pairs:
        if any(type(i) is not int or not 0 <= i < len(path)-1
               for i in _pair(pair, "edge pair")):
            raise ValueError("use zero-based edge indices within one lap")

    report = dict(status="inconclusive", s=s, orientation=orientation,
                  pairs=pairs, t=(left, right), steps=steps)
    branches = []
    for pair in pairs:
        try:
            branches.append(_branch(path, pair, s, left, right))
        except _NoBranch as exc:
            return dict(report, reason=str(exc), failed_pair=pair)
    first, second = branches
    report["clock_signs"] = (first[1], second[1])
    if first[1] == second[1]:
        return dict(report, reason="same clock sign")
    delta = [tuple(a-b for a, b in zip(p, q)) for p, q in zip(first[0], second[0])]

    def difference(t):
        x, y = (_value(poly, t) for poly in delta)
        return (x*(1-t*t) + y*2*t)/(1+t*t)**2

    low, high = difference(left), difference(right)
    report["height_difference"] = (low, high)
    if low*high >= 0:
        return dict(report, reason="no strict sign change")
    for _ in range(steps):
        mid = (left+right)/2
        value = difference(mid)
        if not value:
            left = right = mid
            break
        if low*value > 0:
            left = mid
        else:
            right = mid
    return dict(report, status="certified", root_t=(left, right),
                companion_squared=_companion_squared(delta, left, right))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        print(json.dumps(check(json.loads(raw, parse_float=F)), default=str, indent=2))
    except (OSError, ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
