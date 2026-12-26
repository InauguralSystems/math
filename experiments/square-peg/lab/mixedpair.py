#!/usr/bin/env python3
"""Proof draft A122 / L145. Squares on two nested polygons."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product
import json
from math import lcm
from pathlib import Path
import sys

from bridge import _avoid, _defect, _first
from components import _polygon
from endpoint import direct_winding, intersects, point
from itinerary import Irregular, _at, _corners
from orders import _det_sign
from route import _bad
from search import _candidates, _cube_vertices, _reduce, _segments, _solution
from sight import _loc
from suffix import _hits


def _input(data):
    if not isinstance(data, dict):
        raise ValueError("expected an object")
    raw = [_polygon(dict(polygon=data.get(k)), None) for k in ("outer", "inner")]
    if any(ori != "ccw" for _, _, ori in raw):
        raise ValueError("both polygons must be counterclockwise")
    scale = lcm(*(s for _, s, _ in raw))
    outer, inner = [[(x*(scale//s), y*(scale//s)) for x, y in path] for path, s, _ in raw]
    if any(intersects(*a, *b) for a, b in product(pairwise(outer), pairwise(inner))) \
            or _loc(outer, inner[0]) != 1:
        raise ValueError("outer must strictly enclose inner")
    cuts = point(data.get("side_cuts", ["1/2", "1/2"]))
    if not all(0 < t < 1 for t in cuts):
        raise ValueError("both cuts must be strictly between zero and one")
    reference = None
    if "reference" in data:
        reference = tuple(v*scale for v in point(data["reference"]))
        if _loc(inner, reference) != 1:
            raise ValueError("reference must be strictly inside inner")
    return outer, inner, cuts, reference


def _winding(first, second, cut):
    """The signs give a path homotopic to the two signed distances."""
    first, second = [[tuple(map(F, p)) for p in path] for path in (first, second)]
    n, m = len(first)-1, len(second)-1
    gap = n*cut
    knots = sorted({F(i) for i in range(n+1)} | {(i-gap) % n for i in range(n)})
    times = set(knots)
    for pair in pairwise(knots):
        for k in (3, 2):
            targets = [_corners(first, t, gap)[k] for t in pair]
            for lo, hi in _hits(second+second[1:2], pair, targets, [0, 0], [m, m]):
                times.update((lo[0], hi[0]))
    path = []
    for t in sorted(times):
        _, _, c, d = _corners(first, t, gap)
        z = _loc(second, d), _loc(second, c)
        if z == (0, 0):
            raise Irregular("square on a gap cut")
        path.append(z)
    return direct_winding(path, (0, 0))


def _contribution(matrix, root):
    """One full-rank cell in a common infinitesimal target perturbation."""
    sign = _det_sign(matrix)
    walls = [i for i, x in enumerate(root) if x in (0, 1)]
    if not walls:
        return sign
    # The formal target is (1,t,t^2,t^3) with t positive infinitesimal.
    # The first nonzero inverse entry determines the sign in each row.
    for i in walls:
        for j in range(4):
            reduced, pivots = _reduce([r+[int(k == j)] for k, r in enumerate(matrix)])
            if len(pivots) != 4:
                raise ArithmeticError("singular corner system")
            direction = reduced[i][4]*reduced[i][i]
            if direction:
                if (direction > 0) != (root[i] == 0):
                    return 0
                break
        else:
            raise ArithmeticError("zero row of an inverse")
    return sign


def _labels(p, q, times):
    a, b = [(x % 1)*(len(p)-1) for x in times[:2]]
    c, d = [_at(q, x*(len(q)-1)) for x in times[2:]]
    # A119 in order A,B,C,D, reversing the start/end rays at B.
    return (_defect(p, a, b, None, d), _defect(p, a, b, None, c),
            -_defect(p, b, a, None, c),
            _defect(p, b, a, None, d)-_defect(p, b, a, None, c))


def _cells(outer, inner, cuts, kind):
    # Complex-linear residuals of search.py use X,W,Y,Z in geometric order.
    if kind == "diagonal":
        paths, pairs = (outer, inner)*2, ((0, 2), (1, 3))
    elif kind == "side":
        paths, pairs = (outer, outer, inner, inner), ((0, 1), (2, 3))
    else:
        first, second = (outer, inner) if kind == "outer_three" else (inner, outer)
        paths, pairs = (first, first, first, second), ((0, 1), (0, 2))
    groups = [_segments(p, k) for p, k in zip(paths, "XWYZ")]
    for cell in _candidates(groups, Counter()):
        matrix = [list(line) for line in zip(*(s[2] for s in cell))]
        reduced, pivots = _reduce([r+[-sum(s[1][j] for s in cell)] for j, r in enumerate(matrix)])
        if reduced is None:
            continue
        if len(pivots) == 4:
            root = _solution(reduced)
            if root is None:
                continue
            vertices = [root]
            signed = _contribution(matrix, root)
        else:
            vertices = sorted(set(_cube_vertices(reduced, len(pivots))))
            if not vertices:
                continue
            signed = 0
        times = [tuple((s[0]+v)/(len(path)-1) for s, v, path in zip(cell, pt, paths))
                 for pt in vertices]
        bits = []
        for (i, j), cut in zip(pairs, cuts):
            gaps = [(p[j]-p[i]) % 1 for p in times]
            # A coincidence in either pair would collapse all four vertices,
            # impossible in a closed cell because the polygons are disjoint.
            if min(gaps) <= cut <= max(gaps):
                raise Irregular("square on a gap cut")
            bits.append(int(min(gaps) > cut))
        row = dict(edges=[s[0] for s in cell], sector=tuple(bits), degree=signed,
                   vertices=times, transverse=len(pivots) == 4 and
                   all(0 < v < 1 for v in vertices[0]))
        if kind == "outer_three":
            a, b, c = [(u % 1)*(len(outer)-1) for u in times[0][:3]]
            d = _at(inner, times[0][3]*(len(inner)-1))
            row["bad_A"] = _bad(outer, a, b, c, d)
            row["bad_B"] = _bad(outer, b, a, c, d)
        if kind == "side":
            row["labels"] = _labels(outer, inner, times[0])
        yield row


def _exterior(poly, reference, base, start, end, other):
    """Lift on the closed exterior. The straight return tests two windings."""
    if end is None:
        first = _first(poly, other, _at(poly, start))
        path = _avoid(poly, base, start, first)+[other]
    else:
        path = _avoid(poly, base, start, end)
    if intersects(reference, reference, path[0], path[-1]):
        raise Irregular("antipodal directions at the reference")
    return direct_winding(path, _at(poly, base))-direct_winding(path, reference)


def _split(outer, inner, reference, cells, kind):
    if any(len(v["vertices"]) > 1 for v in cells):
        raise Irregular("exterior refinement skipped for a family")
    table = [[0, 0], [0, 0]]
    for row in cells:
        ts = row["vertices"][0]
        a, b, c, d = [(u % 1)*(len(inner)-1) for u in ts]
        if kind == "side":
            i, j = row["sector"]
            if i != j:
                continue
            z = _at(outer, ts[0]*(len(outer)-1))
            star = _exterior(inner, reference, c, d, None, z)
            j = (row["labels"][1]+star) % 2
        else:
            z = _at(outer, ts[3]*(len(outer)-1))
            i = _exterior(inner, reference, a, b, None, z) % 2
            j = _exterior(inner, reference, b, c, a, None) % 2
        row["exterior_bin"] = (i, j)
        table[i][j] += row["degree"]
    return table



def _table(outer, inner, cuts, kind, details, reference):
    try:
        if kind == "side":
            wo, wi = _winding(outer, inner, cuts[0]), _winding(inner, outer, cuts[1])
        cells = list(_cells(outer, inner, cuts, kind))
    except Irregular as err:
        return dict(certified=False, cuts=cuts, reason=str(err))
    degrees = [[0, 0], [0, 0]]
    for row in cells:
        i, j = row["sector"]
        degrees[i][j] += row["degree"]
    regular = all(v["transverse"] for v in cells)
    out = dict(certified=True, cuts=cuts, degrees=degrees, regular=regular,
               occupied=sorted({r["sector"] for r in cells}),
               families=any(len(r["vertices"]) > 1 for r in cells))
    if kind == "diagonal":
        k = degrees[0][0]
        if degrees != [[k, -k], [-k, k]]:
            raise ArithmeticError("diagonal symmetry failed")
    elif kind == "side":
        if [sum(r) for r in degrees] != [-wo, wo] or \
                [sum(r) for r in zip(*degrees)] != [-wi, wi]:
            raise ArithmeticError("opposite side windings disagree with four-clock degrees")
        both = sum(v["degree"] for v in cells if v["sector"][0] and not any(v["labels"]))
        out.update(windings=(wo, wi), comparison=True, long_outer_good=both,
                   long_outer_other=wo-both)
    else:
        if sum(map(sum, degrees)):
            raise ArithmeticError("nonzero degree on the full torus")
        out.update(short_AB=sum(degrees[0]), long_AB=sum(degrees[1]))
        if kind == "outer_three":
            good = sum(v["degree"] for v in cells
                       if v["sector"][0] and not v["bad_A"] and not v["bad_B"])
            bad = sum(v["degree"] for v in cells if v["sector"][1] and v["bad_B"])
            out.update(long_AB_good=good, long_AC_bad=bad)
    if reference is not None and kind in ("side", "inner_three"):
        try:
            table = _split(outer, inner, reference, cells, kind)
            out["exterior"] = dict(certified=True, degrees=table)
        except Irregular as err:
            for row in cells:
                row.pop("exterior_bin", None)
            out["exterior"] = dict(certified=False, reason=str(err))
    if regular:
        out["geometric_squares"] = len(cells)//(2 if kind == "diagonal" else 1)
    if details:
        out["cells"] = cells
    return out


def check(data, details=False):
    outer, inner, cuts, reference = _input(data)
    tables = {kind: _table(outer, inner, cuts if kind == "side" else (F(1, 2),)*2, kind, details, reference)
              for kind in ("side", "diagonal", "outer_three", "inner_three")}
    return dict(status="Proof draft", test="A122", lemma="L145", **tables,
                scope="One nested pair. The limiting parity assertions are conditional.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="outer, inner and optional reference and side_cuts in JSON, or - for stdin")
    parser.add_argument("--details", action="store_true", help="include all nonempty edge cells")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F), args.details)
    except (ValueError, OSError) as err:
        parser.error(str(err))
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
