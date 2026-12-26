#!/usr/bin/env python3
"""Proof draft A69 / L92. Exact half-gap alignment in a polygonal chart."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from components import _polygon, _turn
from endpoint import direct_winding, cross, dot, sub


def _lerp(a, b, t):
    return tuple(x+(y-x)*t for x, y in zip(a, b))


def _at(points, t):
    i = int(t//1)
    n = len(points)
    return _lerp(points[i % n], points[(i+1) % n], t-i)


def _targets(poly, t):
    a = _at(poly, t)
    b = _at(poly, t+len(poly)//2)
    x, y = sub(b, a)
    return (a[0]-y, a[1]+x), (b[0]-y, b[1]+x)


def _indices(poly, t):
    u = t+len(poly)//2
    arc = [_at(poly, t)]
    arc += [poly[i % len(poly)] for i in range(int(t)+1, int(u)+1) if i < u]
    arc += [_at(poly, u)]
    return tuple(direct_winding(arc, z) for z in _targets(poly, t))


def _inside(z, a, b, c):
    return min(_turn(a, b, z), _turn(b, c, z), _turn(c, a, z)) >= 0


def _triangles(poly):
    """Remove strictly convex ears with no other vertex in the closed ear."""
    indices = list(range(len(poly)))
    out = []
    while len(indices) > 3:
        for k, j in enumerate(indices):
            tri = indices[k-1], j, indices[(k+1) % len(indices)]
            a, b, c = (poly[i] for i in tri)
            if _turn(a, b, c) > 0 and not any(
                    _inside(poly[i], a, b, c) for i in indices if i not in tri):
                out.append(tri)
                indices.pop(k)
                break
        else:
            raise ArithmeticError("no nondegenerate ear")
    return out+[tuple(indices)]


def _body(n):
    """Rational points on the unit circle, in antipodal pairs."""
    m = n//2
    arc = []
    for j in range(m):
        x, y = m-j, j
        arc.append((F(x*x-y*y, x*x+y*y), F(2*x*y, x*x+y*y)))
    return arc + [(-x, -y) for x, y in arc]


class Chart:
    def __init__(self, poly):
        self.poly = poly
        self.triangles = _triangles(poly)
        self.body = _body(len(poly))
        self.sides = list(pairwise(self.body+self.body[:1]))
        self.diagonals = {(i, j) for tri in self.triangles
                          for i, j in pairwise(tri+tri[:1])}

    def gauge(self, z):
        return max(cross(sub(a, b), z)/cross(a, b) for a, b in self.sides)

    def image(self, z):
        for tri in self.triangles:
            a, b, c = (self.poly[i] for i in tri)
            if _inside(z, a, b, c):
                weights = _turn(b, c, z), _turn(c, a, z), _turn(a, b, z)
                total = sum(weights)
                return tuple(sum(w*self.body[i][k] for w, i in zip(weights, tri))/total
                             for k in (0, 1))
        return None

    def cuts(self, start, end):
        """Partition a segment where both the chart and gauge are affine."""
        cuts = {F(0), F(1)}
        for i, j in self.diagonals:
            a, b = self.poly[i], self.poly[j]
            x, y = _turn(a, b, start), _turn(a, b, end)
            if x*y < 0:
                t = x/(x-y)
                z = _lerp(start, end, t)
                if dot(sub(z, a), sub(z, b)) <= 0:
                    cuts.add(t)
        # Collinear overlaps need no cuts except at vertex transitions,
        # also hit by a nonparallel incident triangle side.
        for lo, hi in pairwise(sorted(cuts)):
            if self.image(_lerp(start, end, (lo+hi)/2)) is None:
                continue
            a = self.image(_lerp(start, end, lo))
            b = self.image(_lerp(start, end, hi))
            for v in self.body:
                x, y = cross(v, a), cross(v, b)
                if x*y < 0:
                    cuts.add(lo+(hi-lo)*x/(x-y))
        return cuts


# Rational polynomials with coefficients ordered by increasing powers.
def _trim(p):
    p = list(p)
    while p and not p[-1]:
        p.pop()
    return p


def _value(p, x):
    v = F(0)
    for a in reversed(p):
        v = x*v+a
    return v


def _derivative(p):
    return [i*p[i] for i in range(1, len(p))]


def _sturm(p):
    if len(p) < 2:
        return [p]
    seq = [p, _derivative(p)]
    while True:
        a, b = seq[-2:]
        r = a[:]
        while len(r) >= len(b):
            q = F(r[-1], b[-1])
            for i in range(1, len(b)+1):
                r[-i] -= q*b[-i]
            r = _trim(r)
        if not r:
            return seq
        seq.append([-x for x in r])


def _variations(seq, x, direction):
    signs = []
    for poly in seq:
        factor = 1
        while poly and _value(poly, x) == 0:
            poly = _derivative(poly)
            factor *= direction
        if poly:
            signs.append(factor*_value(poly, x) > 0)
    return sum(a != b for a, b in pairwise(signs))


def _count(seq, lo, hi):
    """Distinct real roots in the open interval, including repeated roots."""
    return _variations(seq, lo, 1)-_variations(seq, hi, -1)


def _aligned(f, g, lo, hi):
    """f=0, g>0 on the open cell. Cross and dot never vanish together here."""
    if not f:
        if _value(g, (lo+hi)/2) > 0:
            yield {"open_interval": [lo, hi], "kind": "all"}
        return
    if not g:
        return
    fs, gs = _sturm(f), _sturm(g)
    stack = [(lo, hi)]
    while stack:
        a, b = stack.pop()
        n = _count(fs, a, b)
        if n == 0:
            continue
        mid = (a+b)/2
        if not _value(f, mid):
            if _value(g, mid) > 0:
                yield {"time": mid, "kind": "point"}
        elif n == 1 and not _count(gs, a, b):
            if _value(g, mid) > 0:
                if len(f) == 2:
                    yield {"time": -f[0]/f[1], "kind": "point"}
                else:
                    yield {"open_interval": [a, b], "polynomial": f, "kind": "root"}
            continue
        stack.extend([(mid, b), (a, mid)])


def _affine(a, b, lo, hi):
    slope = (b-a)/(hi-lo)
    return a-slope*lo, slope


def _polynomials(left, right, lo, hi):
    """Cross and dot with g(B), after clearing the positive denominators."""
    def vector(k):
        return list(zip(*[_affine(a, b, lo, hi) for a, b in zip(left[k], right[k])]))

    b, d, c = (vector(k) for k in range(3))
    nd = _affine(1-left[3], 1-right[3], lo, hi)
    nc = _affine(1-left[4], 1-right[4], lo, hi)
    out = []
    for bilinear in (cross, dot):
        p = [F(0)]*4
        for i in range(2):
            for j in range(2):
                for k in range(2):
                    p[i+j+k] += nd[k]*bilinear(b[i], c[j])-nc[k]*bilinear(b[i], d[j])
        out.append(_trim(p))
    return out


def _values(chart, t):
    d, c = (chart.image(z) for z in _targets(chart.poly, t))
    if d is None or c is None:
        return None
    return (_at(chart.body, t+len(chart.poly)//2), d, c,
            chart.gauge(d), chart.gauge(c))


def _strict(values):
    return values is not None and max(values[3:]) < 1


def check(data):
    if not isinstance(data, dict) or set(data)-{"status", "polygon", "xy"}:
        raise ValueError("give a polygon and optional status")
    if data.get("status", "Proof draft") != "Proof draft":
        raise ValueError("status must be Proof draft")
    path, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("polygon must be counterclockwise")
    poly = [(F(x, scale), F(y, scale)) for x, y in path[:-1]]
    if len(poly) % 2:
        poly = [z for a, b in pairwise(poly+poly[:1]) for z in (a, _lerp(a, b, F(1, 2)))]
    n = len(poly)
    chart = Chart(poly)
    cuts = set()
    for i in range(n):
        for start, end in zip(_targets(poly, i), _targets(poly, i+1)):
            cuts.update(i+t for t in chart.cuts(start, end))
    times = sorted(cuts)
    knots = [_values(chart, t) for t in times]
    matches = []
    strict = 0
    for i, (lo, hi) in enumerate(pairwise(times)):
        at_lo = knots[i]
        if _strict(at_lo):
            b, d, c, nd, nc = at_lo
            v = tuple((1-nd)*x-(1-nc)*y for x, y in zip(c, d))
            if not cross(b, v) and dot(b, v) > 0:
                matches.append({"kind": "point", "time": lo/n,
                                "indices": _indices(poly, lo)})
        mid = (lo+hi)/2
        if not _strict(_values(chart, mid)):
            continue
        strict += 1
        f, g = _polynomials(at_lo, knots[i+1], lo/n, hi/n)
        for hit in _aligned(f, g, lo/n, hi/n):
            # The forward arc misses each target on this whole open cell,
            # and its closing chord misses both by the square identities.
            hit["indices"] = _indices(poly, mid)
            matches.append(hit)
    survivors = sum(m["indices"][0] == m["indices"][1] for m in matches)
    return {"test": "A69", "lemma": "L92", "proof": "Proof draft",
            "status": "inconclusive" if survivors else "certified",
            "chart_vertices": n, "triangles": chart.triangles,
            "body": chart.body, "strict_open_cells": strict,
            "alignments": matches, "equal_index_pieces": survivors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="counterclockwise polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))
    return int(result["status"] == "inconclusive")


if __name__ == "__main__":
    sys.exit(main())
