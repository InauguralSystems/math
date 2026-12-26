#!/usr/bin/env python3
"""Proof draft A143. Exact area with multiplicity for two completed corners."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, pairwise, product
import json
from pathlib import Path
import sys

from bridge import _arc, _first
from components import _polygon
from endpoint import cross, direct_winding, sub
from faces import _gaps
from itinerary import _at
from prism import _clip_to, _mean
from sight import _add, _rot
from strip import _triangles
from supportarc import _hull


def _input(data):
    pts, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [tuple(F(x, scale) for x in p) for p in pts]
    n = len(poly)-1
    hull = [poly.index(z) for z in _hull(poly)]
    gaps = [[a % n, b % n] for i, j in pairwise(hull+hull[:1]) for a, b in _gaps(poly, i, j)]
    gap = data.get("gap")
    if gap not in gaps or any(type(k) is not int for k in gap):
        raise ValueError("supply two vertex indices bounding one open gap")
    a, b = gap
    return poly, [poly[k % n] for k in range(b, b-(b-a) % n-1, -1)]


def _area(loop):
    return sum(cross(a, b) for a, b in pairwise(loop+loop[:1]))/2


def _points(poly, pair):
    s, q = (_at(poly, t) for t in pair)
    d = _rot(sub(q, s))
    return _add(s, d), _add(q, d)


def _label(poly, times):
    s, q = times
    p, r = _points(poly, times)
    first = _first(poly, p, _at(poly, s))
    h = direct_winding([p]+_arc(poly, first, s), r)
    j = direct_winding(_arc(poly, s, q), r)
    return h, j


def _pieces(poly, pocket):
    """Clip each clock cell against triangle decompositions of both regions."""
    inside, outside = [[[path[k] for k in tri] for tri in _triangles(path)]
                       for path in (poly[:-1], pocket)]

    def p(z):
        return _points(poly, z)[0]

    def r(z):
        return _points(poly, z)[1]

    for i, j in product(range(len(poly)-1), repeat=2):
        box = [(F(i+x), F(j+y)) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]
        if not _area(list(map(p, box))):
            continue
        for tri in inside:
            part = _clip_to(box, tri, p)
            if len(part) < 3:
                continue
            for t in outside:
                cut = _clip_to(part, t, r)
                if len(cut) < 3:
                    continue
                left, right = list(map(p, cut)), list(map(r, cut))
                if _area(left) != _area(right):
                    raise ArithmeticError("projected signed areas differ")
                yield _label(poly, _mean(cut)), left, right


def _histogram(loops):
    """Areas by (number of sheets, signed degree) via vertical slabs."""
    edges = []
    levels = set()
    for loop in loops:
        sign = 1 if _area(loop) > 0 else -1
        for (x, y), (u, v) in pairwise(loop+loop[:1]):
            levels.add(x)
            if x == u:
                continue
            m = (v-y)/(u-x)
            step = 1 if x < u else -1
            edges.append((min(x, u), max(x, u), m, y-m*x, sign*step, step))
    for (a, b, m, c, _, _), (lo, hi, k, d, _, _) in combinations(edges, 2):
        if m != k and max(a, lo) < min(b, hi):
            x = (d-c)/(m-k)
            if max(a, lo) < x < min(b, hi):
                levels.add(x)
    result = Counter()
    for lo, hi in pairwise(sorted(levels)):
        x = (lo+hi)/2
        count = degree = 0
        prev = None
        for y, step, orient in sorted((m*x+c, ds, dd) for a, b, m, c, ds, dd in edges if a < x < b):
            if count and prev != y:
                if abs(degree) > count or (count-degree) % 2:
                    raise ArithmeticError("invalid sheet count")
                result[count, degree] += (hi-lo)*(y-prev)
            count += step
            degree += orient
            prev = y
        if count or degree:
            raise ArithmeticError("unclosed vertical slice")
    return result


def _report(loops, details):
    cells = _histogram(loops)
    mass = sum(n*a for (n, _), a in cells.items())
    signed = sum(d*a for (_, d), a in cells.items())
    if (mass != sum(abs(_area(z)) for z in loops) or
            signed != sum(_area(z) for z in loops)):
        raise ArithmeticError("area from coverage differs from area by pieces")
    row = dict(area=sum(cells.values()), mass=mass, signed=signed,
               absolute_degree=sum(abs(d)*a for (_, d), a in cells.items()),
               peak=max(n for n, d in cells),
               positive=(mass+signed)/2, negative=(mass-signed)/2,
               peak_positive=max((n+d)//2 for n, d in cells),
               peak_negative=max((n-d)//2 for n, d in cells))
    if details:
        row["coverage"] = [dict(sheets=n, degree=d, area=a) for (n, d), a in sorted(cells.items())]
    return row


def check(data, details=False):
    poly, pocket = _input(data)
    by_pair = defaultdict(list)
    for pair, left, right in _pieces(poly, pocket):
        by_pair[pair].append((left, right))
    rows = []
    for pair, pieces in sorted(by_pair.items()):
        p, r = [_report(group, details) for group in zip(*pieces)]
        if p["mass"] != r["mass"] or p["signed"] != r["signed"]:
            raise ArithmeticError("projected integrals differ")
        rows.append(dict(pair=pair, P=p, R=r))
    return dict(status="Proof draft", interior=_area(poly[:-1]), pocket=_area(pocket), labels=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, OSError, ArithmeticError) as exc:
        print(f"pairarea: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
