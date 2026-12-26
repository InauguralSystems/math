#!/usr/bin/env python3
"""Proof draft A111 / L134. Exact observer incidence on the two faces of a side."""
import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering
from itertools import product, pairwise
import json
from math import isqrt
from pathlib import Path
import sys

from bridge import _arc, _defect
from components import _polygon
from endpoint import cross, direct_winding, dot, intersects, point, sub
from itinerary import Irregular


@total_ordering
@dataclass(frozen=True, eq=False)
class _Root:
    """An irrational a + b sqrt(d) within a single edge triple. Rational results use F."""
    a: F
    b: F
    d: int

    def _parts(self, z):
        if isinstance(z, _Root):
            if self.d != z.d:
                raise ArithmeticError("mixed root fields")
            return z.a, z.b
        return F(z), F(0)

    def _make(self, a, b):
        return _Root(a, b, self.d) if b else a

    def __add__(self, z):
        a, b = self._parts(z)
        return self._make(self.a+a, self.b+b)

    __radd__ = __add__

    def __neg__(self):
        return _Root(-self.a, -self.b, self.d)

    def __sub__(self, z):
        return self + (-z)

    def __rsub__(self, z):
        return (-self) + z

    def __mul__(self, z):
        a, b = self._parts(z)
        return self._make(self.a*a+self.d*self.b*b, self.a*b+self.b*a)

    __rmul__ = __mul__

    def __rtruediv__(self, z):
        return z * _Root(self.a, -self.b, self.d) * (1 / (self.a*self.a-self.d*self.b*self.b))

    def __truediv__(self, z):
        return self * (1 / z if isinstance(z, _Root) else F(1, z))

    def __eq__(self, z):
        return isinstance(z, _Root) and (self.a, self.b, self.d) == (z.a, z.b, z.d)

    def __lt__(self, z):
        diff = self-z
        if not isinstance(diff, _Root):
            return diff < 0
        a, b = diff.a, diff.b
        return a < 0 if a*a > diff.d*b*b else b < 0

    def __floor__(self):
        r = isqrt((self.b*self.b*self.d).__floor__())
        k = self.a.__floor__() + (r if self.b > 0 else -r-1)
        return k if self < k+1 else k+1

    def __int__(self):
        return self.__floor__() if self > 0 else -(-self).__floor__()

    def __mod__(self, n):
        return self - n*(self/n).__floor__()

    def __str__(self):
        return f"{self.a}+({self.b})*sqrt({self.d})"


def _roots(a, b, c):
    if not a:
        if not b:
            if not c:
                raise Irregular("observer equation identically zero")
            return []
        return [-c/b]
    disc = b*b-4*a*c
    if disc < 0:
        return []
    d = disc.numerator*disc.denominator
    m = isqrt(d)
    h = -b/(2*a)
    k = F(1, disc.denominator)/(2*a)
    if m*m == d:
        return [h] if not m else [h-k*m, h+k*m]
    return [_Root(h, -k, d), _Root(h, k, d)]


def _add(x, y):
    return x[0]+y[0], x[1]+y[1]


def _rot(x):
    return -x[1], x[0]


def _step(x, v, t):
    return x[0]+t*v[0], x[1]+t*v[1]


def _target(b, c, face):
    return _add(b if face == "A" else c, _rot(sub(c, b)))


def _line(cols, rhs):
    """Solve two linear equations in three local edge clocks on the unit cube."""
    if any(not sum(min(0, v[i]) for v in cols) <= rhs[i] <= sum(max(0, v[i]) for v in cols)
           for i in (0, 1)):
        return
    for i, j, k in [(0, 1, 2), (0, 2, 1), (1, 2, 0)]:
        det = cross(cols[i], cols[j])
        if det:
            break
    else:
        if cross(cols[0], rhs):
            return
        raise Irregular("dependent edge constraints")
    base, vel = [F(0)]*3, [F(0)]*3
    base[i], base[j] = F(cross(rhs, cols[j]), det), F(cross(cols[i], rhs), det)
    vel[i], vel[j] = F(cross(cols[j], cols[k]), det), F(cross(cols[k], cols[i]), det)
    vel[k] = F(1)
    lo, hi = F(0), F(1)
    for p, q in zip(base, vel):
        if q:
            u, v = sorted((-p/q, (1-p)/q))
            lo, hi = max(lo, u), min(hi, v)
        elif not 0 <= p <= 1:
            return
    if lo <= hi:
        return base, vel, lo, hi


def _loc(poly, z):
    if any(intersects(a, b, z, z) for a, b in pairwise(poly)):
        return 0
    return 1 if direct_winding(poly[:-1], z) else -1


def _labels(poly, o, b, c, k, face, a, h):
    """At A the rays to B,C,H, and at B those to C,H,O. O substitutes for A."""
    if face == "H":
        left = (direct_winding(_arc(poly, b, c), a), direct_winding(_arc(poly, c, k), a))
        toward_h = _defect(poly, b, c, k, None)
    else:
        left = (_defect(poly, k, b, c, None), _defect(poly, k, c, None, h))
        toward_h = _defect(poly, b, c, None, h)
    toward_o = _defect(poly, b, c, None, o)
    jump = toward_o-_defect(poly, b, c, k, None) if face == "A" else None
    return (*left, toward_h, toward_o), jump


def _hits(poly, o, face):
    n = len(poly)-1
    edges = [sub(b, a) for a, b in pairwise(poly)]
    zero = (0, 0)
    for i, j, k in product(range(n), repeat=3):
        if i == j == k:
            continue  # A right triangle cannot lie on one line.
        b, c, w = poly[i], poly[j], poly[k]
        cols = (_target(edges[i], zero, face), _target(zero, edges[j], face), sub(zero, edges[k]))
        result = _line(cols, sub(w, _target(b, c, face)))
        if result is None:
            continue
        start, speed, lo, hi = result
        b0, c0 = _step(b, edges[i], start[0]), _step(c, edges[j], start[1])
        db, dc = _step(zero, edges[i], speed[0]), _step(zero, edges[j], speed[1])
        side, change = sub(c0, b0), sub(dc, db)
        if lo == hi and _step(side, change, lo) == zero:
            continue
        # (O-B) dot (C-B) is a polynomial in the free parameter.
        a2 = -dot(db, change)
        a1 = dot(sub(o, b0), change)-dot(db, side)
        a0 = dot(sub(o, b0), side)
        for r in _roots(a2, a1, a0):
            if not lo <= r <= hi:
                continue
            s, t, u = [p+q*r for p, q in zip(start, speed)]
            B, C = _step(b, edges[i], s), _step(c, edges[j], t)
            drift = _rot(sub(C, B))
            if drift == zero:
                continue
            tau = dot(sub(o, B), drift)/dot(drift, drift)
            if not 0 < tau < 1:
                continue
            A, H = _add(B, drift), _add(C, drift)
            if _step(B, drift, tau) != o or _step(w, edges[k], u) != (A if face == "A" else H):
                raise ArithmeticError("observer reconstruction failed")
            other = _loc(poly, H if face == "A" else A)
            if not other:
                raise Irregular("inscribed square with observer on this side")
            if other != (1 if face == "A" else -1):
                continue
            if not all(0 < v < 1 for v in (s, t, u)):
                raise Irregular("contact at a vertex")
            if not 2*a2*r+a1:
                raise Irregular("multiple incidence root")
            labels, jump = _labels(poly, o, i+s, j+t, k+u, face, A, H)
            yield dict(face=face, times=[i+s, j+t, k+u], fraction=tau, labels=labels,
                       jump=jump, passes=(not any(labels[:2]), not any(labels[2:])))


def check(data, details=False):
    raw, scale, direction = _polygon(data, None)
    if direction != "ccw":
        raise ValueError("supply a counterclockwise polygon")
    poly = [tuple(map(F, p)) for p in raw]
    o = tuple(c*scale for c in point(data.get("observer")))
    if _loc(poly, o) != 1:
        raise ValueError("observer must be strictly inside")
    out = dict(status="Proof draft", test="A111", lemma="L134")
    try:
        hits = {k: list(_hits(poly, o, k)) for k in "AH"}
    except Irregular as ex:
        return dict(out, regular=False, reason=str(ex))
    tables = [Counter(r["labels"] for r in hits[k]) for k in "AH"]
    if any((tables[0][key]-tables[1][key]) % 2 for key in tables[0].keys() | tables[1].keys()):
        raise ArithmeticError("mixed parity mismatch")
    counts = Counter(sum(r["passes"]) for r in hits["H"])
    out.update(regular=True, interior=len(hits["A"]), exterior=len(hits["H"]),
               odd_labels=sorted(k for k, v in tables[1].items() if v % 2),
               both_pass=counts[2], one_pass=counts[1], neither_pass=counts[0],
               nonprincipal_subsegments=sum(bool(r["jump"]) for r in hits["A"]),
               comparison=True, scope="Two incidence tables only. Polygons can have squares elsewhere.")
    if details:
        out.update(hits=hits)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon and interior observer in JSON, or - for stdin")
    parser.add_argument("--details", action="store_true", help="include exact individual contacts")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        report = check(json.loads(raw, parse_float=F), args.details)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, default=str, indent=2))


if __name__ == "__main__":
    main()
