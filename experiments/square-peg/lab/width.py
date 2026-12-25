#!/usr/bin/env python3
"""Proof draft A33 (L56). Exact width and fibre checks for finite convex snapshots."""
import argparse
from fractions import Fraction as F
from itertools import combinations
import json
import sys


def number(x):
    if isinstance(x, bool) or not isinstance(x, (int, float, str, F)):
        raise ValueError("expected rational coordinates")
    try:
        return F(str(x)) if isinstance(x, float) else F(x)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"invalid rational coordinate {x!r}") from exc


def point(p):
    if not isinstance(p, (list, tuple)) or len(p) != 2:
        raise ValueError("expected a vertex [x,y]")
    return tuple(map(number, p))


def sub(p, q):
    return p[0]-q[0], p[1]-q[1]


def dot(p, q):
    return p[0]*q[0]+p[1]*q[1]


def cross(p, q):
    return p[0]*q[1]-p[1]*q[0]


def dist2(p, q):
    v = sub(p, q)
    return dot(v, v)


def edges(poly):
    return zip(poly, poly[1:]+poly[:1])


def side(a, b, p):
    return cross(sub(b, a), sub(p, a))


def polygon(raw):
    """Validate boundary order without replacing a bad polygon by its hull."""
    if not isinstance(raw, (list, tuple)):
        raise ValueError("each snapshot must be a list of vertices")
    poly = [point(p) for p in raw]
    if poly and poly[-1] == poly[0]:
        poly.pop()
    if len(poly) < 3 or len(set(poly)) != len(poly):
        raise ValueError("each polygon needs at least three vertices and no repetitions")
    area2 = sum(cross(a, b) for a, b in edges(poly))
    if not area2:
        raise ValueError("polygon has zero signed area")
    if area2 < 0:
        poly.reverse()
    if any(side(a, b, p) < 0 for a, b in edges(poly) for p in poly):
        raise ValueError("vertices must follow a convex polygon boundary in order")
    start = poly.index(min(poly))
    return poly[start:]+poly[:start]


def inclusion(inner, outer):
    strict = True
    for a, b in edges(outer):
        for p in inner:
            value = side(a, b, p)
            if value < 0:
                return {"included": False, "strict": False,
                        "outside_vertex": p, "separating_edge": [a, b]}
            if not value:
                strict = False
    return {"included": True, "strict": strict}


def dimensions(poly):
    p, q = max(combinations(sorted(poly), 2), key=lambda t: dist2(*t))
    d2 = dist2(p, q)
    candidates = []
    for a, b in edges(poly):
        distance, r = max((side(a, b, z), z) for z in poly)
        candidates.append((distance**2 / dist2(a, b), a, b, r))
    w2, a, b, r = min(candidates)
    area = sum(cross(a, b) for a, b in edges(poly))/2
    return {"diameter_squared": d2, "diameter_pair": [p, q],
            "width_squared": w2, "width_edge": [a, b], "opposite_vertex": r,
            "area": area, "area_bound_ok": area**2 <= d2*w2,
            "aspect_ok": d2 >= 10**18*w2}


def frame_measurements(poly, start, width2, initial_width2):
    """Use rational coordinates (U,V) equal to physical coordinates times D_start."""
    origin, end = start
    axis = sub(end, origin)
    d2 = dot(axis, axis)
    local = [(dot(axis, sub(p, origin)), cross(axis, sub(p, origin))) for p in poly]

    def unscale(u, v):
        return (origin[0]+(axis[0]*u-axis[1]*v)/d2,
                origin[1]+(axis[1]*u+axis[0]*v)/d2)

    # Between vertex levels the upper and lower boundaries are affine.
    best = None
    for u in sorted({x for x, _ in local}):
        heights = [y for x, y in local if x == u]
        for (x, y), (z, w) in edges(local):
            if min(x, z) < u < max(x, z):
                heights.append(y+(w-y)*(u-x)/(z-x))
        lo, hi = min(heights), max(heights)
        if best is None or hi-lo > best[0]:
            best = hi-lo, u, lo, hi
    length, u, lo, hi = best
    fibre2 = length**2/d2
    vs = [y for _, y in local]
    span = max(vs)-min(vs)
    span2 = span**2/d2
    contains = inclusion(start, poly)["included"]
    area = sum(cross(a, b) for a, b in edges(poly))/2
    return {"contains_start_diameter": contains,
            "triangle_area_sum": span/2 if contains else None,
            "triangle_bound_ok": contains and span/2 <= area,
            "vertical_span_squared": span2, "span_bound_ok": span2 <= 64*initial_width2,
            "max_fibre_squared": fibre2, "scaled_abscissa": u,
            "fibre_endpoints": [unscale(u, lo), unscale(u, hi)],
            "fibre_bound_ok": width2 <= fibre2 <= span2}


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("snapshots"), list):
        raise ValueError("expected an object containing snapshots")
    polys = list(map(polygon, data["snapshots"]))
    n = len(polys)
    if n < 2:
        raise ValueError("give at least two snapshots")
    block = data.get("block", [0, n-1])
    if (not isinstance(block, (list, tuple)) or len(block) != 2
            or any(type(i) is not int for i in block) or not 0 <= block[0] < block[1] < n):
        raise ValueError("block must be two increasing zero-based snapshot indices")
    i, j = block
    dims = [dimensions(p) for p in polys]
    steps = [inclusion(inner, outer) for inner, outer in zip(polys, polys[1:])]
    nested = all(t["included"] for t in steps)
    aspect = all(d["aspect_ok"] for d in dims)

    first, last = dims[i], dims[j]
    start = first["diameter_pair"]
    dr = last["diameter_squared"]/first["diameter_squared"]
    wr = last["width_squared"]/first["width_squared"]
    growth = dr <= 4 and wr <= 4
    rows = []
    for k in range(i, j+1):
        item = frame_measurements(polys[k], start, dims[k]["width_squared"], first["width_squared"])
        rows.append(dict(index=k, **item))
    area_ok = (all(d["area"] <= last["area"] for d in dims[i:j+1])
               and last["area_bound_ok"]
               and last["diameter_squared"]*last["width_squared"]
               <= 16*first["diameter_squared"]*first["width_squared"])
    frame_ok = all(r["triangle_bound_ok"] and r["span_bound_ok"] and r["fibre_bound_ok"]
                   for r in rows)
    return {"test": "A33", "lemma": "L56", "status": "Proof draft",
            "snapshots": dims, "inclusions": steps, "nested": nested, "aspect_ok": aspect,
            "block": {"indices": [i, j], "starting_diameter": start,
                      "diameter_ratio_squared": dr, "width_ratio_squared": wr,
                      "diameter_growth_ok": dr <= 4, "width_growth_ok": wr <= 4,
                      "growth_ok": growth, "area_chain_ok": area_ok,
                      "span_limit_squared": 64*first["width_squared"], "measurements": rows},
            "verified": nested and aspect and growth and area_ok and frame_ok}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON input file or - for standard input")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=str))
    return 0 if result["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
