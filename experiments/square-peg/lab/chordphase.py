#!/usr/bin/env python3
"""Exact short-arc areas and open-chord intersections at four polygon clocks."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from math import ceil
from pathlib import Path

from bridge import _arc
from components import _polygon
from endpoint import cross, dot, sub
from itinerary import _at
from squarephase import _gap, _prefix
from supportarc import _hull


NAMES = "PQRS"
SIDES = ("PQ", "QR", "RS", "SP")
PAIRS = SIDES + ("PR", "QS")


def _number(value):
    if isinstance(value, bool) or not isinstance(value, (int, str, F)):
        raise ValueError("use integers or rational strings for clocks and threshold")
    try:
        return F(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError("invalid rational clock or threshold") from error


def _corners(poly, times):
    if not isinstance(times, list) or len(times) != 4:
        raise ValueError("supply four clocks under times")
    n = len(poly)-1
    clocks = [_number(t) % n for t in times]
    if len(set(clocks)) != 4:
        raise ValueError("the four clocks must be distinct modulo the period")
    indexed = {_at(poly, t): t for t in clocks}
    hull = _hull(indexed)
    if len(hull) != 4:
        raise ValueError("the four marked points must be in strictly convex position")
    # Keep the first input as P, then assign Q,R,S in geometric CCW order.
    i = hull.index(_at(poly, clocks[0]))
    points = hull[i:]+hull[:i]
    return points, dict(zip(NAMES, (indexed[p] for p in points)))


def _fit(points):
    """Least-squares square m + (v, iv, -v, -iv) for this cyclic labeling."""
    p, q, r, s = points
    center = tuple(sum(coords)/4 for coords in zip(*points))
    x, y = sub(p, r)
    a, b = sub(q, s)
    u, v = (x+b)/4, (y-a)/4
    side2 = 2*(u*u+v*v)
    targets = [(center[0]+h, center[1]+k) for h, k in ((u,v), (-v,u), (-u,-v), (v,-u))]
    errors = [sub(z, target) for z, target in zip(points, targets)]
    error2 = max(dot(z, z) for z in errors)
    return dict(square=not error2, side_squared=side2, max_error_squared=error2,
                relative_error_squared=error2/side2, vertices=targets)


def _contacts(arc):
    """Chord parameters of isolated contacts and closures of overlap intervals."""
    start, end = arc[0], arc[-1]
    chord = sub(end, start)
    spans = []
    for p, q in pairwise(arc):
        edge, offset = sub(q, p), sub(p, start)
        den = cross(chord, edge)
        if den:
            t, u = cross(offset, edge)/den, cross(offset, chord)/den
            if 0 < t < 1 and 0 <= u <= 1:
                spans.append((t, t))
        elif not cross(chord, offset):
            a, b = sorted(dot(sub(z, start), chord)/dot(chord, chord) for z in (p, q))
            a, b = max(F(0), a), min(F(1), b)
            if a < b:
                spans.append((a, b))

    # Deduplicate hits at vertices, including vertices on overlapping edges.
    merged = []
    for a, b in sorted(spans):
        if merged and merged[-1][1] >= a:
            merged[-1] = (merged[-1][0], max(merged[-1][1], b))
        else:
            merged.append((a, b))
    return [a for a, b in merged if a == b], [(a, b) for a, b in merged if a < b]


def _pair(poly, primitive, u, v, threshold):
    n = len(poly)-1
    length = (v-u) % n
    # In a half-lap tie use the nonwrapping arc in both orientations.
    forward = 2*length < n or (2*length == n and u < v)
    arc = _arc(poly, u, v) if forward else _arc(poly, v, u)[::-1]
    h = _prefix(arc+arc[:1])[-1]
    area = abs(primitive[-1])
    start = primitive[int(u)]+cross(poly[int(u)], arc[0])/2
    end = primitive[int(v)]+cross(poly[int(v)], arc[-1])/2
    wrap = int(v < u) if forward else -int(u < v)
    if h != end-start-cross(arc[0], arc[-1])/2 + wrap*primitive[-1]:
        raise ArithmeticError("chord area disagrees with the oriented primitive")
    hull = _hull(arc)
    hull_area = _prefix(hull+hull[:1])[-1]
    hits, overlaps = _contacts(arc)
    # Each connected interval of overlap contributes zero signed area.
    # Remove them and split at the isolated hits to bound the other pieces.
    bound = (1+len(hits)+len(overlaps))*hull_area
    if abs(h) > bound:
        raise ArithmeticError("signed area exceeds the split-arc bound")
    gap = _gap(h, area)
    active = gap >= threshold
    need = max(0, ceil(threshold/hull_area)-1) if active else None
    return dict(clock_length=min(length, n-length), forward=forward, signed_area=h,
                absolute_area=abs(h), phase_gap=gap, hull_area=hull_area,
                count="infinite" if overlaps else len(hits), contacts=hits,
                overlaps=overlaps, area_bound=bound, selected=active, required_count=need)


def check(data):
    raw, scale, _ = _polygon(data, None)
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    points, clocks = _corners(poly, data.get("times"))
    threshold = _number(data.get("threshold"))
    if threshold <= 0:
        raise ValueError("use a positive area threshold")
    primitive = _prefix(poly)
    area, n = abs(primitive[-1]), len(poly)-1
    times = sorted(clocks.values())
    span = n-max(b-a for a, b in pairwise(times+[times[0]+n]))
    pairs = {key: _pair(poly, primitive, clocks[key[0]], clocks[key[1]], threshold)
             for key in PAIRS}
    stars = [name for name in NAMES
             if all(row["selected"] for key, row in pairs.items() if name in key)]
    four = all(pairs[key]["selected"] for key in SIDES)
    opposite = [_gap(pairs[a]["signed_area"]+pairs[b]["signed_area"], area)
                for a, b in (("PQ", "RS"), ("QR", "SP"))]
    return dict(status="Proof draft", area=area, threshold=threshold, period=n, span=span,
                common_short_interval=2*span < n, clocks=clocks, points=dict(zip(NAMES, points)),
                fit=_fit(points), pairs=pairs, opposite_gaps=opposite,
                opposite_fractions=[gap/area for gap in opposite], stars=stars, four_sides=four)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(), parse_float=F))
        print(json.dumps(result, default=str, indent=2))
    except (OSError, ValueError, ArithmeticError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
