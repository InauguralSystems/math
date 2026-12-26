#!/usr/bin/env python3
"""Proof draft A153. Independent root counts for fixed-area and observer rectangles."""
import argparse
from fractions import Fraction as F
from itertools import combinations_with_replacement, pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import cross, direct_winding, dot, point, sub
from fourgood import _areas, _corrections
from itinerary import Irregular, _at
from rootcuts import X, cuts, gcd
from sight import _loc, _rot, _step


def _scale(c, v):
    return c*v[0], c*v[1]


def _cells(poly, wrap=False):
    """Eliminate the base clocks at reciprocal aspect X in four ordered edges."""
    n = len(poly)-1
    edges = [sub(b, a) for a, b in pairwise(poly)]
    for i in range(n):
        for j, k, l in combinations_with_replacement(range(i, i+n+int(wrap)), 3):
            if i == k or j == l or (l == i+n and (j == i or k == l)):
                continue  # No three rectangle vertices are collinear.
            ix = [t % n for t in (i, j, k, l)]
            v, s, q, r = [poly[t] for t in ix]
            dv, ds, dq, dr = [edges[t] for t in ix]
            # Target normals have right sides f,g and matrix with rows (a,b),(c,d).
            iv, ir = _rot(dv), _rot(dr)
            a = X*cross(ds, dv)+cross(ds, iv)
            b = -cross(ds, ir)
            c = cross(dq, iv)
            d = X*cross(dq, dr)-cross(dq, ir)
            f = X*cross(ds, sub(s, v))+cross(ds, _rot(sub(r, v)))
            g = X*cross(dq, sub(q, r))+cross(dq, _rot(sub(r, v)))
            den = a*d-b*c
            u, z = f*d-b*g, a*g-c*f
            common = gcd(gcd(den, u), z)
            if not common or (len(common) > 1 and next(cuts(common), None)):
                raise Irregular("consistent singular base equations")
            if not den:
                continue
            vnum, rnum = _step(_scale(den, v), dv, u), _step(_scale(den, r), dr, z)
            w = sub(rnum, vnum)
            if not any(w):
                continue
            shift = _rot(w)
            pts = (_scale(X, vnum), sub(_scale(X, vnum), shift),
                   sub(_scale(X, rnum), shift), _scale(X, rnum))

            def line_coord(num, start, edge):
                dim = 0 if edge[0] else 1
                return (num[dim]-X*den*start[dim])/edge[dim]

            clocks = (X*u, line_coord(pts[1], s, ds), line_coord(pts[2], q, dq), X*z)
            yield (i, j, k, l), pts, clocks, den, vnum, rnum


def _winding(path, pole, sign):
    # Common nonzero scale, even when negative, preserves winding.
    vectors = [sub(p, pole) for p in path]
    sides = [sign(u[0]) > 0 for u in vectors]
    total = 0
    for i, (u, v) in enumerate(pairwise(vectors+vectors[:1])):
        j = (i+1) % len(vectors)
        if sides[i] != sides[j]:
            orient = sign(cross(u, v))
            if not orient and sign(dot(u, v)) <= 0:
                raise Irregular("winding path crosses its pole")
            if not sides[i] and orient > 0:
                total += 1
            elif sides[i] and orient < 0:
                total -= 1
    return total


def _good(poly, ids, pts, scale, sign, *, reverse_step=False):
    n = len(poly)-1
    for i, (a, b) in enumerate(pairwise(ids+(ids[0]+n,))):
        path = [pts[i]]+[_scale(scale, poly[t % n]) for t in range(a+1, b+1)]
        path.append(pts[(i+1) % 4])
        for j in ((i+2) % 4, (i+3) % 4):
            expected = int(reverse_step and i == 1)  # L201, S to Q about V and R
            if _winding(path, pts[j], sign) != expected:
                return False
    return True


def _hits(poly, cells, observer=None, area=None, angle=None, classify=None):
    n = len(poly)-1
    for ids, pts, clocks, den, v, r in cells:
        w = sub(r, v)
        if observer is None:
            equation = dot(w, w)-X*area*den*den
        else:
            o = _scale(den, observer)
            first, second = sub(v, o), sub(r, o)
            # Phase from R to V, in coordinates relative to the requested ray.
            ray = (-1, 0) if angle is None else angle
            phase = dot(second, first), cross(second, first)
            equation = cross(ray, phase)
        if not equation:
            raise Irregular("incident along a full cell")
        for cut in cuts(equation):
            sign = cut.sign
            sd = sign(den)
            if not sd or sign(dot(w, w)) <= 0:
                continue
            if observer is not None and sign(dot(ray, phase)) <= 0:
                continue
            scale = X*den
            if observer is None:
                gap = (ids[3]-ids[0]-F(n, 2))*scale+clocks[3]-clocks[0]
                if sd*sign(gap) >= 0:
                    continue
            if any(sign(z)*sd < 0 or sign(scale-z)*sd < 0 for z in clocks):
                continue
            if any(ids[j] == ids[j+1] and sign(clocks[j+1]-clocks[j])*sd <= 0
                   for j in range(3)):
                continue
            if ids[-1] == ids[0]+n and sd*sign(clocks[3]-clocks[0]) >= 0:
                continue
            if any(not sign(z) or not sign(scale-z) for z in clocks):
                raise Irregular("rectangle at a vertex")
            if not _good(poly, ids, pts, scale, sign):
                continue
            orientation = sd*sign(equation.derivative())
            if not orientation:
                raise Irregular("multiple selected root")
            if observer is None:
                orientation = -orientation
            extra = {} if classify is None else classify(ids, pts, scale, sign)
            while cut.lo == 0 or cut.hi == 1 or cut.hi-cut.lo > F(1, 10000):
                cut.refine()
            yield dict(edges=[i % n for i in ids], sign=orientation, **extra,
                       reciprocal_aspect=dict(coefficients=list(equation),
                                              interval=(cut.lo, cut.hi)))


def _weights(poly, orbits, observer):
    n = len(poly)-1
    total = inside = 0
    for orbit in orbits:
        times = orbit["times"]
        square = [_at(poly, t) for t in times]
        loc = _loc(square+square[:1], observer)
        if loc == 0:
            raise Irregular("observer on a square side")
        inside += int(loc > 0)
        weights = []
        for k, label in enumerate(orbit["labels"]):
            a, b = times[k-1], times[k]
            if b < a:
                b += n
            arc = [square[k-1]]+[poly[t % n] for t in range(int(a)+1, int(b)+1)]
            weight = direct_winding(arc+[square[k]], observer)
            total += weight*label["sign"]
            weights.append(weight)
        if sum(weights) != 1-int(loc > 0):
            raise ArithmeticError("arc winding sum failed")
    return total, inside


def check(data, details=False):
    raw, size, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a positive polygon")
    poly = [tuple(F(x, size) for x in p) for p in raw]
    observers = data.get("observers")
    if not isinstance(observers, list) or not observers:
        raise ValueError("supply nonempty observers")
    observers = [point(p) for p in observers]
    if any(_loc(poly, o) != 1 for o in observers):
        raise ValueError("observers must be strictly interior")
    orbits = _corrections(data, poly)
    bound, areas = _areas(data, poly, orbits)
    cells = list(_cells(poly))
    rows = []
    for observer in observers:
        predicted, inside = _weights(poly, orbits, observer)
        hits = list(_hits(poly, cells, observer=observer))
        direct = sum(h["sign"] for h in hits)
        if predicted != direct or (inside+direct) % 2 != 1:
            raise ArithmeticError(f"observer comparison failed at {observer}: {predicted}, {direct}")
        row = dict(observer=observer, containing=inside, winding_degree=predicted,
                   direct=direct, contacts=len(hits))
        if details:
            row["hits"] = hits
        rows.append(row)
    for row in areas:
        hits = list(_hits(poly, cells, area=row["area"]))
        direct = sum(h["sign"] for h in hits)
        if direct != row["predicted_degree"]:
            raise ArithmeticError(f"fixed-area comparison failed at {row['area']}: {direct}")
        row.update(direct=direct, contacts=len(hits))
        if details:
            row["hits"] = hits
    return dict(status="Proof draft", orbits=len(orbits), half_bound=bound,
                observers=rows, areas=areas)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (Irregular, ValueError, ArithmeticError, OSError) as exc:
        print(f"observerbase: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
