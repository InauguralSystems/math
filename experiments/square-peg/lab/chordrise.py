#!/usr/bin/env python3
"""Proof draft. Certify the three chord residual windings on a Cassini oval."""
import argparse
from fractions import Fraction as F
import json
from math import isqrt
from pathlib import Path
import sys


def _add(z, w):
    return z[0]+w[0], z[1]+w[1]


def _sub(z, w):
    return z[0]-w[0], z[1]-w[1]


def _rot(z):
    return -z[1], z[0]


def _dot(z, w):
    return z[0]*w[0]+z[1]*w[1]


def _floor_root(a):
    # abs(sqrt(a) - answer) < 1/S for a >= 0
    scale = 1 << 80
    return F(isqrt(a.numerator*scale*scale//a.denominator), scale)


def _positive(z, d):
    """Select the sheet containing the principal square root of d."""
    x, y = z
    square = x*x-y*y, 2*x*y
    return _dot(square, d) > 0 and x+(y if d[1] >= 0 else -y) > 0


def _root(d, q):
    a, b = _add(d, q)
    r = _floor_root(a*a+b*b)
    x = _floor_root(max(F(0), (r+a)/2))
    y = _floor_root(max(F(0), (r-a)/2))
    z = x, y if b >= 0 else -y
    if not _positive(z, d):
        z = -z[0], -z[1]
    if not _positive(z, d):
        raise ValueError("insufficient precision for a square root sheet")
    # For any true point Q on the arc the two squares are in one
    # open half-plane. Hence the corresponding roots meet at acute
    # angle, and |z + Z(Q)| >= max(|x|, |y|).
    return z, abs(x*x-y*y-a)+abs(2*z[0]*z[1]-b), max(x, y)


def _sample(ds, radius, quadrant, t):
    q = radius*(1-t*t)/(1+t*t), radius*2*t/(1+t*t)
    for _ in range(quadrant):
        q = _rot(q)
    roots = [_root(d, q) for d in ds]
    (a, b, c, d) = [v[0] for v in roots]
    u, v, w = _sub(b, a), _sub(c, b), _sub(d, c)
    return (_sub(v, _rot(u)), _sub(w, _rot(v)), _add(w, u)), roots


def _errors(roots, delta):
    a, b, c, d = [(err+delta)/bound for _, err, bound in roots]
    return a+3*b/2+c, b+3*c/2+d, a+b+c+d


def _cross(z, w):
    turn = _dot(_rot(z), w)
    if z[1] <= 0 < w[1] and turn > 0:
        return 1
    if w[1] <= 0 < z[1] and turn < 0:
        return -1
    return 0


def _number(value):
    if type(value) not in (str, int, F):
        raise ValueError("use integers or rational strings")
    try:
        return F(value)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid rational") from exc


def _input(data):
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    c2 = _number(data.get("coefficient_squared"))
    if not 0 <= c2 < 1:
        raise ValueError("require 0 <= coefficient_squared < 1")
    raw = data.get("squared_directions")
    if not isinstance(raw, list) or len(raw) != 4 or any(
            not isinstance(d, list) or len(d) != 2 for d in raw):
        raise ValueError("give four squared_directions as planar pairs")
    ds = [tuple(map(_number, d)) for d in raw]
    n = _dot(ds[0], ds[0])
    if not n or any(_dot(d, d) != n or d[1] == 0 and d[0] < 0 for d in ds):
        raise ValueError("use a nonzero common radius and avoid the negative real ray")
    for z, w in zip(ds, ds[1:]):
        if (z[1] < 0) != (w[1] < 0):
            if z[1] >= 0:
                raise ValueError("use strictly increasing arguments")
        elif _dot(_rot(z), w) <= 0:
            raise ValueError("use strictly increasing arguments")
    return ds, n*c2


def check(data, depth=22, details=False):
    ds, r2 = _input(data)
    if not isinstance(depth, int) or not 0 <= depth <= 40:
        raise ValueError("depth must be between 0 and 40")
    radius = _floor_root(r2)
    error = F(1, 1 << 80)
    count = [0, 0, 0]
    arcs = []
    stats = dict(pieces=0, depth=0)
    out = dict(status="Proof draft", lemma="L152", test="A129", **stats)

    def visit(k, lo, hi, start, end, level):
        values, roots = start
        delta = error + 2*radius*(hi-lo)/(1+lo*hi)
        errors = _errors(roots, delta)
        # The exact arc and the joining segment of approximate
        # endpoints lie in the open half-plane with this normal.
        if all(_dot(z, z) > e*e and _dot(z, w) > 0
               for z, w, e in zip(values, end[0], errors)):
            for j, (z, w) in enumerate(zip(values, end[0])):
                count[j] += _cross(z, w)
            out["pieces"] += 1
            out["depth"] = max(out["depth"], level)
            if details:
                arcs.append(dict(quadrant=k, lo=lo, hi=hi, start=values, errors=errors))
            return True
        if level == depth:
            out.update(unresolved=dict(quadrant=k, lo=lo, hi=hi))
            return False
        mid = (lo+hi)/2
        half = _sample(ds, radius, k, mid)
        return (visit(k, lo, mid, start, half, level+1) and
                visit(k, mid, hi, half, end, level+1))

    for k in range(4):
        first, last = [_sample(ds, radius, k, F(t)) for t in (0, 1)]
        if not visit(k, F(0), F(1), first, last, 0):
            return dict(out, certified=False)
    if any(n < 0 for n in count):
        raise ArithmeticError("negative analytic root count")
    if details:
        out["arcs"] = arcs
    return dict(out, certified=True, zeros_in_q=count,
                winding=[-2*n for n in count])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--depth", type=int, default=22)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        print(json.dumps(check(json.loads(raw, parse_float=F), args.depth, args.details),
                         indent=2, default=str))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
