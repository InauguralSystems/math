#!/usr/bin/env python3
"""Proof draft A149. Transfer the signed exterior count to four boundary vertices."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import sys

from bridge import _arc, _defect
from endpoint import cross, dot, sub, wraps
from itinerary import Irregular, _at
from raysweep import ZERO, _chart, _rays, check as exterior
from sight import _add, _rot, _step


def _bounds(conditions):
    """Closed range of w for affine inequalities b+mw >= 0."""
    lo, hi = None, None
    for b, m in conditions:
        if not m:
            if b < 0:
                return None
        elif m > 0:
            lo = -b/m if lo is None else max(lo, -b/m)
        else:
            hi = -b/m if hi is None else min(hi, -b/m)
    if lo is not None and hi is not None and lo > hi:
        return None
    return lo, hi


def _unit(b, m):
    return [(b, m), (1-b, -m)]


def _bases(poly, end, ray):
    for i, j in product(range(end, len(poly)-1), range(end)):
        dp, dr = sub(poly[i+1], poly[i]), sub(poly[j+1], poly[j])
        f, g = cross(ray, dp), cross(dr, ray)
        rhs = cross(ray, sub(poly[j], poly[i]))
        if not f and not g:
            if not rhs:
                raise Irregular("two base edges on one heading line")
            continue
        # f*p + g*r = rhs. Direction (-g,f) gives the positive determinant
        # with the extension coordinate and the transverse heading coordinate.
        p, r = (rhs/f, F(0)) if f else (F(0), rhs/g)
        a, b = _step(poly[i], dp, p), _step(poly[j], dr, r)
        da, db = _step(ZERO, dp, -g), _step(ZERO, dr, f)
        w, dw = sub(a, b), sub(da, db)
        l, dl = (dot(z, ray)/dot(ray, ray) for z in (w, dw))
        span = _bounds(_unit(p, -g)+_unit(r, f)+[(l, dl)])
        if span is None or max(l+dl*z for z in span) <= 0:
            continue
        s, q = _add(a, _rot(w)), _add(b, _rot(w))
        ds, dq = _add(da, _rot(dw)), _add(db, _rot(dw))
        yield span, (i+p, -g), (j+r, f), (l, dl), (s, ds), (q, dq)


def _lines(poly, path, shift):
    for k in range(len(poly)-1):
        edge = sub(poly[k+1], poly[k])
        z = sub(path[0], poly[k])
        # Affine coefficients in 1, base parameter and extension length.
        terms = z, path[1], shift
        normal = tuple(cross(edge, v) for v in terms)
        clock = tuple(dot(edge, v)/dot(edge, edge) for v in terms)
        yield k, normal, clock


def _singular(span, length, first, second, s, q):
    c, a, b = first
    f, d, e = second
    if c*d != f*a or c*e != f*b:
        return
    if not a and not b:
        if c:
            return
        c, a, b = second
    if not a and not b:
        if not c:
            raise Irregular("dependent edge constraints")
        return
    # Parameterize the common line in (w, extension), then clip to the edges.
    w, t = (-c/a, F(0)) if a else (F(0), -c/b)
    limits = [(w-span[0], -b), (span[1]-w, b), (t, a)]
    for x, y, z in (s, q):
        limits.extend(_unit(x+y*w+z*t, -y*b+z*a))
    feasible = _bounds(limits)
    if feasible is None:
        return
    lo, hi = feasible
    if lo is not None and hi is not None:
        mid = (lo+hi)/2
        if t+a*mid <= 0 or length[0]+length[1]*(w-b*mid) <= 0:
            return
    raise Irregular("singular four-edge intersection")


def _hits(poly, end, ray, ratio):
    n = len(poly)-1
    left, right = (_step(ZERO, _rot(ray), u) for u in (ratio, 1-ratio))
    for span, pc, rc, length, path_s, path_q in _bases(poly, end, ray):
        for (i, first, sc), (j, second, qc) in product(
                _lines(poly, path_s, left), _lines(poly, path_q, right)):
            c, a, b = first
            f, d, e = second
            det = a*e-b*d
            if not det:
                _singular(span, length, first, second, sc, qc)
                continue
            w, extension = (b*f-e*c)/det, (d*c-a*f)/det
            if not (span[0] <= w <= span[1] and extension > 0):
                continue
            size = length[0]+length[1]*w
            if size <= 0:
                continue
            x, y = (v[0]+v[1]*w+v[2]*extension for v in (sc, qc))
            if not (0 <= x <= 1 and 0 <= y <= 1):
                continue
            p, r = pc[0]+pc[1]*w, rc[0]+rc[1]*w
            if not 0 < r < end:
                continue
            s, q = (i+x) % n, (j+y) % n
            pole = _at(poly, r)
            if wraps([sub(z, pole) for z in _arc(poly, end, p)]) != 1:
                continue
            pair = _defect(poly, r, p % n, s, None), _defect(poly, r, s, q, None)
            if not any(pair):
                continue
            if not all(t % 1 for t in (p, s, q, r)):
                raise Irregular("selected hit at a vertex")
            t = extension/size
            yield dict(pair=pair, sign=1 if det > 0 else -1, clocks=(p, s, q, r),
                       a=1+ratio*t, d=1+(1-ratio)*t)


def check(data, details=False):
    poly, end = _chart(data)
    raw = data.get("ratios")
    if not isinstance(raw, list) or not raw or any(type(r) not in (int, str) for r in raw):
        raise ValueError("supply nonempty integer or rational ratios")
    try:
        ratios = list(map(F, raw))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid ratio") from exc
    if min(ratios) < 0 or max(ratios) > 1:
        raise ValueError("ratios must be between zero and one")
    if any(x == 0 and y < 0 for x, y in _rays(data)):
        raise ValueError("use angles strictly below 270 degrees")
    rows = []
    for outside in exterior(data)["rays"]:
        ray = outside["ray"]
        expected = {value["pair"]: value["direct"] for value in outside["degrees"]}
        table = []
        for ratio in ratios:
            hits = list(_hits(poly, end, ray, ratio))
            direct = Counter()
            for hit in hits:
                direct[hit["pair"]] += hit["sign"]
            keys = sorted(expected.keys() | direct.keys())
            if any(direct[k] != expected.get(k, 0) for k in keys):
                raise ArithmeticError(f"exterior and boundary degrees disagree on {ray} at {ratio}")
            item = dict(ratio=ratio, contacts=len(hits), degrees=[
                dict(pair=k, exterior=expected.get(k, 0), boundary=direct[k]) for k in keys])
            if details:
                item["hits"] = hits
            table.append(item)
        rows.append(dict(ray=ray, comparisons=table))
    return dict(status="Proof draft", gap=data["gap"], rays=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (Irregular, ValueError, ArithmeticError, OSError) as exc:
        print(f"rectdegree: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
