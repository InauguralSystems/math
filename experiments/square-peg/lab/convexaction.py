#!/usr/bin/env python3
"""Enclose the convex polygon action max_ray min_u (|K intersect (K-u)| + k |u|^2/2).

    python3 -B convexaction.py examples/box.json --k 1/2 --bits 16
    echo '{"xy":[[0,0],[3,0],[0,1]]}' | python3 -B convexaction.py -

Give a convex boundary under polygon or xy, singly or in an array.
The interval width is at most area / 2^bits. The reported displacement
minimizes on the ray certifying the lower bound. When the translation score
meets the upper bound, return four verified corners. All arithmetic is rational.
"""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from anchored import _clip_segment, _inside, _overlap_area
from components import _polygon
from directional import det, hull, sub
from endpoint import dot, point
from search import _number


def _body(data):
    closed, scale, _ = _polygon(data, None)
    boundary = hull(closed)
    twice = sum(det(a, b) for a, b in pairwise(boundary))
    if abs(sum(det(a, b) for a, b in pairwise(closed))) != twice:
        raise ValueError("expected a convex polygon")
    poly = [(F(x, scale), F(y, scale)) for x, y in boundary]
    # A shift with larger L1 norm cannot have any overlap.
    span = sum(max(c)-min(c) for c in zip(*poly))
    return poly, F(twice, 2*scale**2), span


def _slices(path, heights):
    """Horizontal sections of a CCW polygon, with coordinates stored as (h,x)."""
    def wall(sign):
        # Right edges go up, left edges down. Interpolate through the
        # extreme heights too, using the ends of any horizontal faces.
        edges = iter(sorted((p, q) if sign > 0 else (q, p)
                            for p, q in pairwise(path) if sign*(q[0]-p[0]) > 0))
        (a, x), (b, y) = next(edges)
        for h in heights:
            while h > b:
                (a, x), (b, y) = next(edges)
            yield x+(y-x)*(h-a)/(b-a)
    return zip(wall(-1), wall(1))


def _events(poly, u, d):
    """Overlap at u+t*d as a sum of A*(t-r)_+^2 + B*(t-r)_+."""
    # In area-preserving (x,h) coordinates d moves x by one.
    axis = 0 if d[0] else 1
    path = [(det(d, p), p[axis]/d[axis]) for p in poly]
    shift, offset = det(d, u), F(u[axis], d[axis])
    levels = {h for h, _ in path}
    lo, hi = min(levels)-min(shift, 0), max(levels)-max(shift, 0)
    events = defaultdict(lambda: [F(0), F(0)])
    if lo >= hi:
        return events

    heights = sorted({h for z in levels for h in (z, z-shift) if lo <= h <= hi})
    sections = zip(heights, _slices(path, heights),
                   _slices(path, [h+shift for h in heights]))

    def terms(left, right):
        # Intersect [l,r] with [a,b] - offset - t. Its length is
        # the alternating sum (+,-,-,+) of four positive parts.
        l, r = left
        a, b = right
        return r-a+offset, l-a+offset, r-b+offset, l-b+offset

    for (h, p, q), (j, v, w) in pairwise(sections):
        for sign, a, b in zip((1, -1, -1, 1), terms(p, q), terms(v, w)):
            # Integrate (t+c(h))_+ on this height interval. The affine
            # function c has endpoint values a,b, possibly equal.
            weight = sign*(j-h)
            if a == b:
                events[-a][1] += weight
            else:
                slope = weight/(2*(b-a))
                events[-b][0] += slope
                events[-a][0] -= slope
    return events


def _extreme(poly, k, u, v, choose):
    """Exact min or max on a nonconstant displacement segment."""
    d = sub(v, u)
    events = _events(poly, u, d)
    A, B, C = k*dot(d, d)/2, k*dot(u, d), k*dot(u, u)/2
    candidates = []
    left = F(0)
    for r in sorted(set(events) | {F(1)}):
        if r > 0:
            times = [left, r]
            if A and left < -B/(2*A) < r:
                times.append(-B/(2*A))
            candidates.extend(((A*t+B)*t+C, t) for t in times)
            if r == 1:
                break
            left = r
        a, b = events[r]
        A, B, C = A+a, B+b-2*a*r, C+r*(a*r-b)
    value, t = choose(candidates)
    return value, tuple(x+t*y for x, y in zip(u, d))


def _ray(poly, span, k, direction):
    norm = sum(map(abs, direction))
    if not norm:
        raise ValueError("expected a nonzero direction")
    end = tuple(x*span/norm for x in direction)
    return _extreme(poly, k, (F(0), F(0)), end, min)


def _ratio(k):
    k = _number(k)
    if k <= 0:
        raise ValueError("k must be positive")
    return k


def ray_minimum(data, direction, *, k=1):
    """Return the exact value and minimizing displacement on a given ray."""
    poly, _, span = _body(data)
    return _ray(poly, span, _ratio(k), point(direction))


def _corners(poly, u, v):
    """Find a starting vertex on all four translated boundaries."""
    shifts = [(0, 0), u, (u[0]+v[0], u[1]+v[1]), v]
    copies = [[sub(p, w) for p in poly] for w in shifts[1:]]
    for segment in pairwise(poly):
        for shape in copies:
            segment = _clip_segment(*segment, shape)
            if segment is None:
                break
        else:
            # A boundary contact inside a clipped segment forces the
            # entire segment onto the same supporting line.
            for x, y in segment:
                if not any(_inside((x, y), shape) for shape in copies):
                    return [(x+a, y+b) for a, b in shifts]
    raise ArithmeticError("exact action bounds agree but no rectangle was found")


def measure(data, *, k=1, bits=16):
    """Refine a fan of rays until the error is at most area / 2^bits."""
    if type(bits) is not int or bits < 1:
        raise ValueError("bits must be a positive integer")
    k = _ratio(k)
    poly, area, span = _body(data)
    tol = area / 2**bits
    x, y = (F(1), F(0)), (F(0), F(1))
    a, u = _ray(poly, span, k, x)
    b, v = _ray(poly, span, k, y)
    lower, witness = max((a, u), (b, v))
    rays, upper = 2, lower
    # The objective is even. Each segment joining two minimizing shifts
    # meets every ray in its sector, so its maximum bounds every ray
    # minimum there. A parent bound also applies to both children.
    stack = [(x, y, u, v, area), (y, (F(-1), F(0)), v, (-u[0], -u[1]), area)]
    while stack:
        left, right, p, q, cap = stack.pop()
        bound = min(cap, _extreme(poly, k, p, q, max)[0])
        if bound <= lower+tol:
            upper = max(upper, bound)
            continue
        # Bisect on the L1 unit diamond. Strict radial convexity gives
        # continuous positive minimizers, so the segments shrink to points.
        mid = tuple((a+b)/2 for a, b in zip(left, right))
        value, w = _ray(poly, span, k, mid)
        rays += 1
        lower, witness = max((lower, witness), (value, w))
        stack.extend([(left, mid, p, w, bound), (mid, right, w, q, bound)])
    shift = (-k*witness[1], k*witness[0])
    loss = _overlap_area(poly, [sub(p, shift) for p in poly])
    score = area-loss-dot(shift, shift)/(2*k)
    if not lower <= score <= upper:
        raise ArithmeticError("translation score outside the certified bounds")
    return dict(area=area, k=k, bits=bits, rays=rays, lower=lower, upper=upper,
                lower_displacement=witness, translation=shift, translation_score=score,
                corners=_corners(poly, witness, shift) if score == upper else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", help="convex polygon JSON file or - for stdin")
    parser.add_argument("--k", default="1", help="positive rational ratio (default 1)")
    parser.add_argument("--bits", type=int, default=16, help="relative to area (default 16)")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        data = json.loads(raw, parse_float=F)
        options = dict(k=args.k, bits=args.bits)
        if isinstance(data, list):
            result = [dict(measure(item, **options), id=item.get("id", i))
                      for i, item in enumerate(data)]
        else:
            result = measure(data, **options)
        print(json.dumps(result, default=str))
    except (OSError, ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
