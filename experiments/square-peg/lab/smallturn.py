#!/usr/bin/env python3
"""Proof draft A118 / L141. Signed triangle counts and path crossings at fixed length."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, permutations, product
import json
from pathlib import Path
import sys

from bridge import _arc, _avoid, _defect, _first, _inward
from components import _polygon
from endpoint import cross, direct_winding, dot, intersects, point, sub
from itinerary import Irregular, _at
from prism import _join
from search import search
from sight import _line, _loc, _roots, _rot, _step, _target


def _crossings(path, x, r):
    """Oriented crossing count of path with x->r, excluding the two poles."""
    u = sub(r, x)
    total = 0
    for a, b in pairwise(path):
        if intersects(a, b, x, x) or intersects(a, b, r, r):
            raise ArithmeticError("path hits a pole")
        lo, hi = cross(u, sub(a, x)), cross(u, sub(b, x))
        if (lo > 0) == (hi > 0):
            continue
        at = _join(a, b, F(1)*lo/(lo-hi))
        if 0 < dot(sub(at, x), u) < dot(u, u):
            total += 1 if lo > 0 else -1
    return total


def _reading(poly, o, times, x, r):
    if intersects(x, r, o, o):
        raise Irregular("observer lies on the crossing segment")
    b, c, k = times
    # Aim at a boundary vertex whose ray from O misses X.
    target = next(v for v in poly if cross(sub(v, o), sub(x, o)))
    a = _first(poly, o, target)
    path = [o]+_avoid(poly, b, a, c)
    return (_crossings(path, x, r), direct_winding(_arc(poly, c, k), r),
            _defect(poly, b, c, k, None))


def _short_turn(poly, times, x, r):
    """Limit from the inside of the short clock arc closed by its chord."""
    b, y, h = times
    a = _first(poly, r, x)
    if a == b:
        return 0, 0
    size = len(poly)-1
    if 2*((a-b) % size) == size:
        return None, None  # No preferred short arc.
    arc = _arc(poly, b, a) if 2*((a-b) % size) < size else _arc(poly, a, b)[::-1]
    return tuple(direct_winding(arc, _inward(poly, v, (arc[0], arc[-1]))) for v in (y, h))


def _det(edges, z):
    """det D(-delta(X),delta(Y),delta(H)) in (X1,X2,theta), up to positive lengths."""
    a, b, c = map(_rot, edges)
    jz = _rot(z)
    return dot(b, jz)*cross(a, c) - dot(c, sub(jz, z))*cross(a, b)


def _triangles(poly, length, include_interior=False):
    """Regular fixed-side triangles with sign for (-delta(X),delta(Y),delta(H))."""
    edges = [sub(v, u) for u, v in pairwise(poly)]
    zero = (0, 0)
    for i, j, k in product(range(len(edges)), repeat=3):
        if i == j == k:
            continue
        vectors = edges[i], edges[j], edges[k]
        cols = (_target(edges[i], zero, "H"), _target(zero, edges[j], "H"), sub(zero, edges[k]))
        line = _line(cols, sub(poly[k], _target(poly[i], poly[j], "H")))
        if line is None:
            continue
        base, vel, lo, hi = line
        a = _step(poly[i], edges[i], base[0])
        b = _step(poly[j], edges[j], base[1])
        p = sub(b, a)
        v = sub(_step(zero, edges[j], vel[1]), _step(zero, edges[i], vel[0]))
        for s in _roots(dot(v, v), 2*dot(p, v), dot(p, p)-length*length):
            if not lo <= s <= hi:
                continue
            uvw = [a+s*b for a, b in zip(base, vel)]
            x, y, h = [_step(poly[q], e, t) for q, e, t in zip((i, j, k), vectors, uvw)]
            z = sub(y, x)
            if dot(z, z) != length*length or _target(x, y, "H") != h:
                raise ArithmeticError("failed triangle reconstruction")
            r = _target(x, y, "A")
            status = _loc(poly, r)
            if not status:
                raise Irregular("square at prescribed length")
            if status > 0 and not include_interior:
                continue
            if not all(0 < t < 1 for t in uvw):
                raise Irregular("vertex incidence")
            det = _det(vectors, z)
            if not det:
                raise Irregular("zero determinant")
            times = [q+t for q, t in zip((i, j, k), uvw)]
            yield times, (x, y, h, r), status, (1 if det > 0 else -1)


def _hits(poly, o, length):
    for times, (x, y, h, r), _, sign in _triangles(poly, length):
        if o is None:
            n = None
            label, c = direct_winding(_arc(poly, times[1], times[2]), r), _defect(poly, *times, None)
        else:
            n, label, c = _reading(poly, o, times, x, r)
        local, other = _short_turn(poly, times, x, r)
        if local is not None and other-local != label-c:
            raise ArithmeticError("short arc and angle labels disagree")
        yield dict(times=times, sign=sign, N=n, short=local, j=label, c=c,
                   X=x, Y=y, H=h, R=r)


def _clearance_squared(poly, o):
    def dist(a, b):
        v = sub(b, a)
        t = dot(sub(o, a), v)/dot(v, v)
        d = sub(o, _join(a, b, min(1, max(0, t))))
        return dot(d, d)
    return min(dist(a, b) for a, b in pairwise(poly))


def check(data, details=False):
    raw, scale, direction = _polygon(data, None)
    if direction != "ccw":
        raise ValueError("supply a counterclockwise polygon")
    poly = [tuple(F(z, scale) for z in p) for p in raw]
    o = point(data["observer"]) if "observer" in data else None
    length = point([data.get("length"), 0])[0]
    if length <= 0 or (o is not None and _loc(poly, o) != 1):
        raise ValueError("require positive length and a strictly interior observer")
    out = dict(status="Proof draft", test="A118", lemma="L141", length=length)
    if o is not None:
        d2 = _clearance_squared(poly, o)
        out.update(clearance_squared=d2, below_clearance=length*length < d2)
    try:
        hits = list(_hits(poly, o, length))
    except Irregular as ex:
        return dict(out, regular=False, reason=str(ex))
    out.update(regular=True, count=len(hits), signed=sum(h["sign"] for h in hits))

    def table(name):
        signed, support = Counter(), Counter()
        for h in hits:
            key = h[name], h["j"], h["c"]
            signed[key] += h["sign"]
            support[key] += 1
        rows = [dict(N=k[0], j=k[1], c=k[2], count=support[k], signed=signed[k])
                for k in sorted(support)]
        return rows, sum(k[0]*v for k, v in signed.items())

    if all(h["short"] is not None for h in hits):
        out["short_groups"], out["short_weighted"] = table("short")
    else:
        out["short_ambiguous"] = True
    if o is not None:
        groups, weighted = table("N")
        out.update(groups=groups, weighted=weighted)
        if length**2 < 4*d2 and weighted % 2 == 0:
            out["side_squared_lower_bound"] = min(length**2, 2*d2)
    out["scope"] = "Short arcs give the limiting reading. A finite-scale size bound uses radial calibration."
    if details:
        out.update(hits=hits)
    return out


def _between(poly, o, low, high):
    """Exact change of the radial tables on a regular band."""

    found = search(dict(polygon=poly[:-1]))
    if not found["finite_list_complete"]:
        raise Irregular("continuous family of polygon squares")
    total = Counter()
    number = 0
    for row in found["squares"]:
        if not low*low < F(row["side_squared"]) < high*high:
            continue
        if any(not 0 < F(s) < 1 for s in row["parameters"]):
            raise Irregular("intervening square at a vertex")
        number += 1
        times = [k+F(s) for k, s in zip(row["segments"], row["parameters"])]
        # The search lists a diagonal first. Restore counterclockwise order.
        times = [times[i] for i in (0, 3, 1, 2)]
        for _ in range(4):
            times = times[1:]+times[:1]
            x, y, h, r = times
            X, Y, H, R = [_at(poly, t) for t in times]
            if _target(X, Y, "H") != H or _target(X, Y, "A") != R:
                raise ArithmeticError("wrong square orientation")
            arc = _arc(poly, r, x)
            ky = direct_winding(arc, _inward(poly, y, (R, X)))
            label = (direct_winding(arc, o)-ky,
                     _defect(poly, r, y, h, None), _defect(poly, x, y, h, None))
            rows = []
            for t, a, b, s in zip(times, (0, 1, 1, 0), (0, 0, 1, 1), (-1, 1, 1, -1)):
                e = sub(poly[int(t)+1], poly[int(t)])
                nx, ny = (s*v for v in _rot(e))
                rows.append([nx, ny, a*nx+b*ny, -b*nx+a*ny])
            det = 0
            for p in permutations(range(4)):
                val = 1
                for i, col in enumerate(p):
                    val *= rows[i][col]*(-1)**sum(d > col for d in p[:i])
                det += val
            if not det:
                raise Irregular("singular intervening square")
            total[label] += 1 if det > 0 else -1
    return total, number


def compare_band(data, low, high):
    """Check the local indices of all labelled squares in a length interval."""
    if "observer" not in data:
        raise ValueError("band comparison requires an interior observer")
    low, high = point([low, high])
    left, right = (check(dict(data, length=L)) for L in (low, high))
    if not 0 < low < high or high**2 >= 4*left["clearance_squared"]:
        raise ValueError("require 0 < lower < upper < twice the clearance")
    if not (left["regular"] and right["regular"]):
        raise Irregular("irregular endpoint length")
    raw, scale, _ = _polygon(data, None)
    poly = [tuple(F(z, scale) for z in p) for p in raw]
    total, number = _between(poly, point(data["observer"]), low, high)
    diff = Counter()
    for sign, end in [(1, left), (-1, right)]:
        for row in end["groups"]:
            diff[row["N"], row["j"], row["c"]] += sign*row["signed"]
    if diff != total:
        raise ArithmeticError(f"band change disagrees with squares {diff}, {total}")
    return dict(lower=low, upper=high, squares=number, comparison=True,
                change=[dict(labels=k, signed=v) for k, v in sorted(total.items()) if v])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon, length and optional observer in JSON, or -")
    parser.add_argument("--details", action="store_true", help="include all retained triangles")
    parser.add_argument("--from-length", help="verify the change from a smaller length by square enumeration")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        data = json.loads(raw, parse_float=F)
        result = check(data, args.details)
        if args.from_length is not None:
            try:
                result["band"] = compare_band(data, args.from_length, result["length"])
            except Irregular as ex:
                result["band"] = dict(regular=False, reason=str(ex))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
