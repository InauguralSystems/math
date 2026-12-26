#!/usr/bin/env python3
"""Proof draft A133. Exact signed right trapezoids at a given short-side gap."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import sys

from bridge import _arc, _defect
from components import _polygon
from endpoint import cross, direct_winding, dot, intersects, sub
from itinerary import Irregular, _at
from sight import _add, _line, _loc, _roots, _rot, _step, _target


def _pieces(poly, gap):
    n = len(poly)-1
    cuts = sorted({F(k) for k in range(n+1)} | {(k-gap) % n for k in range(n)})
    for a, b in pairwise(cuts):
        p, t = _at(poly, a), _at(poly, a+gap)
        yield a, b-a, p, t, sub(_at(poly, b), p), sub(_at(poly, b+gap), t)


def _pairs(poly, p, s, q, t, interior=None):
    def d(base, start, end):
        return _defect(poly, base, start, end, interior)
    a, c = d(t, p, s), d(p, s, q)
    return (a, d(t, p, q)-a), (c, d(p, s, t)-c)


def _side(poly, gap, edges):
    """At v=1, prescribe T,P. Count S entering with Q strictly inside."""
    n = len(edges)
    for left, width, p, t, dp, dt in _pieces(poly, gap):
        start, drift = _target(t, p, "H"), _target(dt, dp, "H")
        for i, e in enumerate(edges):
            if not intersects(start, _add(start, drift), poly[i], poly[i+1]):
                continue
            det = cross(drift, e)
            if not det:
                raise Irregular("overlap on the side loop")
            u = cross(sub(poly[i], start), e)/det
            v = cross(sub(poly[i], start), drift)/det
            other = _target(_step(t, dt, u), _step(p, dp, u), "A")
            status = _loc(poly, other)
            if not status:
                raise Irregular("square at the prescribed gap")
            if status < 0:
                continue
            if not 0 < u < 1 or not 0 < v < 1:
                raise Irregular("side test at a vertex")
            pc = left+u*width
            key = _pairs(poly, pc, i+v, None, (pc+gap) % n, other)
            yield key, 1 if det < 0 else -1


def _sign(poly_edges, j, k, dp, dt, side, v):
    """Jacobian of (delta Q,delta S) in the P clock and fraction v."""
    # side=S-P=-i(T-P)/v. Scale the v derivative by the positive factor v.
    ds = _add(dp, _step((0, 0), _rot(sub(dp, dt)), 1/v))
    dq = _add(ds, _rot(sub(ds, dp)))
    sv = sub((0, 0), side)
    qv = _add(sv, _rot(sv))
    f, g = poly_edges[k], poly_edges[j]
    det = cross(f, dq)*cross(g, sv)-cross(f, qv)*cross(g, ds)
    if not det:
        raise Irregular("singular signed root")
    return 1 if det > 0 else -1


def _trapezoids(poly, gap, edges):
    n, zero = len(edges), (0, 0)
    for left, width, p, t, dp, dt in _pieces(poly, gap):
        for j, k in product(range(n), repeat=2):
            if int(left) == j == k:
                continue
            s, q, ds, dq = poly[j], poly[k], edges[j], edges[k]
            cols = (_target(dp, zero, "H"), _target(zero, ds, "H"), sub(zero, dq))
            path = _line(cols, sub(q, _target(p, s, "H")))
            if path is None:
                continue
            base, vel, lo, hi = path
            d0 = _step(sub(t, p), sub(dt, dp), base[0])
            dd = _step(zero, sub(dt, dp), vel[0])
            z0 = sub(_step(s, ds, base[1]), _step(p, dp, base[0]))
            dz = sub(_step(zero, ds, vel[1]), _step(zero, dp, vel[0]))
            if lo == hi and _step(z0, dz, lo) == zero:
                continue
            # T-P is perpendicular to S-P on the one-dimensional affine solution.
            quad = dot(dd, dz), dot(d0, dz)+dot(dd, z0), dot(d0, z0)
            if not any(quad):
                raise Irregular("collinearity condition identically zero")
            for r in _roots(*quad):
                if not lo <= r <= hi:
                    continue
                z = _step(z0, dz, r)
                if z == zero:
                    continue
                u, y, w = [a+b*r for a, b in zip(base, vel)]
                v = dot(_step(d0, dd, r), _rot(z))/dot(z, z)
                if v == 1:
                    raise Irregular("square at the prescribed gap")
                if not 0 < v < 1:
                    continue
                if not all(0 < x < 1 for x in (u, y, w)):
                    raise Irregular("trapezoid at a vertex")
                P, T = _step(p, dp, u), _step(t, dt, u)
                S, Q = _step(s, ds, y), _step(q, dq, w)
                R = _add(P, _rot(z))
                if T != _step(P, _rot(z), v) or Q != _add(S, _rot(z)):
                    raise ArithmeticError("failed trapezoid reconstruction")
                status = _loc(poly, R)
                pc, sc, qc = left+width*u, j+y, k+w
                tc = (pc+gap) % n
                a, c = _pairs(poly, pc, sc, qc, tc)
                b = None if status >= 0 else (direct_winding(_arc(poly, pc, sc), R),
                                             direct_winding(_arc(poly, sc, qc), R))
                order = "P"+"".join(name for _, name in sorted(
                    [((sc-pc) % n, "S"), ((qc-pc) % n, "Q"), (gap, "T")]))
                yield dict(times=(pc, sc, qc, tc), order=order, fraction=v,
                           sign=_sign(edges, j, k, dp, dt, z, v), outside=status < 0,
                           boundary=status == 0,
                           at_T=a, at_P=c, at_R=b)


def _table(data):
    return [[*k, n] for k, n in sorted(data.items()) if n]


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("give a counterclockwise polygon")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    edges = [sub(b, a) for a, b in pairwise(poly)]
    gap = F(data.get("gap", 0))
    if not 0 < gap < len(edges):
        raise ValueError("gap must lie strictly between zero and the number of edges")
    out = dict(status="Proof draft", lemma="L156", test="A133", gap=gap)
    try:
        side, total, outside, inside = Counter(), Counter(), Counter(), Counter()
        for key, n in _side(poly, gap, edges):
            side[key] += n
        rows = list(_trapezoids(poly, gap, edges))
        for row in rows:
            a, b, c, n = (row[k] for k in ("at_T", "at_R", "at_P", "sign"))
            total[a, c] += n
            if row["outside"]:
                outside[b, c] += n
            elif not row["boundary"]:
                inside[c,] += n
    except Irregular as err:
        return dict(out, regular=False, reason=str(err))
    if any(side[k]+total[k] for k in set(side) | set(total)):
        raise ArithmeticError("signed side and trapezoid tables disagree")
    out.update(regular=True, verified=True, count=len(rows), exterior=sum(r["outside"] for r in rows),
               side=_table(side), total=_table(total), boundary=sum(r["boundary"] for r in rows))
    if not out["boundary"]:
        out.update(outside=_table(outside), inside_at_P=_table(inside))
    if details:
        out["trapezoids"] = rows
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--gap")
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        data = json.loads(raw, parse_float=F)
        if args.gap is not None:
            if not isinstance(data, dict):
                raise ValueError("expected an object")
            data["gap"] = args.gap
        print(json.dumps(check(data, args.details), indent=2, default=str))
    except (ValueError, OSError, ZeroDivisionError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
