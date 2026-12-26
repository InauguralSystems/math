#!/usr/bin/env python3
"""Bound spans in every rotating cone about a fixed interior point of a polygon."""
import argparse
from fractions import Fraction as F
from itertools import combinations_with_replacement, pairwise, product
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import cross, direct_winding, dot, point, sub


def _nearest(a, b):
    edge = sub(b, a)
    t = max(0, min(1, -dot(a, edge) / dot(edge, edge)))
    return tuple(x + t*d for x, d in zip(a, edge))


def _far(p, r2):
    # |p|^2 > (3 + 2 sqrt(2)) r^2. Keep the sign before squaring.
    excess = dot(p, p) - 3*r2
    return excess > 0 and excess**2 > 8*r2**2


def _cover(edge, foot, r2, bits):
    """On each half edge distance increases from its minimum. Round outwards."""
    if _far(foot, r2):
        yield edge
        return
    for end in edge:
        if _far(end, r2):
            lo, hi = foot, end
            for _ in range(bits):
                mid = tuple((x+y)/2 for x, y in zip(lo, hi))
                if _far(mid, r2):
                    hi = mid
                else:
                    lo = mid
            yield lo, end


def _separated(left, right):
    # One signed inequality must hold across the full product of the segments.
    return any(all(sign*cross(u, v) >= dot(u, v) for u, v in product(left, right))
               for sign in (-1, 1))


def _below(span2, r2):
    excess = span2 - 2*r2
    return excess < 0 or excess**2 < 2*r2**2


def measure(data, observer=None, *, bits=16):
    """A sufficient test only. Failure to certify says nothing about existence."""
    closed, scale, _ = _polygon(data, None)
    if type(bits) is not int or bits < 0:
        raise ValueError("bits must be a nonnegative integer")
    origin = point(data.get("origin") if observer is None else observer)
    path = [sub((F(x, scale), F(y, scale)), origin) for x, y in closed]
    parts = [(edge, _nearest(*edge)) for edge in pairwise(path)]
    r2 = min(dot(p, p) for _, p in parts)
    if r2 == 0 or not direct_winding(path[:-1], (0, 0)):
        raise ValueError("observer must lie strictly inside the polygon")
    cover = [piece for edge, p in parts for piece in _cover(edge, p, r2, bits)]
    bound = F(0)
    for left, right in combinations_with_replacement(cover, 2):
        if not _separated(left, right):
            for u, v in product(left, right):
                d = sub(u, v)
                bound = max(bound, dot(d, d))
    passed = _below(bound, r2)
    return dict(clearance_squared=r2, span_upper_squared=bound,
                certified=passed, side_lower_squared=2*r2 if passed else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for standard input")
    parser.add_argument("--observer", nargs=2, help="override the JSON origin")
    parser.add_argument("--bits", type=int, default=16, help="bisections per radial crossing")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        result = measure(json.loads(raw, parse_float=F), args.observer, bits=args.bits)
        print(json.dumps(result, default=str, indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))
