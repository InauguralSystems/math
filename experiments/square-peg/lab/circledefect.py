#!/usr/bin/env python3
"""Certify a transverse unit-circle realization of rational L211 errors.

Run python3 -B circledefect.py 1/100 0 0 1/100 for u_x u_y v_x v_y.
Use -- before negative fractions. Each error must have norm below one,
and the pair must be nonzero. Run python3 -B -m unittest -v test_circledefect.
The search is finite. An inconclusive result makes no nonexistence claim.
This checks one prescribed pair on the circle, with no winding or phase test.

Write U = exp(i theta), (a,b) = u/U, (c,d) = v/U in real coordinates.
In this rotating frame P,R = (x,+/-y) with x^2+y^2=1. The two output
conditions give Q=(A+a,b), S=(B+c,d), where A=x-y, B=x+y. Choose
A=-a-sqrt(1-b^2), B=-c+sqrt(1-d^2). Then F=A^2+B^2-2=0 recovers
x=(A+B)/2 and y=(B-A)/2. The bracket uses U=chart*(1-t^2+2it)/(1+t^2)
in two overlapping charts. In either chart d theta/dt=2/(1+t^2)>0.

For x=cos(phi), y=sin(phi), the input angles are theta +/- phi.
Project the two output residuals onto their radial and tangent directions.
The output angles supply unit tangent columns. The remaining radial rows,
up to signs, are sqrt(1-b^2)*(-A',-B) and sqrt(1-d^2)*(-B',A),
where primes mean d/d theta. Their absolute determinant is the product
of the roots times |F'|/2. Changing back to the two input angles gives
the reported lower bound on |det DE| in four angular coordinates.
"""
import argparse
from fractions import Fraction as F
import json
from math import isqrt


def _number(x):
    if isinstance(x, bool) or not isinstance(x, (int, str, F)):
        raise ValueError("use integers or rational strings")
    try:
        return F(x)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid rational input") from exc


def _inputs(u, v, bits):
    if type(bits) is not int or bits < 1:
        raise ValueError("bits must be a positive integer")
    errors = []
    for point in (u, v):
        if not isinstance(point, (tuple, list)) or len(point) != 2:
            raise ValueError("each error needs two real coordinates")
        x, y = map(_number, point)
        if x*x+y*y >= 1:
            raise ValueError("use errors of norm strictly below one")
        errors.append((x, y))
    if not any(x or y for x, y in errors):
        raise ValueError("zero error gives a nontransverse family of squares")
    return tuple(errors)


def _add(x, y):
    return x[0]+y[0], x[1]+y[1]


def _scale(k, x):
    return (k*x[0], k*x[1]) if k >= 0 else (k*x[1], k*x[0])


def _mul(x, y):
    values = [a*b for a in x for b in y]
    return min(values), max(values)


def _square(x):
    lo, hi = x[0]**2, x[1]**2
    return (0 if x[0] <= 0 <= x[1] else min(lo, hi)), max(lo, hi)


def _sign(iv):
    return 1 if iv[0] > 0 else -1 if iv[1] < 0 else 0


def _sqrt_bounds(x, bits):
    grid = 1 << bits
    n = isqrt((x.numerator*grid**2)//x.denominator)
    lo = F(n, grid)
    return lo, lo if lo*lo == x else F(n+1, grid)


def _frame(chart, t):
    return chart*(1-t*t)/(1+t*t), chart*2*t/(1+t*t)


def _endpoint(u, v, chart, t, bits):
    co, si = _frame(chart, t)
    (a, b), (c, d) = [(x*co+y*si, y*co-x*si) for x, y in (u, v)]
    # Rationalize sqrt(1-b^2)-1 before rounding. In particular u=v
    # leaves a quadratic signal even far below the square-root grid.
    main = a*a-b*b+c*c-d*d+2*(a-c)
    result = main, main
    for factor, q in ((-2*a, b*b), (2*c, d*d)):
        lo, hi = _sqrt_bounds(1-q, bits)
        result = _add(result, _scale(factor, (q/(1+hi), q/(1+lo))))
    return result


def _certificate(u, v, chart, left, right, bits, fl, fr):
    if _sign(fl)*_sign(fr) != -1:
        return None
    # Exact extrema of cosine and sine on this half-angle interval.
    cuts = [left, right]+[F(t) for t in (-1, 0, 1) if left < t < right]
    co, si = [(min(z), max(z)) for z in zip(*(_frame(chart, t) for t in cuts))]

    def rotate(x, y):
        return _add(_scale(x, co), _scale(y, si)), _add(_scale(y, co), _scale(-x, si))

    a, b = rotate(*u)
    c, d = rotate(*v)
    # Differentiate in radians. Keep b-d together to avoid interval
    # cancellation for nearly equal errors.
    _, delta = rotate(u[0]-v[0], u[1]-v[1])
    derivative = _add(_scale(2, delta), _scale(4, _add(_mul(a, b), _mul(c, d))))
    roots = []
    for sign, real, imag, point in ((1, a, b, u), (-1, c, d, v)):
        il, ih = _square(imag)
        ih = min(ih, point[0]**2+point[1]**2)
        lo, hi = _sqrt_bounds(1-ih, bits)[0], _sqrt_bounds(1-il, bits)[1]
        if lo <= 0:
            return None
        roots.append((lo, hi))
        # imag * (sqrt(1-imag^2) - 1 + real^2/sqrt(1-imag^2)).
        correction = _add((-ih/(1+lo), -il/(1+hi)), _mul(_square(real), (1/hi, 1/lo)))
        derivative = _add(derivative, _scale(2*sign, _mul(imag, correction)))
    if not _sign(derivative):
        return None
    g, h = roots
    A = _scale(-1, _add(a, g))
    B = _add(h, _scale(-1, c))
    x = _scale(F(1, 2), _add(A, B))
    y = _scale(F(1, 2), _add(B, _scale(-1, A)))
    if y[0] <= 0 or x[0] <= -g[0] or x[1] >= h[0]:
        return None  # require four distinct corners
    return dict(status="certified", u=u, v=v, chart=chart, t=(left, right), bits=bits,
                F_left=fl, F_right=fr, dF_dtheta=derivative,
                abs_det_DE_lower=g[0]*h[0]*min(map(abs, derivative))/4,
                rotating_frame=dict(P=(x, y), Q=(_scale(-1, g), b),
                                    R=(x, _scale(-1, y)), S=(h, d)))


def bracket(u, v, chart, t, bits=80):
    """Recheck a reported chart and dyadic bracket without running the search."""
    u, v = _inputs(u, v, bits)
    left, right = map(_number, t)
    if type(chart) is not int or chart not in (-1, 1) or not -2 <= left < right <= 2:
        raise ValueError("use chart +1 or -1 and an increasing bracket in [-2,2]")
    if any(x.denominator & (x.denominator-1) for x in (left, right)):
        raise ValueError("use dyadic endpoints")
    return _certificate(u, v, chart, left, right, bits,
                        _endpoint(u, v, chart, left, bits),
                        _endpoint(u, v, chart, right, bits))


def check(u, v, *, depth=8, bits=80):
    """Search both charts for one simple root, through grid spacing 2**(-depth)."""
    u, v = _inputs(u, v, bits)
    if type(depth) is not int or depth < 0:
        raise ValueError("depth must be a nonnegative integer")
    for level in range(depth+1):
        grid = 1 << level
        for chart in (1, -1):
            previous = None
            for i in range(-2*grid, 2*grid+1):
                t = F(i, grid)
                value = _endpoint(u, v, chart, t, bits)
                if not _sign(value):
                    continue  # a root may lie exactly at a grid point
                if previous:
                    left, fl = previous
                    answer = _certificate(u, v, chart, left, t, bits, fl, value)
                    if answer:
                        return answer
                previous = t, value
    return dict(status="inconclusive", u=u, v=v, depth=depth, bits=bits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("errors", nargs=4, metavar="RATIONAL", help="u_x u_y v_x v_y")
    parser.add_argument("--depth", type=int, default=8)
    parser.add_argument("--bits", type=int, default=80)
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.errors[:2], args.errors[2:], depth=args.depth,
                               bits=args.bits), indent=2, default=str))
    except ValueError as exc:
        parser.error(str(exc))
