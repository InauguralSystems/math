#!/usr/bin/env python3
"""Proof draft A116 / L139. Exact four-depth Jacobian and inverse edge calculation."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from math import isqrt, prod
from pathlib import Path
import sys

from bridge import _arc, _first
from components import _polygon
from endpoint import cross, direct_winding, dot, point, sub
from prism import _join
from sight import _loc, _rot, _step

ORDER = "XYHR"
SIGNS = (-1, 1, 1, -1)


def _sqrt(a):
    n, d = isqrt(a.numerator), isqrt(a.denominator)
    return F(n, d) if n*n == a.numerator and d*d == a.denominator else None


def _corners(o, z, t):
    x = _step(o, _rot(z), -t)
    y = _step(x, z, 1)
    h = _step(y, _rot(z), 1)
    r = _step(x, _rot(z), 1)
    return x, y, h, r


def _nearest(poly, p, sign):
    candidates = []
    for i, (a, b) in enumerate(pairwise(poly)):
        e = sub(b, a)
        k = dot(sub(p, a), e)/dot(e, e)
        w = sub(p, _join(a, b, min(1, max(0, k))))
        candidates.append((dot(w, w), i, k, w))
    candidates.sort()
    d2, i, k, w = candidates[0]
    if not d2:
        raise ValueError("corner on trace")
    if d2 == candidates[1][0] or not 0 < k < 1:
        raise ValueError("tied nearest edges or nearest vertex")
    if _loc(poly, p) != sign:
        raise ValueError("expected X,R outside and Y,H inside")
    return d2, i, w


def _labels(poly, o, corners):
    x, y, h, r = corners

    def path(a, b):
        # Interior rays followed by a boundary arc stay in the closed disk.
        i, j = (_first(poly, p, poly[0]) for p in (a, b))
        return [a]+_arc(poly, i, j)+[b]

    oy, yh = path(o, y), path(y, h)
    return (direct_winding(oy, r), direct_winding(yh, r),
            direct_winding(yh, x), direct_winding(oy[::-1], x))


def _det(rows):
    a, b, c = rows
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def _evaluate(poly, o, z, t, details):
    if not 0 < t < 1:
        raise ValueError("require 0 < t < 1")
    corners = _corners(o, z, t)
    d2, edges, offsets = zip(*(_nearest(poly, p, sign) for p, sign in zip(corners, SIGNS)))
    z2 = dot(z, z)
    cols = [_corners((0, 0), e, t) for e in ((1, 0), (0, 1))]
    cols.append([sub((0, 0), _rot(z))]*4)
    # Each rational row is grad(log depth) in (z1, z2, t).
    rows = [tuple(dot(w, col[i])/d2[i] for col in cols) for i, w in enumerate(offsets)]
    reduced = [tuple(a-b for a, b in zip(row, rows[3])) for row in rows[:3]]
    coefficient = _det(reduced)
    minors = [_det(rows[:i]+rows[i+1:]) for i in range(4)]
    if coefficient != -minors[0]+minors[1]-minors[2]+minors[3]:
        raise ArithmeticError("oriented minor expansion disagrees")
    squares = [m*m*prod(d2)/d2[i] for i, m in enumerate(minors)]
    if any(q > k*z2 for q, k in zip(squares, (4, 2, 2, 4))):
        raise ArithmeticError("three-depth determinant bound failed")
    # J = coefficient * product(xi), also when individual depths are irrational.
    sign = int(coefficient > 0)-int(coefficient < 0)
    out = dict(z=z, t=t, corners=dict(zip(ORDER, corners)), edges=edges, depths_squared=d2,
               labels=_labels(poly, o, corners), coefficient=coefficient, sign=sign,
               side_squared=z2, determinant_times_s4_squared=coefficient**2*prod(d2),
               bound_verified=True)
    depths = [_sqrt(a) for a in d2]
    if None not in depths:
        s = sum(depths)
        xi = [a/s for a in depths]
        mean = [sum(q*v for q, v in zip(xi, col)) for col in zip(*rows)]
        matrix = [tuple(q*(v-m) for v, m in zip(row, mean)) for q, row in zip(xi[:3], rows[:3])]
        jac = _det(matrix)
        if jac != coefficient*prod(xi) or jac**2*s**6 > 4*z2:
            raise ArithmeticError("normalized Jacobian mismatch")
        out.update(xi=xi, determinant=jac)
    else:
        # The sum s of positive square roots need not lie in a quadratic field.
        out.update(s_terms=[f"sqrt({a})" for a in d2],
                   determinant=f"({coefficient})*sqrt({prod(d2)})/s^4")
    if details:
        out.update(log_rows=rows, minors_squared=squares)
    return out


def _line(rows):
    """Reduce four linear equations in five unknowns to an affine line."""
    pivots = []
    for j in range(5):
        k = len(pivots)
        pivot = next((i for i in range(k, 4) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[k], rows[pivot] = rows[pivot], rows[k]
        rows[k] = [a/rows[k][j] for a in rows[k]]
        for i in range(4):
            if i != k:
                rows[i] = [a-rows[i][j]*b for a, b in zip(rows[i], rows[k])]
        pivots.append(j)
    if len(pivots) != 4:
        raise ValueError("inverse requires four independent edge constraints")
    free, = set(range(5))-set(pivots)
    base, vel = [F(0)]*5, [F(0)]*5
    vel[free] = F(1)
    for row, j in zip(rows, pivots):
        base[j], vel[j] = row[-1], -row[free]
    return base, vel


def _roots(a, b, c):
    if not a:
        if b:
            return [-c/b]
        if not c:
            raise ValueError("inverse constraint vanishes on a whole line")
        return []
    disc = b*b-4*a*c
    if disc < 0:
        return []
    d = _sqrt(disc)
    if d is None:
        raise ValueError("inverse requires rational quadratic roots")
    return sorted({(-b-d)/(2*a), (-b+d)/(2*a)})


def _inverse(poly, o, edges, target, details):
    # Unknowns are z, d = X-O, and k multiplying the given four depths.
    rows = []
    for i, (j, sign, q) in enumerate(zip(edges, SIGNS, target)):
        a, b = poly[j:j+2]
        e = sub(b, a)
        n = tuple(sign*x for x in _rot(e))
        length = _sqrt(dot(e, e)*q)
        if length is None:
            raise ValueError("inverse requires rational edge length times target depth")
        cols = [dot(n, _corners((0, 0), v, 0)[i]) for v in ((1, 0), (0, 1))]
        rows.append([*cols, *n, -length, dot(n, sub(a, o))])
    base, vel = _line(rows)
    z0, d0, vz, vd = base[:2], base[2:4], vel[:2], vel[2:4]
    roots = _roots(dot(vz, vd), dot(z0, vd)+dot(d0, vz), dot(z0, d0))
    answers = []
    for u in roots:
        x, y, dx, dy, k = [a+u*b for a, b in zip(base, vel)]
        z = (x, y)
        if not dot(z, z) or k <= 0:
            continue
        t = -dot((dx, dy), _rot(z))/dot(z, z)
        if not 0 < t < 1:
            continue
        try:
            result = _evaluate(poly, o, z, t, details)
        except ValueError:
            continue  # Fails the strict sign or unique nearest edge requirements.
        if result["edges"] != edges:
            continue
        if result["depths_squared"] != tuple(k*k*q for q in target):
            raise ArithmeticError("inverse depth mismatch")
        answers.append(dict(result, multiplier=k))
    return answers


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("supply a counterclockwise polygon")
    poly = [tuple(F(v, scale) for v in p) for p in raw]
    o = point(data.get("observer"))
    if _loc(poly, o) != 1:
        raise ValueError("observer must be strictly inside")
    out = dict(status="Proof draft", test="A116", lemma="L139", order=ORDER)
    if "z" in data or "t" in data:
        if "edges" in data or "depths_squared" in data:
            raise ValueError("supply either a sample or an inverse target")
        z, t = point(data.get("z")), point([data.get("t"), 0])[0]
        sample = _evaluate(poly, o, z, t, details)
        out.update(sample=sample)
        edges, target = sample["edges"], sample["depths_squared"]
    else:
        edges, target = data.get("edges"), data.get("depths_squared")
        if not isinstance(edges, list) or len(edges) != 4 or not all(
                type(i) is int and 0 <= i < len(poly)-1 for i in edges):
            raise ValueError("supply four valid edge indices")
        if not isinstance(target, list) or len(target) != 4:
            raise ValueError("supply four positive squared depths")
        edges, target = tuple(edges), tuple(point([v, 0])[0] for v in target)
        if min(target) <= 0:
            raise ValueError("squared depths must be positive")
    out["inverse"] = _inverse(poly, o, edges, target, details)
    if "sample" in out and not any(r["z"] == z and r["t"] == t for r in out["inverse"]):
        raise ArithmeticError("sample missing from inverse")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon, observer and sample or inverse target JSON, or -")
    parser.add_argument("--details", action="store_true", help="include log gradients and squared minors")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        report = check(json.loads(raw, parse_float=F), args.details)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, default=str, indent=2))


if __name__ == "__main__":
    main()
