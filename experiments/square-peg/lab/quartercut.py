#!/usr/bin/env python3
"""Proof draft A127 / L150. A quarter-turn and a pair of boundary corners."""
import argparse
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import cross, dot, point, sub
from itinerary import Irregular
from orders import _multiplicity
from search import search
from sight import _loc, _rot, _step
from smallturn import _triangles


def _pairs(poly, z):
    """B,C on the boundary with C=B+iz. A=B-z and D=C-z."""
    v = _rot(z)
    for (i, (p, q)), (j, (r, s)) in product(enumerate(pairwise(poly)), repeat=2):
        a, b = sub(q, p), sub(s, r)
        rhs = sub(sub(r, p), v)
        det = cross(a, b)
        if not det:
            if not cross(a, rhs):
                t, u = (dot(w, a)/dot(a, a) for w in (rhs, sub(sub(s, p), v)))
                if max(t, u) >= 0 and min(t, u) <= 1:
                    raise Irregular("nontransverse translated edges")
            continue
        t, u = cross(rhs, b)/det, cross(rhs, a)/det
        if not 0 <= t <= 1 or not 0 <= u <= 1:
            continue
        if t in (0, 1) or u in (0, 1):
            raise Irregular("pair meets an edge endpoint")
        B, C = _step(p, a, t), _step(r, b, u)
        if sub(C, B) != v:
            raise ArithmeticError("incorrect pair displacement")
        x, y = _loc(poly, sub(B, z)), _loc(poly, sub(C, z))
        if not x or not y:
            raise Irregular("a triangle is on the sector boundary")
        yield (i+t, j+u), x, y


def _sector(poly, length, direction, triangles, details):
    z = tuple(length*x for x in direction)
    end = _rot(z)
    triples = {1: [], -1: []}
    pairs = {1: [], -1: []}
    mixed = []
    for times, (a, b, _, _), side, _ in triangles:
        w = sub(b, a)
        left, right = cross(z, w), cross(w, end)
        if left >= 0 and right >= 0:
            if not left or not right:
                raise Irregular("a triangle is on the sector boundary")
            triples[side].append(times)
    for times, a, d in _pairs(poly, z):
        if a == d:
            pairs[a].append(times)
        else:
            mixed.append(times)
    out = dict(direction=direction, regular=True, mixed=len(mixed))
    for side, label in ((1, "interior"), (-1, "exterior")):
        n, m = len(triples[side]), len(pairs[side])
        counts = dict(triangles=n, pairs=m, total_parity=(n+m) % 2)
        if details:
            counts.update(abc=triples[side], bc=pairs[side])
        out[label] = counts
    if out["interior"]["total_parity"] != out["exterior"]["total_parity"]:
        raise ArithmeticError("two-sided parity mismatch")
    return out


def _audit(poly, length, parity):
    found = search(dict(polygon=poly[:-1]))
    if not found["finite_list_complete"]:
        raise Irregular("continuous family in direct square search")
    total, number = 0, 0
    for row in found["squares"]:
        size = F(row["side_squared"])
        if size == length**2:
            raise ArithmeticError("unreported square on the cut")
        if size > length**2:
            total += _multiplicity(poly[:-1], row)
            number += 1
    if parity != total % 2:
        raise ArithmeticError("independent larger-square parity disagrees")
    return dict(larger=number, parity=total % 2)


def check(data, compare=False, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise traversal")
    poly = [tuple(F(z, scale) for z in p) for p in raw]
    length = point([data.get("length"), 0])[0]
    if length <= 0:
        raise ValueError("positive length required")
    starts = data.get("directions", [[1, 0]])
    if not isinstance(starts, list) or not starts:
        raise ValueError("give at least one direction")
    directions = [point(v) for v in starts]
    if any(dot(v, v) != 1 for v in directions):
        raise ValueError("directions must be rational unit vectors")
    out = dict(status="Proof draft", test="A127", lemma="L150", length=length)
    try:
        triangles = list(_triangles(poly, length, include_interior=True))
    except Irregular as ex:
        return dict(out, regular=False, reason=str(ex))
    rows = []
    for z in directions:
        try:
            rows.append(_sector(poly, length, z, triangles, details))
        except Irregular as ex:
            rows.append(dict(direction=z, regular=False, reason=str(ex)))
    out.update(sectors=rows, regular=all(r["regular"] for r in rows))
    values = {r["interior"]["total_parity"] for r in rows if r["regular"]}
    if not values:
        return out
    if len(values) != 1:
        raise ArithmeticError("sector parities disagree")
    parity, = values
    out.update(larger_parity=parity, larger_square_forced=bool(parity))
    if compare:
        try:
            direct = _audit(poly, length, parity)
        except Irregular as ex:
            return dict(out, comparison=None, reason=str(ex))
        out.update(comparison=True, catalog=direct)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--length", help="override the side length by a positive rational")
    parser.add_argument("--details", action="store_true", help="show contact clocks")
    parser.add_argument("--compare", action="store_true", help="enumerate larger squares")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        data = json.loads(raw, parse_float=F)
        if args.length is not None:
            if not isinstance(data, dict):
                raise ValueError("expected a JSON object")
            data["length"] = args.length
        report = check(data, args.compare, args.details)
    except (ValueError, OSError) as ex:
        parser.error(str(ex))
    print(json.dumps(report, indent=2, default=str))


if __name__ == "__main__":
    main()
