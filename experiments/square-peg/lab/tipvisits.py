#!/usr/bin/env python3
"""Count distinct visits to circles centered at a polygon vertex, by squared radius."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path

from components import _polygon
from endpoint import cross, dot, sub
from search import _number


def _pieces(poly, origin, u, v):
    """Sweep open monotone branches and the distinct points separating them."""
    starts, stops, points = Counter(), Counter(), Counter()
    for a, b in pairwise(poly):
        p, q = sub(a, origin), sub(b, origin)
        d = sub(q, p)
        radii = [dot(p, p), dot(q, q)]
        points[radii[0]] += 1  # Assign each vertex to its outgoing edge.
        if 0 < -dot(p, d) < dot(d, d):
            foot = cross(p, d)**2/dot(d, d)
            points[foot] += 1
            radii.insert(1, foot)
        for x, y in pairwise(radii):
            starts[min(x, y)] += 1
            stops[max(x, y)] += 1

    # At a critical value count only branches passing strictly through it,
    # then add the vertices and tangent feet at that exact squared radius.
    levels = sorted(set(points) | {u, v})
    active = 0
    for i, r in enumerate(levels):
        if r > v:
            break
        active -= stops[r]
        if u <= r:
            yield r, r, True, active+points[r]
        active += starts[r]
        if u <= r < v:
            yield r, levels[i+1], False, active


def _merge(parts):
    """Join equal labels across a shared endpoint only when it is included."""
    out = []
    for a, b, closed, label in parts:
        if out and out[-1].get("count") == label and out[-1]["interval"][1] == a and (
                closed or out[-1]["closed"][1]):
            out[-1]["interval"][1] = b
            out[-1]["closed"][1] = closed
        else:
            entry = dict(interval=[a, b], closed=[closed, closed])
            if label is not None:
                entry["count"] = label
            out.append(entry)
    return out


def check(data):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    vertex, threshold = data.get("vertex"), data.get("threshold")
    if type(vertex) is not int or not 0 <= vertex < len(raw)-1:
        raise ValueError("vertex must be a zero-based polygon vertex index")
    if type(threshold) is not int:
        raise ValueError("threshold must be an integer")
    window = data.get("radii_squared")
    if not isinstance(window, list) or len(window) != 2:
        raise ValueError("give radii_squared as [u,v]")
    u, v = map(_number, window)
    if not 0 < u < v:
        raise ValueError("require 0 < u < v")

    poly = [tuple(F(x, scale) for x in p) for p in raw]
    parts = list(_pieces(poly, poly[vertex], u, v))
    counts = _merge(parts)
    gaps = _merge((a, b, closed, None) for a, b, closed, n in parts if n < threshold)
    ratios = (g["interval"][1]/g["interval"][0] for g in gaps)
    return dict(status="Experimental", vertex=vertex, center=poly[vertex],
                radii_squared=[u, v], threshold=threshold, counts=counts,
                min_count=min(c["count"] for c in counts),
                max_count=max(c["count"] for c in counts),
                below_threshold=gaps, largest_squared_ratio_sup=max(ratios, default=None))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text(), parse_float=F)),
                         default=str, indent=2))
    except (ValueError, OSError, ArithmeticError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
