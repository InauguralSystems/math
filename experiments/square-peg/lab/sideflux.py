#!/usr/bin/env python3
"""Proof draft A115 / L138. Compare a gated side degree with the two-box flux."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from math import isqrt
from pathlib import Path
import sys

from bridge import _arc, _defect, _first
from components import _polygon
from endpoint import cross, direct_winding, dot, point, sub
from itinerary import Irregular, _at
from sight import _hits as _face_hits
from prism import _join
from sight import _loc, _rot, _step, _target
from strip import _triangles
from twogreen import UNIT, _area, _box, _cut, _edges, _jacobian, _on_box


def _face_det(poly, hit):
    """det D(p(z)-K, W_t-O) in (x,y,z,t) order for K=A=R or K=H."""
    x, y, z = hit["times"]
    t = hit["fraction"]
    u, v, w = (sub(poly[int(a)+1], poly[int(a)]) for a in (x, y, z))
    zero = (0, 0)
    # The two row blocks have columns (a,b,w,0) and (alpha,beta,0,drift).
    a = sub(zero, _target(u, zero, hit["face"]))
    b = sub(zero, _target(zero, v, hit["face"]))
    alpha = _step(u, _rot(u), -t)
    beta = _step(zero, _rot(v), t)
    drift = _rot(sub(_at(poly, y), _at(poly, x)))
    # Laplace expansion along the first two rows. Only minors 13 and 23 survive.
    return cross(b, w)*cross(alpha, drift) - cross(a, w)*cross(beta, drift)


def _signed_count(poly, o, face="H"):
    """Count each regular incidence by its exact orientation, retaining zeros.

    With observer residuals first, the oriented root curve crosses the mixed
    region at H with entry sign sign(d delta(H)), and at A with entry sign
    -sign(d delta(R)). Eliminating z from p(z)-K contributes a minus against
    the inward coordinate, for either K. Thus the entry counts are -H and
    +A, so the two face degrees in these conventions agree label by label.
    """
    if face not in ("H", "A"):
        raise ValueError("face must be H or A")
    counts = Counter()
    for hit in _face_hits(poly, o, face):
        det = _face_det(poly, hit)
        if not det:
            raise Irregular("singular face incidence")
        counts[hit["labels"]] += 1 if det > 0 else -1
    return counts


def _slider(x, y, t):
    return _step(x, _rot(sub(y, x)), t)


def _inverse(p, x, t):
    return _step(x, _rot(sub(x, p)), 1/t)


def _bounds(edges, z, vertices):
    """Center squared distance and two bounds over the convex hull of vertices."""
    d2, low, high = [], [], []
    for a, b in edges:
        v = sub(b, a)

        def offset(q):
            u = dot(sub(q, a), v)/dot(v, v)
            return sub(q, _join(a, b, min(1, max(0, u))))

        n = offset(z)
        d = dot(n, n)
        d2.append(d)
        # Projection along the separating normal at the nearest edge point.
        margin = min(d+dot(n, sub(q, z)) for q in vertices)
        low.append(max(F(0), margin)**2/d if d else F(0))
        # Squared distance to each segment is convex.
        high.append(max(dot(w, w) for w in map(offset, vertices)))
    return min(d2), min(low), min(high)


def _in_band(h2, r2, band):
    """Strict comparison of sqrt(h2)/(sqrt(h2)+sqrt(r2)) with rational ends."""
    a, b = band
    return (1-a)**2*h2 > a*a*r2 and (1-b)**2*h2 < b*b*r2


def _balance(h2, r2):
    """Exact q for a strict mixed root, as a fraction or one radical."""
    ratio = r2/h2
    a, b = isqrt(ratio.numerator), isqrt(ratio.denominator)
    if a*a == ratio.numerator and b*b == ratio.denominator:
        return F(b, a+b)
    return f"1/(1+sqrt({ratio}))"


def _labels(poly, o, b, c, r, h):
    """Changes of lifted angle in turns at exterior R and boundary X."""
    xy = _arc(poly, b, c)
    to_h = _arc(poly, c, _first(poly, h, xy[-1]))+[h]
    return (direct_winding(xy, r), direct_winding(to_h, r),
            _defect(poly, b, c, None, h), _defect(poly, b, c, None, o))


def _hits(poly, box, gate, o, t, band, details):
    edges = _edges(poly)
    closed = poly + poly[:1]
    for (i, e), (j, f) in product(enumerate(edges), repeat=2):
        def x(z):
            return _join(*e, z[0])

        def y(z):
            return _join(*f, z[1])

        def w(z):
            return _slider(x(z), y(z), t)

        cell = _cut(_cut(UNIT, box, w), gate, x)
        if not cell:
            continue
        det = _jacobian(w)
        if not det or any(_on_box(x(z), gate) or 0 in z or 1 in z for z in cell):
            raise ValueError(f"uncleared gate, edge endpoint or singular map on edge pair {i},{j}")
        # A nonsingular cell clipped only by B must cover B once.
        sign = 1 if det > 0 else -1
        if det*_area(cell) != sign*_area(box):
            raise ArithmeticError("projected area mismatch")
        a, b, _, c = map(w, UNIT)
        u, v, q = sub(b, a), sub(c, a), sub(o, a)
        z = cross(q, v)/det, cross(u, q)/det
        X, Y = x(z), y(z)
        if w(z) != o or _inverse(o, X, t) != Y or not all(0 < s < 1 for s in z):
            raise ArithmeticError("failed inverse reconstruction")
        times = (i+z[0], j+z[1])
        R, H = _target(X, Y, "A"), _target(X, Y, "H")
        rs, hs = _loc(closed, R), _loc(closed, H)
        mixed = (rs, hs) == (-1, 1)
        hit = dict(times=times, sign=sign, X=X, Y=Y, R=R, H=H, mixed=mixed,
                   R_location=rs, H_location=hs)
        if mixed:
            r, rlo, rhi = _bounds(edges, R, [_target(x(v), y(v), "A") for v in cell])
            h, hlo, hhi = _bounds(edges, H, [_target(x(v), y(v), "H") for v in cell])
            labels = _labels(closed, o, *times, R, H)
            uniform = (min(hlo, rlo) > 0 and _in_band(hlo, rhi, band)
                       and _in_band(hhi, rlo, band))
            hit.update(H_squared=h, R_squared=r, q=_balance(h, r), in_band=_in_band(h, r, band),
                       box_certified=uniform, labels=labels,
                       passes=(not any(labels[:2]), not any(labels[2:])))
            if details:
                hit.update(box_H_squared_bounds=(hlo, hhi), box_R_squared_bounds=(rlo, rhi))
        yield hit


def _flux(poly, box, gate, t):
    parts = [[poly[i] for i in tri] for tri in _triangles(poly)]
    for (i, e), (j, f) in product(enumerate(_edges(box)), enumerate(_edges(gate))):
        u, v = sub(e[1], e[0]), sub(f[1], f[0])
        kernel = t*dot(u, v)-cross(u, v)
        if not kernel:
            continue

        def x(z):
            return _join(*f, z[1])

        def y(z):
            return _inverse(_join(*e, z[0]), x(z), t)

        if t*t*_jacobian(y) != kernel:
            raise ArithmeticError("wrong kernel sign or scale")
        fraction = F(0)
        for a in parts:
            patch = _cut(UNIT, a, x)
            if patch:
                fraction += sum(_area(_cut(patch, b, y)) for b in parts)
        if not 0 <= fraction <= 1:
            raise ArithmeticError("occupancy fraction out of range")
        length = sum(map(abs, u))*sum(map(abs, v))
        yield dict(edges=[i, j], kernel=kernel, product_length=length,
                   fraction=fraction, term=kernel*fraction)


def check(data, details=False, faces=False):
    raw, scale, direction = _polygon(data, None)
    if direction != "ccw":
        raise ValueError("supply a counterclockwise polygon")
    poly = [tuple(F(z, scale) for z in p) for p in raw[:-1]]
    box, gate = _box(data.get("box")), _box(data.get("gate"))
    o = point(data.get("observer"))
    if not all(box[0][k] < o[k] < box[2][k] for k in (0, 1)):
        raise ValueError("observer must be strictly inside the box")
    if _loc(poly + poly[:1], o) != 1 or any(
            _cut(UNIT, box, lambda z: _join(*e, z[0])) for e in _edges(poly)):
        raise ValueError("the closed observer box must be strictly inside the polygon")
    if any(_on_box(v, gate) for v in poly):
        raise ValueError("gate supporting lines must avoid polygon vertices")
    t = point([data.get("t"), 0])[0]
    band = point(data.get("band"))
    if not 0 < t < 1 or not 0 < band[0] < band[1] < 1:
        raise ValueError("require 0 < t < 1 and 0 < lower < upper < 1")
    hits = list(_hits(poly, box, gate, o, t, band, details))
    degree = sum(h["sign"] for h in hits)
    terms = list(_flux(poly, box, gate, t))
    flux = sum(row["term"] for row in terms)
    area = _area(box)
    if flux != degree*area:
        raise ArithmeticError("degree and area flux disagree")
    localized = bool(hits) and all(h.get("box_certified") for h in hits)
    out = dict(status="Proof draft", test="A115", lemma="L138", t=t, band=band,
               degree=degree, area=area, flux=flux, comparison=True, hits=hits,
               localized=localized, scope="One gated term at fixed t. No global parity inference.")
    if degree:
        # Axis-aligned box normals give absolute kernel at most one per unit length pair.
        inside = sum(v["product_length"]*v["fraction"] for v in terms if degree*v["kernel"] > 0)
        outside = sum(v["product_length"]*(1-v["fraction"]) for v in terms if degree*v["kernel"] < 0)
        if min(inside, outside) < abs(flux):
            raise ArithmeticError("insufficient angular product length")
        out.update(interior_product_length=inside, exterior_product_length=outside)
    if details:
        out["terms"] = terms
    if faces:
        closed = poly + poly[:1]
        a, h = (_signed_count(closed, o, face) for face in ("A", "H"))
        if a != h:
            raise ArithmeticError("signed face degrees disagree")
        out["faces"] = [dict(labels=k, R=a[k], H=h[k]) for k in sorted(a.keys() | h.keys())]
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon, observer, t, band, box and gate in JSON, or -")
    parser.add_argument("--details", action="store_true", help="include the box-edge flux terms")
    parser.add_argument("--faces", action="store_true", help="compare both signed face tables at O")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F), args.details, args.faces)
    except (OSError, ValueError, Irregular) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
