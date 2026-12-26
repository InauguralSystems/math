#!/usr/bin/env python3
"""Proof draft A124 / L147. Extract a return from a specified exterior contact."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from bridge import _arc, _first
from components import _polygon
from endpoint import cross, direct_winding, dot, point, sub
from itinerary import _at
from mixedpair import _exterior
from sight import _loc, _roots, _step, _target


def _sq(a, b):
    v = sub(a, b)
    return dot(v, v)


def _opposite(path, pole):
    ray = sub(path[0], pole)
    for j, (a, b) in enumerate(pairwise(path)):
        t = cross(ray, sub(a, pole))
        u = cross(ray, sub(b, pole))
        if not t and dot(ray, sub(a, pole)) < 0:
            return path[:j+1]
        if t != u and t*u <= 0:
            p = _step(a, sub(b, a), t/(t-u))
            if dot(ray, sub(p, pole)) < 0:
                return path[:j+1]+[p]
    raise ArithmeticError("opposite ray missing from winding")


def _level(path, a, b, target):
    """Find a point on the polygonal path at a prescribed longer leg."""
    for p, q in pairwise(path):
        v = sub(q, p)
        if p == q:
            continue
        for base in (a, b):
            for t in _roots(dot(v, v), 2*dot(v, sub(p, base)), _sq(p, base)-target):
                if 0 <= t <= 1:
                    y = _step(p, v, t)
                    if max(_sq(y, a), _sq(y, b)) == target:
                        return y
    raise ArithmeticError("intermediate leg value missed")


def _trim(path, center, low, high):
    """Return a rational point in the open annulus and the remaining path."""
    for j, (a, b) in enumerate(pairwise(path)):
        if _sq(b, center) <= low:
            continue
        # The previous point is still in the inner disk. Bisect along
        # this segment, keeping low and high on opposite sides.
        while True:
            m = _step(a, sub(b, a), F(1, 2))
            d = _sq(m, center)
            if low < d < high:
                return [m]+path[j+1:]
            if d <= low:
                a = m
            else:
                b = m
    raise ArithmeticError("no crossing of the radial interval")


def _sweep(f, path, first, side2, k2):
    short = _opposite(path, f)
    p, v = short[-1], path[-1]
    b2, r2 = _sq(f, v), _sq(f, p)
    if r2 <= (k2-1)*b2:
        if k2*r2 < side2:
            t = _trim(short[::-1], f, side2/k2, side2/2)[0]
            u = first[-1]
            target = min(k2*_sq(t, f), max(_sq(u, f), _sq(u, t)))
            return [f, _level(first, f, t, target), t], p, "trim"
        q = _level(first, f, p, k2*r2)
        return [f, q, p], p, "near"
    q = _level(short, f, v, k2*b2)
    return [f, q, v], p, "far"


def _witness(poly, times, side2, k2):
    # Test the two chronological endpoints of each triangle, reading away
    # from the pole. Reverse the triple back into positive traversal order.
    for names in ("ABC", "ABX"):
        ordered = sorted(names, key=times.get)
        for backward in (False, True):
            i, j, k = ordered[::-1] if backward else ordered
            a, b, c = (times[name] for name in (i, j, k))
            f = _at(poly, a)
            path = _arc(poly, c, b)[::-1] if backward else _arc(poly, b, c)
            w = direct_winding(path, f)
            if not w:
                continue
            first = _arc(poly, b, a)[::-1] if backward else _arc(poly, a, b)
            triple, p, branch = _sweep(f, path, first, side2, k2)
            return dict(kind="sweep", pole=i, path=j+k, winding=w, opposite=p, branch=branch,
                        triple=triple[::-1] if backward else triple)
    if not times["X"] < times["A"] < times["B"] < times["C"]:
        raise ArithmeticError("trapezoid order failed")
    x, a, c = [_at(poly, times[k]) for k in "XAC"]
    if k2*_sq(x, c) < 2*side2:
        path = _trim(_arc(poly, times["X"], times["A"]), c, 2*side2/k2, side2)
        x = path[0]
        a = _level(path, x, c, 2*side2)
    return dict(kind="trapezoid", triple=[x, a, c])


def check(data):
    raw, scale, direction = _polygon(data, None)
    if direction != "ccw":
        raise ValueError("use a positive traversal")
    poly = [tuple(F(v, scale) for v in pt) for pt in raw]
    n = len(poly)-1
    o, axis = point(data.get("observer")), point(data.get("axis"))
    if _loc(poly, o) != 1:
        raise ValueError("require an interior reference point")
    clocks = data.get("abc")
    if not isinstance(clocks, list) or len(clocks) != 3:
        raise ValueError("give three boundary times abc")
    a, b, c = [point([x, 0])[0] % n for x in clocks]
    start, k2 = point([data.get("start", 0), data.get("factor_squared", "9/4")])
    if not 2 < k2 <= F(9, 4):
        raise ValueError("require 2 < factor_squared <= 9/4")
    start %= n
    A, B, C = [_at(poly, t) for t in (a, b, c)]
    side2 = _sq(A, B)
    if not side2 or _target(A, B, "H") != C:
        raise ValueError("expected three consecutive corners of a positive square")
    D = _target(A, B, "A")
    if _loc(poly, D) != -1:
        raise ValueError("the last corner must be strictly outside")
    x = _first(poly, D, C)
    times = {name: start+(t-start) % n for name, t in zip("ABCX", (a, b, c, x))}
    # Every direction on the arc and DX must lie in one open semicircle.
    window = _arc(poly, min(times.values()), max(times.values()))
    if any(dot(sub(z, o), axis) <= 0 for z in window+[D]):
        raise ValueError("the chosen arc or DX fails the semicircle test")
    h = (_exterior(poly, o, a, b, None, D), _exterior(poly, o, b, c, a, None))
    if not all(v % 2 for v in h):
        raise ValueError("both exterior defects must be odd")
    witness = _witness(poly, times, side2, k2)
    u, v, w = witness["triple"]
    base2 = _sq(u, w)
    leg2 = max(_sq(u, v), _sq(v, w))
    if not (side2 <= leg2 <= 2*k2*(k2-1)*side2 and leg2 > 2*base2):
        raise ArithmeticError("return outside the predicted bounds")
    if not (side2 <= k2*base2 <= 2*k2*(k2-1)*side2 and leg2 <= k2*base2):
        raise ArithmeticError("base or ratio outside the predicted bounds")
    return dict(status="Proof draft", test="A124", lemma="L147", exterior=h,
                times=times, side_squared=side2, corners=(A, B, C, D), X=_at(poly, x),
                factor_squared=k2, longer_leg_squared=leg2, base_squared=base2,
                ratio_squared=leg2/base2, **witness)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON object or - for standard input")
    parser.add_argument("--case", help="key to select a case from a file of examples")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        data = json.loads(raw, parse_float=F)
        if args.case:
            if not isinstance(data, dict) or args.case not in data:
                raise ValueError("unknown case")
            data = data[args.case]
        report = check(data)
    except (ValueError, OSError) as ex:
        parser.error(str(ex))
    print(json.dumps(report, indent=2, default=str))


if __name__ == "__main__":
    main()
