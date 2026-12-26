#!/usr/bin/env python3
"""Exact coverage of a centered four-dimensional defect box by polygon cells."""
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import pairwise, product
import json
from math import lcm
from pathlib import Path

from components import _polygon
from itinerary import _at
from search import _cube_vertices, _reduce, _term


def _number(value):
    if isinstance(value, bool) or not isinstance(value, (int, str, F)):
        raise ValueError("use integers or rational strings")
    try:
        return F(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError("invalid rational input") from error


def _segments(poly, arc):
    """One polygon edge per segment. A wrapping arc uses an increasing lift."""
    n = len(poly)-1
    if not isinstance(arc, list) or len(arc) != 2:
        raise ValueError("give each arc by its two clocks")
    a, b = map(_number, arc)
    if not (b-a) % n:
        raise ValueError("arc endpoints must be distinct modulo one lap")
    a %= n
    b = a+(b-a) % n
    cuts = [a]+[F(i) for i in range(int(a)+1, int(b)+1) if i < b]+[b]
    return [(s, t, _at(poly, s), _at(poly, t)) for s, t in pairwise(cuts)]


def _dot(a, b):
    return sum(x*y for x, y in zip(a, b))


@dataclass
class Cell:
    arc: int
    intervals: tuple
    origin: tuple
    matrix: tuple
    bounds: tuple
    inverse: tuple

    def intersects(self, center, radius):
        # Only a rejection test. Inconclusive boxes keep the cell.
        if any(y+radius < a or y-radius > b for y, (a,b) in zip(center, self.bounds)):
            return False
        for normal, lo, hi, size in self.inverse:
            y, r = _dot(normal, center), radius*size
            if y+r < lo or y-r > hi:
                return False
        return True

    def clearance(self, center):
        # The j-th parameter is (normal . e - lo)/(hi-lo). Minimize the
        # slack over the two facets using the dual of the infinity norm.
        if not self.inverse:
            return None
        distances = []
        for normal, lo, hi, size in self.inverse:
            y = _dot(normal, center)
            distances.append(F(min(y-lo, hi-y), size))
        return min(distances)

    def contains(self, point):
        if not self.intersects(point, 0):
            return False
        if self.inverse:
            return True
        # Never discard a singular image when checking a proposed witness.
        # Feasibility in the closed parameter cube is equivalent to existence
        # of a vertex of its bounded section by these affine equations.
        rows = [list(row)+[y-o] for row, y, o in zip(self.matrix, point, self.origin)]
        reduced, pivots = _reduce(rows)
        return (reduced is not None and
                next(_cube_vertices(reduced, len(pivots)), None) is not None)

    def certificate(self, center, radius, scale):
        out = _box(center, radius, scale)
        # Affine clocks in the original defect coordinates, in order P,Q,R,S.
        clocks = []
        for (start, stop), (normal, lo, hi, _) in zip(self.intervals, self.inverse):
            factor = (stop-start)/(hi-lo)
            clocks.append(dict(interval=[start, stop], intercept=start-factor*lo,
                               slopes=[factor*scale*x for x in normal]))
        return dict(out, arc=self.arc, clocks=clocks)


def _cell(arc, intervals, terms):
    """Build the integer map y=origin+matrix*u for 0<=u_j<=1."""
    starts, columns = zip(*terms)
    origin = tuple(map(sum, zip(*starts)))
    matrix = tuple(zip(*columns))
    bounds = tuple((o+sum(min(0, x) for x in row), o+sum(max(0, x) for x in row))
                   for o, row in zip(origin, matrix))
    reduced, pivots = _reduce([list(row)+[int(j == k) for k in range(4)]
                               for j, row in enumerate(matrix)])
    inverse = []
    if len(pivots) == 4:
        for i, row in enumerate(reduced):
            normal = tuple(x if row[i] > 0 else -x for x in row[4:])
            lo = _dot(normal, origin)
            inverse.append((normal, lo, lo+abs(row[i]), sum(map(abs, normal))))
    return Cell(arc, intervals, origin, matrix, bounds, tuple(inverse))


def _cells(arcs, scale):
    def term(name, point):
        # With X=P, W=Q, Y=R, Z=S, search._term returns twice the
        # requested output in reversed pair order.
        a, b, c, d = _term(name, tuple(int(x*scale) for x in point))
        return c, d, a, b

    for arc, segments in enumerate(arcs):
        groups = []
        for name in "XWYZ":
            options = []
            for start, stop, p, q in segments:
                a, b = term(name, p), term(name, q)
                options.append(((start, stop), (a, tuple(y-x for x, y in zip(a, b)))))
            groups.append(options)
        for chosen in product(*groups):
            intervals, terms = zip(*chosen)
            yield _cell(arc, intervals, terms)


def _box(center, radius, scale):
    return dict(center=[F(x, scale) for x in center], radius=F(radius, scale))


def check(data, details=False):
    raw, scale, _ = _polygon(data, None)
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    allowed = data.get("arcs")
    if not isinstance(allowed, list) or not allowed:
        raise ValueError("supply a nonempty list of allowed arcs")
    arcs = [_segments(poly, arc) for arc in allowed]
    radius = _number(data.get("radius"))
    if radius <= 0:
        raise ValueError("use a positive box radius")
    depth = data.get("depth", 1)
    if type(depth) is not int or depth < 0:
        raise ValueError("depth must be a nonnegative integer")

    # Keep every dyadic test point integral in scaled defect coordinates.
    scale = lcm(radius.denominator, *(x.denominator for arc in arcs for segment in arc
                                     for p in segment[2:] for x in p)) * 2**depth
    cells = list(_cells(arcs, scale))
    scale *= 2
    r = int(radius*scale)
    zero = (0,)*4
    signs = list(product((-1, 1), repeat=4))
    todo = [(zero, r, depth, cells)]
    covered, unresolved, visited = [], [], set()
    witness = None
    while todo:
        center, rad, remaining, candidates = todo.pop()
        possible = [c for c in candidates if c.intersects(center, rad)]
        winner = next((c for c in possible if c.inverse and c.clearance(center) >= rad), None)
        if winner is not None:
            covered.append((winner, center, rad))
            continue

        # A rejection is valid only after testing all cells surviving the
        # ancestor boxes, including lower-dimensional images.
        def offset(signs, amount):
            return tuple(a+s*amount for a, s in zip(center, signs))

        for point in [offset(sign, rad) for sign in signs]+[center]:
            if point in visited:
                continue
            if not any(c.contains(point) for c in possible):
                witness = [F(x, scale) for x in point]
                break
            visited.add(point)
        if witness is not None:
            break
        if not remaining:
            unresolved.append((center, rad))
            continue
        half = rad//2
        todo.extend((offset(sign, half), half, remaining-1, possible) for sign in signs)

    decision = "uncovered" if witness is not None else "undecided" if unresolved else "covered"
    result = dict(status="Experimental", decision=decision, radius=radius, depth=depth,
                  cells=len(cells), singular=sum(not cell.inverse for cell in cells),
                  covered_boxes=len(covered), scope="Independent closed-arc clocks, coincidences allowed.")
    if witness is not None:
        result["witness"] = witness
    elif unresolved:
        result["unresolved_boxes"] = len(unresolved)
        result["unresolved_example"] = _box(*unresolved[0], scale)
    if details:
        result["certificate"] = [cell.certificate(center, rad, scale)
                                 for cell, center, rad in covered]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true", help="include affine clock certificates")
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(), parse_float=F), args.details)
        print(json.dumps(result, default=str, indent=2))
    except (ValueError, OSError, ArithmeticError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
