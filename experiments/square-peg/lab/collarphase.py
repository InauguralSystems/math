#!/usr/bin/env python3
"""Certify a left-to-right path avoiding phase-filtered missing square corners."""
import argparse
from bisect import bisect_left, bisect_right
from collections import deque
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path

from attachment import contribution
from components import _polygon
from defect import _gap_bounds
from directional import hull
from search import _cube_vertices, _number, _reduce
from squarephase import _prefix
from variation import lerp


def _slices(raw, scale, prefix):
    """Yield cycles of (x_W, y_W, f_X+f_Z-f_Y) for feasible edge triples."""
    terms = [[contribution(j, p) for p in raw] for j in range(3)]
    for edges in product(range(len(raw)-1), repeat=3):
        # J X - (I+J) Y + Z = 0. Fix a dummy fourth parameter.
        starts = [t[i] for t, i in zip(terms, edges)]
        ends = [t[i+1] for t, i in zip(terms, edges)]
        rows = [[b[k]-a[k] for a, b in zip(starts, ends)] + [0, -sum(a[k] for a in starts)]
                for k in range(2)]
        reduced, pivots = _reduce(rows + [[0, 0, 0, 1, 0]])
        if reduced is None:
            continue
        corners = sorted(set(_cube_vertices(reduced, len(pivots))))
        if not corners:
            continue
        # Rank one in the two real equations leaves a polygonal slice.
        # Order it in free clock coordinates, before any projection can fold it.
        singular = len(pivots) == 2
        if singular:
            free = [i for i in range(3) if i not in pivots]
            by_free = {tuple(t[i] for i in free): t for t in corners}
            corners = [by_free[p] for p in hull(by_free)[:-1]]
        vertices = []
        for ts in corners:
            points = [lerp(raw[i], raw[i+1], t) for i, t in zip(edges, ts)]
            x, y = ((a-b+c)/scale for a, b, c in zip(*points))
            g = sum(s*(prefix[i]+t*(prefix[i+1]-prefix[i]))
                    for i, t, s in zip(edges, ts, (1, -1, 1)))
            vertices.append((x, y, g))
        yield singular, vertices


def _clip(vertices, axis, lo, hi):
    """Clip a cyclic list against a closed strip, retaining lines and points."""
    for sign, limit in ((1, lo), (-1, hi)):
        out = []
        for p, q in pairwise(vertices+vertices[:1]):
            a, b = sign*(p[axis]-limit), sign*(q[axis]-limit)
            if a >= 0:
                out.append(p)
            if a*b < 0:
                out.append(lerp(p, q, a/(a-b)))
        vertices = out
    return vertices


def _strips(vertices, axis, cuts):
    values = [p[axis] for p in vertices]
    # Include both neighbors of every contact exactly on a grid line.
    start = max(0, bisect_left(cuts, min(values))-1)
    stop = min(len(cuts)-1, bisect_right(cuts, max(values)))
    for i in range(start, stop):
        clipped = _clip(vertices, axis, cuts[i], cuts[i+1])
        if clipped:
            yield i, clipped


def _phase_range(vertices, anchor):
    """Exact extrema of g-H on the clipped clock slice."""
    x0, y0, f0 = anchor

    def phase(p):
        x, y, g = p
        return g-f0-x0*(y-y0)/2+y*(x-x0)/2

    # On a two-dimensional slice every point lies on a line of constant
    # x, where the phase is affine. Extrema thus occur on the boundary.
    # On each edge the quadratic coefficient is dx*dy/2.
    values = list(map(phase, vertices))
    for p, q in pairwise(vertices+vertices[:1]):
        a = (q[0]-p[0])*(q[1]-p[1])/2
        if a:
            b = phase(q)-phase(p)-a
            t = -b/(2*a)
            if 0 < t < 1:
                values.append(phase(lerp(p, q, t)))
    return min(values), max(values)


def _route(nx, ny, blocked):
    todo = deque((0, j) for j in range(ny) if (0, j) not in blocked)
    previous = {p: None for p in todo}
    while todo:
        i, j = p = todo.popleft()
        if i == nx-1:
            path = []
            while p is not None:
                path.append(p)
                p = previous[p]
            return path[::-1]
        for q in ((i+1, j), (i, j+1), (i, j-1), (i-1, j)):
            if 0 <= q[0] < nx and 0 <= q[1] < ny and q not in previous and q not in blocked:
                previous[q] = p
                todo.append(q)
    return []


def _crosscut(route, xs, ys):
    centers = [((xs[i]+xs[i+1])/2, (ys[j]+ys[j+1])/2) for i, j in route]
    start, end = (xs[0], centers[0][1]), (xs[-1], centers[-1][1])
    path = [start]
    for p in centers+[end]:
        if len(path) >= 2 and any(path[-2][k] == path[-1][k] == p[k] for k in (0, 1)):
            path.pop()
        path.append(p)
    # lambda-dH = (x-x0)dy. Along each axis segment the accumulated
    # discrepancy is affine, so the maximum absolute value is at a vertex.
    discrepancy = maximum = F(0)
    for (x, y), (_, v) in pairwise(path):
        discrepancy += (x-xs[0])*(v-y)
        maximum = max(maximum, abs(discrepancy))
    return path, maximum


def _domain(data, grid):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [tuple(F(c, scale) for c in p) for p in raw]
    prefix = _prefix(poly)
    band = data.get("band")
    if not isinstance(band, list) or len(band) != 2 or any(
            not isinstance(v, list) or len(v) != 2 for v in band):
        raise ValueError("band must be [[x0,x1],[y0,y1]]")
    cuts = []
    for interval, n in zip(band, grid):
        lo, hi = map(_number, interval)
        if lo >= hi:
            raise ValueError("band endpoints must increase")
        cuts.append([lo+(hi-lo)*i/n for i in range(n+1)])
    xs, ys = cuts
    for a, b in pairwise(poly):
        if _clip(_clip([a, b], 0, xs[0], xs[-1]), 1, ys[0], ys[-1]):
            raise ValueError("closed band meets the trace")

    return raw, scale, prefix, xs, ys


def check(data, details=False):
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    f0, h = _number(data.get("f0")), _number(data.get("h"))
    if h <= 0:
        raise ValueError("h must be positive")
    grid = data.get("grid", [16, 16])
    if not isinstance(grid, list) or len(grid) != 2 or any(type(i) is not int or i < 1 for i in grid):
        raise ValueError("grid must give two positive integers")
    raw, scale, prefix, xs, ys = _domain(data, grid)
    area = prefix[-1]
    anchor = xs[0], ys[0], f0
    gaps = {}
    singular_hits = 0
    for singular, vertices in _slices(raw, scale, prefix):
        for i, column in _strips(vertices, 0, xs):
            for j, cell in _strips(column, 1, ys):
                lo, hi = _phase_range(cell, anchor)
                # The continuous phase fills this interval by convexity of
                # the clock slice. Equality at the threshold is obstructed.
                upper = _gap_bounds(lo, hi, area)[1]
                gaps[i, j] = max(gaps.get((i, j), F(0)), upper)
                singular_hits += int(singular)

    blocked = {p for p, upper in gaps.items() if upper >= h}
    route = _route(*grid, blocked)
    result = dict(status="Experimental", decision="clear" if route else "undecided",
                  area=area, f0=f0, h=h, grid=grid, raw_marked=len(gaps), marked=len(blocked),
                  singular_cell_hits=singular_hits, unfiltered_route=bool(_route(*grid, gaps)))
    if route:
        path, error = _crosscut(route, xs, ys)
        result.update(path=path, max_prefix_discrepancy=error,
                      path_gap_bound=max(gaps.get(p, F(0)) for p in route))
    if details:
        nx, ny = grid
        result.update(route=route, max_gap_by_row=[[gaps.get((i, j)) for i in range(nx)]
                                                    for j in range(ny)])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true", help="show route cells and gaps from bottom up")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text(), parse_float=F), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
