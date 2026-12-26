#!/usr/bin/env python3
"""Proof draft A151. Check the signed four-edge count for an outward translation."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import sys

from clocktrap import _pairs, _pieces, _side
from components import _polygon
from endpoint import cross, dot, sub
from itinerary import Irregular
from sight import _add, _line, _roots, _rot, _step


def _shift(w, direction):
    c, d = direction
    return c*w[0]+d*w[1], c*w[1]-d*w[0]


def opposite(v, r, area):
    """Swap to the other short side in the fixed-area rectangle."""
    w = sub(r, v)
    if w == (0, 0) or area <= 0:
        raise ValueError("use a nonzero base and positive area")
    step = _rot(w)
    factor = -F(1)*area/dot(w, w)
    return _step(r, step, factor), _step(v, step, factor)


def _hits(poly, edges, gap, direction):
    n = len(edges)
    for left, width, v0, r0, dv, dr in _pieces(poly, gap):
        w0, dw = sub(r0, v0), sub(dr, dv)
        if dw == (0, 0) and gap < 1:
            # Only omit when the forward arc is straight. Its hull has no height.
            if int(left) == int((left+width/2+gap) % n):
                continue
        for j, k in product(range(n), repeat=2):
            ds, dq = edges[j], edges[k]
            if dw == (0, 0) and not cross(w0, dv) and not cross(ds, dv):
                # A target on the very same line as the base is impossible.
                if not cross(sub(poly[j], v0), dv):
                    continue
            # Q-S = R-V is linear in the base clock and both target edge clocks.
            path = _line((ds, dw, sub((0, 0), dq)), sub(sub(poly[k], poly[j]), w0))
            if path is None:
                continue
            start, speed, lo, hi = path
            start[0], start[1] = start[1], start[0]
            speed[0], speed[1] = speed[1], speed[0]

            def vectors(offset):
                x, y, _ = (u+offset*b for u, b in zip(start, speed))
                w = _step(w0, dw, x)
                diff = sub(_step(poly[j], ds, y), _step(v0, dv, x))
                return _add(diff, _rot(w)), _shift(w, direction)

            e, m = vectors(0)
            e1, m1 = vectors(1)
            de, dm = sub(e1, e), sub(m1, m)
            coeffs = cross(de, dm), cross(de, m)+cross(e, dm), cross(e, m)
            if not any(coeffs):
                # A formal solution with S=V and Q=R has negative parameter.
                f, g, h = dot(de, dm), dot(e, dm)+dot(de, m), dot(e, m)
                test = [lo, hi]
                if f < 0 and lo < -g/(2*f) < hi:
                    test.append(-g/(2*f))
                if max(f*z*z+g*z+h for z in test) < 0:
                    continue
                raise Irregular("translation condition identically zero")
            for a in _roots(*coeffs):
                if not lo <= a <= hi:
                    continue
                x, y, z = [u+a*b for u, b in zip(start, speed)]
                disp, shift = vectors(a)
                t = dot(disp, shift)/dot(shift, shift)
                if not t:
                    raise Irregular("square at the prescribed gap")
                if t < 0:
                    continue
                if not all(0 < u < 1 for u in (x, y, z)):
                    raise Irregular("translated contact at a vertex")
                pc, sc, qc = left+width*x, j+y, k+z
                rc = (pc+gap) % n
                pair = _pairs(poly, pc, sc, qc, rc)
                if pair != ((0, 0), (0, 0)):
                    continue
                delta = _step(sub((0, 0), _rot(dw)), _shift(dw, direction), t)
                jac = cross(ds, _add(dv, delta))*cross(dq, shift)
                jac -= cross(ds, shift)*cross(dq, _add(dr, delta))
                if not jac:
                    raise Irregular("singular selected contact")
                clocks = (pc, sc, qc, rc)
                order = "".join(sorted("VSQR", key=lambda label: (clocks["VSQR".index(label)]-pc) % n))
                v, r = _step(v0, dv, x), _step(r0, dr, x)
                s, q = _step(poly[j], ds, y), _step(poly[k], dq, z)
                area = cross(sub(s, v), sub(r, v))
                if not direction[0]:
                    if opposite(v, r, area) != (q, s) or opposite(q, s, area) != (v, r):
                        raise ArithmeticError("fixed-area involution failed")
                yield dict(clocks=clocks, order=order, t=t, area=area, sign=1 if jac > 0 else -1)


def _params(data):
    for key in ("gaps", "directions"):
        if not isinstance(data.get(key), list) or not data[key]:
            raise ValueError(f"supply nonempty {key}")

    def number(v):
        if type(v) not in (int, str):
            raise ValueError("use integers or rational strings")
        try:
            return F(v)
        except (ZeroDivisionError, ValueError) as exc:
            raise ValueError("invalid rational") from exc

    directions = []
    for raw in data["directions"]:
        if not isinstance(raw, list) or len(raw) != 2:
            raise ValueError("give each direction as [c,d]")
        c, d = map(number, raw)
        if d < 0 or not (c or d):
            raise ValueError("give nonzero directions with d >= 0")
        directions.append((c, d))
    return list(map(number, data["gaps"])), directions


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a positive traversal")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    edges = [sub(b, a) for a, b in pairwise(poly)]
    gaps, directions = _params(data)
    if not 0 < min(gaps) <= max(gaps) < len(edges):
        raise ValueError("use gaps strictly between zero and the edge count")
    rows = []
    for gap in gaps:
        count = sum(sign for key, sign in _side(poly, gap, edges)
                    if key == ((0, 0), (0, 0)))
        probes = []
        for direction in directions:
            hits = list(_hits(poly, edges, gap, direction))
            orders = Counter()
            for hit in hits:
                orders[hit["order"]] += hit["sign"]
            degree = sum(orders.values())
            if degree != -count:
                raise ArithmeticError(f"signed side comparison failed at {gap}, {direction}")
            item = dict(direction=direction, degree=degree, contacts=len(hits),
                        orders=dict(sorted(orders.items())))
            if details:
                item["hits"] = hits
            probes.append(item)
        if any(Counter(p["orders"]) != Counter(probes[0]["orders"]) for p in probes[1:]):
            raise ArithmeticError("degree changed within a cyclic order")
        rows.append(dict(gap=gap, side=count, probes=probes))
    return dict(status="Proof draft", readings=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (Irregular, ValueError, ArithmeticError, OSError) as exc:
        print(f"sidefan: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
