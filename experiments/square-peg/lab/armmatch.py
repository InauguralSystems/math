#!/usr/bin/env python3
"""Proof draft A107 / L130. Exact rectangle tests along a path of clock pairs."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from components import _polygon
from endpoint import cross, dot, point, sub
from halfturn import _sign, _value
from search import _number
from shapearcs import _samples
from shortside import _sector, _squares


def _cut(spec, m, n):
    """Clocks count edges. Read both arms outwards."""
    if not isinstance(spec, dict) or len(spec) != 1:
        raise ValueError("each cut needs exactly one of out, in or path")
    if "out" in spec or "in" in spec:
        outgoing = "out" in spec
        x = _number(spec["out" if outgoing else "in"])
        if not 0 < x < (m if outgoing else n):
            raise ValueError("a fixed clock must be strictly interior to its arm")
        return [(x, F(0)), (x, F(n))] if outgoing else [(F(0), x), (F(m), x)]
    raw = spec.get("path")
    if not isinstance(raw, list) or len(raw) < 2:
        raise ValueError("path needs at least two clock pairs")
    path = [point(p) for p in raw]
    if path[0][0] != 0 or path[-1][1] != 0:
        raise ValueError("start on the left and finish on the bottom")
    if any(not (0 <= x <= m and 0 <= y <= n) or (x, y) in ((0, 0), (m, n))
           for x, y in path):
        raise ValueError("stay in the clock box and avoid both diagonal corners")
    return path


def _mix(a, b, t):
    return tuple(u+t*(v-u) for u, v in zip(a, b))


def _pieces(path):
    for a, b in pairwise(path):
        stops = {F(0), F(1)}
        for x, y in zip(a, b):
            if x != y:
                for j in range(int(min(x, y))+1, int(max(x, y))+1):
                    stops.add(F(j-x, y-x))
        for l, r in pairwise(sorted(stops)):
            yield _mix(a, b, l), _mix(a, b, r)


def _position(arm, t):
    k = min(int(t), len(arm)-2)
    return _mix(arm[k], arm[k+1], t-k)


def _rows(arms, clocks, indices):
    """Rows a + b*s, two equalities followed by weak or strict inequalities."""
    x, y = (_position(arm, t) for arm, t in zip(arms, clocks))
    dx, dy = sub(y, x)
    v = -dy, dx
    eq, tests = [], [(-1, 1, True)]
    for arm, t, j, w in zip(arms, clocks, indices, (x, y)):
        d, u = sub(arm[j+1], arm[j]), sub(w, arm[j])
        eq.append((cross(u, d), cross(v, d), False))
        a, b, norm = dot(u, d), dot(v, d), dot(d, d)
        tests.extend([(a, b, False), (norm-a, -b, False), ((t-j)*norm-a, -b, True)])
    return eq + tests


def _minor(row, other):
    """Coefficients of a*d-b*c for two affine rows (a,b) and (c,d)."""
    (a, u), (b, v), _ = row
    (c, w), (d, z), _ = other
    return a*d-b*c, a*z+u*d-b*w-v*c, u*z-v*w


def _interpolate(rows, end):
    return [((a, c-a), (b, d-b), strict)
            for (a, b, strict), (c, d, _) in zip(rows, end)]


def _solve(rows, t):
    """Intersect half-lines in s over Q(sqrt(r))."""
    r = t[2]

    def compare(a, b):
        return _sign(*sub(a, b), r)

    def ratio(a, b):
        # -a/b. The sampler returns r=0 or a positive rational nonsquare.
        c, d = b
        if not r:
            return F(-a[0], c), F(0)
        den = c*c-r*d*d
        return F(r*a[1]*d-a[0]*c, den), F(a[0]*d-a[1]*c, den)

    low, high = [], []
    for k, (p, q, strict) in enumerate(rows):
        a, b = (_value((*v, 0), t) for v in (p, q))
        sign = _sign(*b, r)
        if not sign:
            test = _sign(*a, r)
            if (test != 0 if k < 2 else test < int(strict)):
                return None
        else:
            root = ratio(a, b)
            if sign > 0 or k < 2:
                low.append((root, strict))
            if sign < 0 or k < 2:
                high.append((root, strict))
    # s>1 supplies a lower bound. A nonzero translation along bounded edges
    # supplies an upper bound whenever the equations are feasible.
    lo, hi = low[0][0], high[0][0]
    for u, _ in low:
        if compare(u, lo) > 0:
            lo = u
    for v, _ in high:
        if compare(v, hi) < 0:
            hi = v
    cmp = compare(lo, hi)
    if cmp > 0 or (not cmp and any(strict and not compare(x, lo) for x, strict in low+high)):
        return None
    return (*_mix(lo, hi, F(1, 2)), r)


def _hit(arms, path):
    count = 0
    for left, right in _pieces(path):
        if any(max(x, y) == 0 for x, y in zip(left, right)):
            continue
        m, n = (min(len(arm)-1, int(max(x, y))+1)
                for arm, x, y in zip(arms, left, right))
        for i in range(m):
            for j in range(n):
                count += 1
                edges = (i, j)
                rows = _interpolate(_rows(arms, left, edges), _rows(arms, right, edges))
                eq = _minor(rows[0], rows[1])
                controls = set()
                if not any(eq):
                    # Collinearity equations may be dependent on an entire piece.
                    controls.update((*p, 0) for row in rows for p in row[:2])
                    controls.update(_minor(row, other) for k, row in enumerate(rows)
                                    for other in rows[:k])
                for t in _samples(eq, sorted(controls)):
                    s = _solve(rows, t)
                    if s is not None:
                        return count, dict(piece=[left, right], t=t, s=s, earlier_edges=edges)
    return count, None


def _support(arms, ring, tip):
    """A106 or the sufficient tip exclusion in A107 §4."""
    sector = _sector(ring, tip, None, True)
    if sector["valid"]:
        return dict(method="sector", verified=True, sector=sector)
    axis = sub(arms[0][-1], arms[0][0])
    if any(dot(p, axis) <= 0 or dot(p, axis) >= dot(axis, axis)
           for p in ring if p != (0, 0) and p != axis):
        return dict(method="strip", verified=False, sector=sector)

    def minimum(a, b):
        v = sub(b, a)
        t = min(1, max(0, F(-dot(a, v), dot(v, v))))
        w = _mix(a, b, t)
        return dot(w, w)

    limit = max(dot(v, v) for v in ring)

    def exclude(edge1, edge2, depth):
        products = [dot(v, w) for v in edge1 for w in edge2
                    if v != (0, 0) and w != (0, 0)]
        if min(products) > 0 or max(products) < 0:
            return True
        if minimum(*edge1)+minimum(*edge2) > limit:
            return True
        if not depth:
            return False
        mid = _mix(*edge1, F(1, 2))
        return all(exclude(edge2, e, depth-1) for e in ((edge1[0], mid), (mid, edge1[1])))

    u, v = [[sub(w, arm[0]) for w in arm] for arm in arms]
    ok = all(exclude(x, y, 10) for x in pairwise(u) for y in pairwise(v))
    return dict(method="tip_exclusion", verified=ok, sector=sector)


def check(data, squares=False):
    poly, scale, orientation = _polygon(data, None)
    n = len(poly)-1
    tips, cuts = data.get("tips"), data.get("cuts")
    if (not isinstance(tips, list) or len(tips) != 2 or tips[0] == tips[1]
            or any(type(k) is not int or not 0 <= k < n for k in tips)):
        raise ValueError("give two distinct tip vertex indices in [0,n)")
    if not isinstance(cuts, list) or len(cuts) != 2:
        raise ValueError("give one cut for each tip")
    step = 1 if orientation == "ccw" else -1
    order = [(tips[0]+step*i) % n for i in range(n)]
    q = order.index(tips[1])
    poly = [poly[i] for i in order+[tips[0]]]
    tests = []
    for k, spec in zip((0, q), cuts):
        arms = (poly[:q+1], poly[q:][::-1]) if not k else (poly[q:], poly[:q+1][::-1])
        path = _cut(spec, *(len(a)-1 for a in arms))
        support = _support(arms, [sub(x, poly[k]) for x in poly], k)
        count, witness = _hit(arms, path)
        tests.append(dict(vertex=k, support=support, path=path, cases=count,
                          excluded=witness is None, rectangle=witness))
    verified = all(t["support"]["verified"] and t["excluded"] for t in tests)
    report = dict(status="Proof draft", test="A107", lemma="L130", orientation=orientation,
                  vertex_order=order, normalized_tips=[0, q], tests=tests, verified=verified)
    if squares:
        report["squares"] = _squares(poly, scale, q, (F(0), F(0)), True)
        if verified and not report["squares"]["order_exists"]:
            raise ArithmeticError("matching test and square search disagree")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon, tips and cuts in JSON, or -")
    parser.add_argument("--squares", action="store_true", help="also search for squares")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as src:
                data = json.load(src, parse_float=F)
        report = check(data, args.squares)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, default=str, indent=2))
    return 0 if report["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
