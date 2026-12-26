#!/usr/bin/env python3
"""Test fixed diagonal lengths with an unsigned gap or a clockwise phase window."""
import argparse
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
import json
from pathlib import Path

from actioncross import _atan
from components import _polygon
from defect import _gap_bounds
from directional import distance2, hull
from endpoint import cross, dot, sub
from search import _cube_vertices, _number, _reduce
from squarephase import _gap, _prefix
from variation import lerp


def _range(vectors):
    """Exact squared norm range on a convex hull, including lines and points."""
    return distance2(hull(vectors)), max(dot(v, v) for v in vectors)


def _pairs(poly, target):
    for i, j in combinations_with_replacement(range(len(poly)-1), 2):
        differences = [sub(a, b) for a, b in product(poly[i:i+2], poly[j:j+2])]
        lo, hi = _range(differences)
        if lo <= target <= hi:
            yield i, j


def _system(raw, edges):
    # X,Z,W,Y in that order. Common midpoint is two real affine conditions.
    rows = []
    for k in (0, 1):
        pairs = [(s*raw[i][k], s*raw[i+1][k]) for s, i in zip((1, 1, -1, -1), edges)]
        rows.append([b-a for a, b in pairs]+[-sum(a for a, _ in pairs)])
    return _reduce(rows)


def _split(rows, box, j):
    """Substitute t_j=(child+bit)/2 in the local clock and clear denominators."""
    a, b = box[j]
    mid = (a+b)/2
    for bit, interval in enumerate(((a, mid), (mid, b))):
        new = []
        for row in rows:
            r = [2*x for x in row]
            r[j] = row[j]
            r[-1] -= bit*row[j]
            new.append(r)
        yield new, box[:j]+(interval,)+box[j+1:]


def _corner(poly, prefix, edges, times):
    points = [lerp(poly[i], poly[i+1], t) for i, t in zip(edges, times)]
    f = [prefix[i]+t*(prefix[i+1]-prefix[i]) for i, t in zip(edges, times)]
    x, z, w, y = points
    return points, sub(x, z), sub(w, y), f[0]+f[1]-f[2]-f[3]


def _window_hits(lo, hi, area, window):
    """Does [lo,hi] meet any period translate of the closed window?"""
    a, b = window
    return ((hi-a)//area)*area + b >= lo


def _order_ranges(corners):
    # Independent copies of the convex section safely enlarge both ranges.
    possible = []
    for operation in (dot, cross):
        values = [operation(a[1], b[2]) for a, b in product(corners, repeat=2)]
        bounds = {}
        for sign in (-1, 1):
            lo, hi = sorted((sign*min(values), sign*max(values)))
            if hi > 0:
                bounds[sign] = (max(0, lo), hi)
        possible.append(bounds)
    for (d, dots), (c, crosses) in product(*(p.items() for p in possible)):
        yield -d*c, dots, crosses


@lru_cache(maxsize=1024)
def _angle(x):
    """Enclose 2 atan(x) on [0,1] using arguments at most 1/2."""
    if x <= F(1, 2):
        lo, hi = _atan(x)
        return 2*lo, 2*hi
    a, b = _angle(F(1, 2))
    lo, hi = _atan((2*x-1)/(2+x))
    return a+2*lo, b+2*hi


def _correction(target, dots, crosses):
    # tan(beta/2) = |cross| / (D + |dot|) for diagonals of squared length D.
    low = min(F(1), crosses[0]/(target+dots[1]))
    high = min(F(1), crosses[1]/(target+dots[0]))
    return target*_angle(low)[0]/4, target*_angle(high)[1]/4


def _possible_phases(corners, phases, target, corrected):
    low, high = min(phases), max(phases)
    for sign, dots, crosses in _order_ranges(corners):
        lo, hi = (low, high) if sign == 1 else (-high, -low)
        if corrected:
            a, b = _correction(target, dots, crosses)
            lo, hi = lo-b, hi-a
        yield lo, hi


def _inside_window(lo, hi, area, window):
    """Both bounds must lie in one and the same translate."""
    a, b = window
    return hi <= ((lo-a)//area)*area + b


def _clockwise(points, clocks, phase):
    """Return the acute clockwise labeling, skipping squares and repetitions."""
    x, z, w, y = points
    u, v = sub(x, z), sub(w, y)
    if not cross(u, v) or not dot(u, v):
        return None
    if cross(u, v)*dot(u, v) > 0:
        points, clocks = points[2:]+points[:2], clocks[2:]+clocks[:2]
        phase = -phase
    if dot(u, v) < 0:
        points, clocks = points[:2]+points[2:][::-1], clocks[:2]+clocks[2:][::-1]
    return points, clocks, phase


def check(data):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    prefix = _prefix(poly)
    area = prefix[-1]
    target = _number(data.get("diagonal_squared"))
    corrected = "action_window" in data
    window = data.get("action_window" if corrected else "clockwise_window")
    if "clockwise_window" in data:
        if corrected or "min_gap" in data or not isinstance(window, list) or len(window) != 2:
            raise ValueError("use only clockwise_window [lo,hi] or min_gap")
        window = tuple(map(_number, window))
        if not 0 < window[0] <= window[1] < area:
            raise ValueError("require 0 < lo <= hi < area")
        threshold = min(window[0], area-window[1])
    else:
        threshold = _number(data.get("min_gap"))
        if corrected:
            if not isinstance(window, list) or len(window) != 2:
                raise ValueError("use action_window [lo,hi] with min_gap")
            window = tuple(map(_number, window))
            if not 0 <= window[1]-window[0] < area:
                raise ValueError("require 0 <= hi-lo < area")
    depth = data.get("depth", 8)
    if target <= 0 or not 0 < threshold <= area/2:
        raise ValueError("require diagonal_squared > 0 and 0 < min_gap <= area/2")
    if type(depth) is not int or depth < 0:
        raise ValueError("depth must be a nonnegative integer")

    pairs = list(_pairs(poly, target))
    stats = dict(edge_pairs=len(pairs), systems=0, rank_one=0, nodes=0,
                 empty=0, gap_rejected=0, length_rejected=0, splits=0)
    report = dict(status="Experimental", area=area, diagonal_squared=target,
                  min_gap=threshold, depth=depth, order="XZWY", stats=stats)
    if window:
        report["action_window" if corrected else "clockwise_window"] = window
        stats["window_rejected"] = 0
    # Interchanging the two pairs negates the raw phase and preserves the gap.
    # In signed mode the two possible input pairs are tested inside each cell.
    for first, second in combinations_with_replacement(reversed(pairs), 2):
        edges = first+second
        stats["systems"] += 1
        rows, pivots = _system(raw, edges)
        if rows is None:
            stats["empty"] += 1
            continue
        if len(pivots) == 1:
            stats["rank_one"] += 1
        free = tuple(j for j in range(4) if j not in pivots)
        pending = [(rows, ((F(0), F(1)),)*4, depth)]

        while pending:
            rows, box, left = pending.pop()
            stats["nodes"] += 1
            clocks = sorted(set(_cube_vertices(rows, 4-len(free))))
            if not clocks:
                stats["empty"] += 1
                continue
            times = [tuple(a+t*(b-a) for (a, b), t in zip(box, ts)) for ts in clocks]
            corners = [_corner(poly, prefix, edges, ts) for ts in times]
            phases = [c[3] for c in corners]
            gap = _gap_bounds(min(phases), max(phases), area)
            if gap[1] < threshold:
                stats["gap_rejected"] += 1
                continue
            lengths = [_range([c[k] for c in corners]) for k in (1, 2)]
            if any(not lo <= target <= hi for lo, hi in lengths):
                stats["length_rejected"] += 1
                continue
            if window and not any(
                    _window_hits(lo, hi, area, window)
                    for lo, hi in _possible_phases(corners, phases, target, corrected)):
                stats["window_rejected"] += 1
                continue

            for ts, (points, u, v, phase) in zip(times, corners):
                if dot(u, u) == target == dot(v, v) and _gap(phase, area) >= threshold:
                    x, z, w, y = points
                    if sub(x, w) != sub(y, z) or len(set(points)) != 4:
                        raise ArithmeticError("failed rectangle check")
                    clock_values = [i+t for i, t in zip(edges, ts)]
                    if window:
                        labeled = _clockwise(points, clock_values, phase)
                        if labeled is None:
                            continue
                        points, clock_values, phase = labeled
                        if corrected:
                            d, k = abs(dot(u, v)), abs(cross(u, v))
                            a, b = _correction(target, (d, d), (k, k))
                            action = phase-b, phase-a
                            if not _inside_window(*action, area, window):
                                continue
                        elif not window[0] <= phase % area <= window[1]:
                            continue
                    witness = dict(points=points, clocks=clock_values,
                                   phase=phase, gap=_gap(phase, area))
                    if window:
                        witness["clockwise_residue"] = phase % area
                        if corrected:
                            witness["action_bounds"] = action
                    return dict(report, decision="witness", witness=witness)
            if not left:
                unresolved = dict(edges=edges, local_box=box, diagonal_ranges=lengths, gap_range=gap)
                return dict(report, decision="undecided", unresolved=unresolved)

            # Split a free clock. The old pivot columns stay independent in both
            # children and the local equations remain reduced in these columns.
            j = max(free, key=lambda i: max(t[i] for t in times)-min(t[i] for t in times))
            stats["splits"] += 1
            for child, bounds in _split(rows, box, j):
                pending.append((child, bounds, left-1))
    return dict(report, decision="absent")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text(), parse_float=F)),
                         default=str, indent=2))
    except (ValueError, ArithmeticError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
