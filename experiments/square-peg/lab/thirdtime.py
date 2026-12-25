#!/usr/bin/env python3
"""Proof draft A120 / L143. Triangle transport on binomial conformal levels."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from endpoint import cross, direct_winding, dot, point, sub
from itinerary import Irregular

ONE = (F(1), F(0))
I = (F(0), F(1))
DEPTH = 22


def _mul(p, q):
    a, b = p
    x, y = q
    return a*x-b*y, a*y+b*x


def _norm(p):
    return dot(p, p)


def _div(p, q):
    return dot(p, q)/_norm(q), cross(q, p)/_norm(q)


def _power(p, m):
    if m < 0:
        p, m = _div(ONE, p), -m
    z = ONE
    while m:
        if m & 1:
            z = _mul(p, z)
        m //= 2
        if m:
            p = _mul(p, p)
    return z


def _turn(p, t):
    return _mul(p, ((1-t*t)/(1+t*t), 2*t/(1+t*t)))


def _advance(a, k):
    # 1+i(a^k-1) is the fourth corner for a single monomial.
    return sub(ONE, _mul(I, sub(ONE, _power(a, k))))


def _terms(a, b, m, coeff):
    def residual(k):
        return sub(sub(_power(b, k), _power(a, k)), sub(_advance(a, k), ONE))
    return residual(1), _mul(coeff, residual(m))


def _margin(u, v, error):
    # |u| + error < |v| by squaring twice over the rationals.
    diff = _norm(v)-_norm(u)-error**2
    return diff > 0 and diff**2 > 4*error**2*_norm(u)


def _strip(a, start, end, m, coeff):
    """Certify |U| < |bV| on the full closed arc by a Lipschitz bound."""
    limit = cross(start, end)/(1+dot(start, end))

    def split(left, right, depth):
        mid = (left+right)/2
        u, v = _terms(a, _turn(start, mid), m, coeff)
        if _margin(u, v, 2*(right-left)):
            return 1
        if _norm(v) <= _norm(u) or depth == 0:
            raise Irregular("strict triangle inequality not certified throughout the strip")
        return split(left, mid, depth-1)+split(mid, right, depth-1)

    return split(F(0), limit, DEPTH)


def _inside(d, m, h):
    """Enclose each contour arc in a rational disk missing h before straightening."""
    vertices = []

    def image(z):
        x, y = _mul(d, _power(z, m))
        return (z[0]+x, z[1]+y)

    def split(base, left, right, depth):
        mid = (left+right)/2
        p = image(_turn(base, mid))
        if _norm(sub(p, h)) > 4*(right-left)**2:
            vertices.append(image(_turn(base, left)))
        elif depth:
            split(base, left, mid, depth-1)
            split(base, mid, right, depth-1)
        else:
            raise Irregular("fourth corner on or too near a cut contour")

    for k in range(4):
        split(_power(I, k), F(0), F(1), DEPTH)
    count = direct_winding(vertices, h)
    if count not in (0, 1):
        raise ArithmeticError("normalized contour is not simple")
    return bool(count), len(vertices)


def _cut(a, b, m, coeff):
    u, v = _terms(a, b, m, coeff)
    if _norm(u) >= _norm(v):
        raise Irregular("cut does not have the strict triangle inequality")
    power = _div(sub((0, 0), u), v)
    d = _mul(coeff, power)
    hx, hy = _mul(d, _advance(a, m))
    h = _advance(a, 1)
    inside, edges = _inside(d, m, (h[0]+hx, h[1]+hy))
    return dict(rotation=b, power=power, inside=inside, edges=edges,
                positive_depth_roots=abs(m-1)*int(inside))


def check(data):
    if not isinstance(data, dict):
        raise ValueError("expected an object")
    m = data.get("exponent")
    if type(m) is not int or m in (0, 1) or abs(m) > 64:
        raise ValueError("use an integer exponent in [-64,-1] or [2,64]")
    coeff = point(data.get("coefficient"))
    if not 0 < m*m*_norm(coeff) < 1:
        raise ValueError("require 0 < |m b| < 1")
    a, start, end = (point(data.get(key)) for key in ("side", "start", "end"))
    if any(_norm(z) != 1 for z in (a, start, end)) or a in (ONE, I):
        raise ValueError("use unit rotations with side different from 1 and i")
    if cross(start, end) <= 0:
        raise ValueError("use a strictly positive arc shorter than half a turn")
    if any(cross(sub(end, start), sub(p, start)) <= 0 for p in (ONE, a)):
        raise ValueError("the closed cut arc must miss both 1 and the side rotation")
    out = dict(status="Proof draft", test="A120", lemma="L143",
               family="exterior" if m < 0 else "interior", exponent=m, coefficient=coeff, side=a)
    try:
        cuts = [_cut(a, b, m, coeff) for b in (start, end)]
        pieces = _strip(a, start, end, m, coeff)
    except Irregular as err:
        return dict(out, certified=False, reason=str(err))
    degree = cuts[0]["positive_depth_roots"]-cuts[1]["positive_depth_roots"]
    return dict(out, certified=True, cuts=cuts, intervals=pieces, boundary_entries=0,
                roots_per_time=abs(m-1), square_degree=degree,
                labelled_lower_bound=abs(degree),
                scope="Squares on intermediate levels in the specified time strip only.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="binomial map and rational rotations in JSON, or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        out = check(json.loads(raw, parse_float=F))
    except (ValueError, OSError) as err:
        parser.error(str(err))
    print(json.dumps(out, indent=2, default=str))


if __name__ == "__main__":
    main()
