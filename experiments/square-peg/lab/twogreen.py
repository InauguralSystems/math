#!/usr/bin/env python3
"""Proof draft A114 / L137. Recover signed contact degrees by area reciprocity."""
import argparse
from fractions import Fraction as F
from itertools import count, pairwise, product
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import cross, dot, point, sub
from packing import _clip
from prism import _join
from strip import _triangles


UNIT = [(F(x), F(y)) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]


def _box(data):
    if not isinstance(data, list) or len(data) != 2:
        raise ValueError("a box needs lower left and upper right points")
    (a, b), (c, d) = map(point, data)
    if a >= c or b >= d:
        raise ValueError("box sides must have positive length")
    return [(a, b), (c, b), (c, d), (a, d)]


def _complete(x, y, model, inverse=False):
    dx, dy = sub(y, x)
    if model == "side":
        return (y[0]-dy, y[1]+dx), (x[0]-dy, x[1]+dx)
    u, v = _join(x, y, F(1, 2))
    p, r = (u+dy/2, v-dx/2), (u-dy/2, v+dx/2)
    return (r, p) if inverse else (p, r)


def _edges(path):
    return list(pairwise(path+path[:1]))


def _area(path):
    return sum((cross(a, b) for a, b in _edges(path)), F(0))/2


def _cut(cell, region, target):
    for a, b in _edges(region):
        values = [cross(sub(b, a), sub(target(z), a)) for z in cell]
        cell = _clip(cell, values)
        if not cell:
            break
    return cell


def _on_box(z, box):
    return any(z[i] in (box[0][i], box[2][i]) for i in (0, 1))


def _maps(e, f, model, inverse=False):
    def images(z):
        return _complete(_join(*e, z[0]), _join(*f, z[1]), model, inverse)
    return (lambda z: images(z)[0]), (lambda z: images(z)[1])


def _jacobian(p):
    origin, left, _, right = map(p, UNIT)
    return cross(sub(left, origin), sub(right, origin))


def _projection(poly, box, gate, model):
    """On the product of original boundary edges, clip both missing corners."""
    total, clear = F(0), True
    for e, f in product(_edges(poly), repeat=2):
        p, r = _maps(e, f, model)
        cell = _cut(_cut(UNIT, box, p), gate, r)
        if any(_on_box(r(z), gate) for z in cell):
            clear = False
        total += _jacobian(p)*_area(cell)
    return total, clear


def _reciprocal(poly, box, gate, model):
    """On the product of box boundaries, test the inverse corners against triangles."""
    parts = [[poly[i] for i in tri] for tri in _triangles(poly)]
    rows = []
    for (i, e), (j, f) in product(enumerate(_edges(box)), enumerate(_edges(gate))):
        u, v = sub(e[1], e[0]), sub(f[1], f[0])
        kernel = -dot(u, v)/2 if model == "diagonal" else dot(u, v)-cross(u, v)
        if not kernel:
            continue
        x, y = _maps(e, f, model, True)
        if _jacobian(y) != kernel or abs(_jacobian(x)) != abs(kernel):
            raise ArithmeticError("inverse area mismatch")
        fraction = F(0)
        for a in parts:
            patch = _cut(UNIT, a, x)
            if patch:
                fraction += sum(_area(_cut(patch, b, y)) for b in parts)
        if not 0 <= fraction <= 1:
            raise ArithmeticError("overlap fraction out of range")
        rows.append(dict(edges=[i, j], kernel=kernel, fraction=fraction, term=kernel*fraction))
    return sum(v["term"] for v in rows), rows


def _degree(poly, box, gate, model):
    """Choose a regular observer in the box away from all projected cell edges."""
    edges = _edges(poly)
    (x, y), (w, h) = _join(box[0], box[2], F(1, 2)), sub(box[2], box[0])
    for k in count(3):
        o = (x+w/k, y+h/(k*k))
        hits = []
        for (i, e), (j, f) in product(enumerate(edges), repeat=2):
            p, r = _maps(e, f, model)
            a, b, _, c = map(p, UNIT)
            u, v, q = sub(b, a), sub(c, a), sub(o, a)
            det = cross(u, v)
            if not det:
                if not cross(q, u):
                    break
                continue
            z = (cross(q, v)/det, cross(u, q)/det)
            if not all(0 <= s <= 1 for s in z):
                continue
            if 0 in z or 1 in z:
                break
            other = r(z)
            if all(gate[0][t] < other[t] < gate[2][t] for t in (0, 1)):
                hits.append(dict(times=[i+z[0], j+z[1]], other=other, sign=1 if det > 0 else -1))
        else:
            return o, hits


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    poly = [tuple(F(z, scale) for z in p) for p in raw[:-1]]
    model = data.get("model")
    if orientation != "ccw" or model not in ("side", "diagonal"):
        raise ValueError("use a counterclockwise polygon and model side or diagonal")
    box, gate = _box(data.get("box")), _box(data.get("gate"))
    projected, clear = _projection(poly, box, gate, model)
    flux, rows = _reciprocal(poly, box, gate, model)
    if projected != flux:
        raise ArithmeticError("area reciprocity failed")
    out = dict(status="Proof draft", test="A114", lemma="L137", model=model, clear=clear,
               projected=projected, flux=flux, area=_area(box))
    if clear:
        o, hits = _degree(poly, box, gate, model)
        d = sum(v["sign"] for v in hits)
        if projected != d*out["area"]:
            raise ArithmeticError("degree mismatch")
        out.update(degree=d, observer=o)
        if details:
            out.update(hits=hits)
    if details:
        out.update(terms=rows)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon, model and two boxes as JSON, or -")
    parser.add_argument("--details", action="store_true", help="include edge terms and isolated hits")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F), args.details)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
