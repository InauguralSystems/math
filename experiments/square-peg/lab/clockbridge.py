#!/usr/bin/env python3
"""Proof draft. Certify scalar degrees between two clocks of one Cassini oval."""
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
import json
from math import ceil, lcm
from pathlib import Path
import sys

from chordrise import _cross, _dot, _floor_root, _input, _number, _sample

_SCALE = 1 << 80


@dataclass(frozen=True)
class _Jet:
    # For |u| <= 1 enclose (x+iy) + (a+ib)u with remainder <= e.
    # Centers and slopes are Gaussian integers. One scale per homogeneous
    # polynomial degree cancels in all ray tests.
    x: int
    y: int
    a: int = 0
    b: int = 0
    e: int = 0

    def __add__(self, z):
        return _Jet(self.x+z.x, self.y+z.y, self.a+z.a, self.b+z.b, self.e+z.e)

    def __sub__(self, z):
        return _Jet(self.x-z.x, self.y-z.y, self.a-z.a, self.b-z.b, self.e+z.e)

    def __mul__(self, z):
        rest = ((abs(self.x)+abs(self.y))*z.e + (abs(z.x)+abs(z.y))*self.e
                + self.error*z.error)
        return _Jet(self.x*z.x-self.y*z.y, self.x*z.y+self.y*z.x,
                    self.x*z.a-self.y*z.b+self.a*z.x-self.b*z.y,
                    self.x*z.b+self.y*z.a+self.a*z.y+self.b*z.x, rest)

    def conjugate(self):
        # This changes u to conjugate(u) throughout the expression.
        return _Jet(self.x, -self.y, self.a, -self.b, self.e)

    @property
    def error(self):
        return abs(self.a)+abs(self.b)+self.e

    @property
    def center(self):
        return self.x, self.y


def _row(raw):
    if not isinstance(raw, list) or len(raw) != 2 or any(
            not isinstance(z, list) or len(z) != 2 for z in raw):
        raise ValueError("a row needs two complex coefficients, each a planar pair")
    values = [_number(v) for z in raw for v in z]
    if not any(values):
        raise ValueError("exclude the zero row")
    den = lcm(*(v.denominator for v in values))
    a, b, c, d = [int(v*den) for v in values]
    return _Jet(a, b), _Jet(c, d)


def _projections(vertices, rows):
    a, b, c, d = vertices
    u, v, w, t = b-a, c-b, d-c, d-a
    p, h = (u+w)*t, u*w-v*t
    # Interior normalized vertices are proportional to 1/conj(Z).
    # Clear T^2 on the exterior and conj(T^2 B C) on the interior.
    pi = ((u*c*d+w*a*b)*t).conjugate()
    hi = (h*a*d).conjugate()
    return [value for r, s in rows for value in (r*p+s*h, r*pi+s*hi)]


def _enclose(roots, delta):
    for (x, y), err, lower in roots:
        a, b = x*_SCALE, y*_SCALE
        if a.denominator != 1 or b.denominator != 1:
            raise ArithmeticError("unexpected root scale")
        if not delta:
            # Only the approximate center is needed at the right endpoint.
            yield _Jet(int(a), int(b))
            continue
        # If Z^2=d+q, z approximates the left root, and q=q0+delta*u,
        # then 2z(Z-z) = delta*u + (d+q0-z^2) - (Z-z)^2.
        slope = _SCALE*delta/(2*(x*x+y*y))
        drift = (err+delta)/lower
        rest = ceil(_SCALE*(err+drift**2)/(2*lower))+1
        yield _Jet(int(a), int(b), round(x*slope), round(-y*slope), rest)


def check(data, depth=22, details=False):
    ds, r2 = _input(data)
    if type(depth) is not int or not 0 <= depth <= 40:
        raise ValueError("depth must be between 0 and 40")
    raw = data.get("rows")
    if not isinstance(raw, list) or not raw:
        raise ValueError("give a nonempty list of rows")
    rows = [_row(r) for r in raw]
    radius = _floor_root(r2)
    count = [0]*(2*len(rows))
    arcs = []
    out = dict(status="Proof draft", lemma="L153", test="A130", pieces=0, depth=0)

    def sample(k, t):
        _, roots = _sample(ds, radius, k, t)
        return roots, _projections(_enclose(roots, F(0)), rows)

    def visit(k, lo, hi, start, end, level):
        delta = F(1, _SCALE)+2*radius*(hi-lo)/(1+lo*hi)
        values = _projections(_enclose(start[0], delta), rows)
        for j, (v, w) in enumerate(zip(values, end[1])):
            z = v.center
            if _dot(z, z) <= v.error**2 or _dot(z, w.center) <= 0:
                if level == depth:
                    out.update(unresolved=dict(quadrant=k, lo=lo, hi=hi, row=j//2,
                                               clock=("exterior", "interior")[j % 2]))
                    return False
                mid = (lo+hi)/2
                half = sample(k, mid)
                return (visit(k, lo, mid, start, half, level+1) and
                        visit(k, mid, hi, half, end, level+1))
        for j, (v, w) in enumerate(zip(values, end[1])):
            count[j] += _cross(v.center, w.center)
        out["pieces"] += 1
        out["depth"] = max(out["depth"], level)
        if details:
            arcs.append(dict(quadrant=k, lo=lo, hi=hi, start=[z.center for z in values],
                             errors=[z.error for z in values]))
        return True

    for k in range(4):
        if not visit(k, F(0), F(1), sample(k, F(0)), sample(k, F(1)), 0):
            return dict(out, certified=False)
    results = []
    for j, row in enumerate(raw):
        ext, inner = -2*count[2*j], -2*count[2*j+1]
        if ext > 0 or inner < 0:
            raise ArithmeticError("winding sign failed")
        results.append(dict(row=row, exterior=ext, interior=inner, degree=inner-ext))
    if details:
        out["arcs"] = arcs
    return dict(out, certified=True, results=results)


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
