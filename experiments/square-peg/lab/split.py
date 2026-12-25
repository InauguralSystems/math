#!/usr/bin/env python3
"""Proof draft A82 / L105. Split right-angle contacts at fixed pivots."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
import sys

from components import _polygon
from endpoint import cross, direct_winding, dot, intersects, point, sub
from itinerary import _at


def _plus(a, b):
    return a[0]+b[0], a[1]+b[1]


def _rot(d, sign=1):
    return -sign*d[1], sign*d[0]


def _side(poly, z):
    if any(intersects(p, q, z, z) for p, q in pairwise(poly)):
        return 0
    return 1 if direct_winding(poly[:-1], z) else -1


def _excluded(poly, a, b):
    for sign in (1, -1):
        v = _rot(sub(b, a), sign)
        if all(_side(poly, _plus(p, v)) >= 0 for p in (a, b)):
            return False
    return True


def _choose(poly):
    n = len(poly)-1

    def length2(pair):
        d = sub(poly[pair[0]], poly[pair[1]])
        return dot(d, d)

    i, j = max(combinations(range(n), 2), key=length2)
    for _ in range(2):
        v, d = poly[i], sub(poly[j], poly[i])
        sq = dot(d, d)
        x = [dot(d, sub(p, v))/sq for p in poly]
        y = [cross(d, sub(p, v))/sq for p in poly]
        for k in range(n):
            if k not in (i, j) and not y[k]:
                return sorted([F(i), F(j), F(k)]), "line"
            if y[k]*y[k+1] < 0:
                return sorted([F(i), F(j), k+y[k]/(y[k]-y[k+1])]), "line"

        half = F(1, 2)
        if min(max(y), -min(y)) == half:
            top, bottom = y.index(half), y.index(-half)
            if x[top] == half:
                return [i, bottom, j, top], "square"
            i, j = bottom, top
            continue
        sign = 1 if max(y) >= -min(y) else -1
        for k in range(n):
            if x[k] == half and sign*y[k] > 0:
                return sorted([F(i), F(j), F(k)]), "bisector"
            if (x[k]-half)*(x[k+1]-half) < 0:
                t = (half-x[k])/(x[k+1]-x[k])
                if sign*(y[k]+t*(y[k+1]-y[k])) > 0:
                    return sorted([F(i), F(j), k+t]), "bisector"
    raise ArithmeticError("diameter choice failed")


def _arc(poly, start, end):
    n = len(poly)-1
    end = start + (end-start) % n
    return ([_at(poly, start)] + [poly[i % n] for i in range(int(start)+1, int(end)+1)
                                 if i < end] + [_at(poly, end)])


def _cuts(a, b, path):
    """Segment fractions at every hit, retaining both ends of overlaps."""
    delta = sub(b, a)
    for c, d in pairwise(path):
        if not intersects(a, b, c, d):
            continue
        edge = sub(d, c)
        det = cross(delta, edge)
        if det:
            yield cross(sub(c, a), edge)/det
        else:
            lo, hi = sorted(dot(sub(z, a), delta)/dot(delta, delta) for z in (c, d))
            yield max(lo, F(0))
            yield min(hi, F(1))


def _mix(a, b, s):
    return tuple(x+s*(y-x) for x, y in zip(a, b))


def _rectangle(target, arc):
    """Residual arc(v) - target(u), positive rectangle with u first."""
    loop = ([sub(arc[0], p) for p in target] +
            [sub(p, target[-1]) for p in arc[1:]] +
            [sub(arc[-1], p) for p in target[-2::-1]] +
            [sub(p, target[0]) for p in arc[-2::-1]])
    if any(intersects(a, b, (0, 0), (0, 0)) for a, b in pairwise(loop)):
        raise ArithmeticError("zero on rectangle boundary")
    return direct_winding(loop[:-1], (0, 0))


def _part(poly, pivot, opposite, complement, sign):
    """sign +1 moves Q on the opposite arc, sign -1 moves U."""
    def target(z):
        return _plus(pivot, _rot(sub(z, pivot), sign))

    def last(z):
        return _plus(z, sub(target(z), pivot))

    pieces = []
    pending = []
    for a, b in pairwise(opposite):
        # Cuts for both paths also detect simultaneous overlaps.
        breaks = sorted({F(0), F(1), *_cuts(last(a), last(b), poly),
                         *_cuts(target(a), target(b), complement)})
        for t in breaks:
            z = _mix(a, b, t)
            u, v = target(z), last(z)
            if _side(poly, v) == 0 and any(intersects(c, d, u, u)
                                           for c, d in pairwise(complement)):
                return dict(square=[pivot, z, v, u] if sign == 1 else [pivot, u, v, z])
        for s, t in pairwise(breaks):
            if _side(poly, last(_mix(a, b, (s+t)/2))) != 1:
                continue
            left, right = _mix(a, b, s), _mix(a, b, t)
            if not pending:
                pending = [target(left)]
            pending.append(target(right))
            if _side(poly, last(right)) == 0:
                pieces.append(_rectangle(pending, complement))
                pending = []

    if pending:
        pieces.append(_rectangle(pending, complement))
    return dict(moving="Q" if sign == 1 else "U", degrees=pieces, parity=sum(pieces) % 2)


def check(data):
    path, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [(F(x, scale), F(y, scale)) for x, y in path]
    report = dict(status="Proof draft", test="A82", lemma="L105")
    if "marks" in data:
        raw = data["marks"]
        if not isinstance(raw, list) or len(raw) < 3 or len(raw) % 2 != 1:
            raise ValueError("give an odd number of marks, at least three")
        marks = [point([v, 0])[0] for v in raw]
        if sorted(set(marks)) != marks or marks[0] < 0 or marks[-1] >= len(poly)-1:
            raise ValueError("use increasing distinct times in edge units")
        choice = "specified"
    else:
        marks, choice = _choose(poly)
        if choice == "square":
            return dict(report, choice=choice, square=[poly[i] for i in marks])
    report.update(choice=choice, marks=marks)
    k, n = len(marks)//2, len(marks)
    for j, t in enumerate(marks):
        if not _excluded(poly, _at(poly, t), _at(poly, marks[(j+k) % n])):
            raise ValueError(f"chord from mark {j} to mark {(j+k) % n} fails exclusion")
    rows = []
    for j, time in enumerate(marks):
        s, t = marks[(j+k) % n], marks[(j+k+1) % n]
        opposite, complement = _arc(poly, s, t), _arc(poly, t, s)
        parts = []
        for sign in (1, -1):
            part = _part(poly, _at(poly, time), opposite, complement, sign)
            if "square" in part:
                return dict(report, pivot=time, square=part["square"])
            parts.append(part)

        rows.append(dict(pivot=time, opposite=[s, t], parts=parts,
                         parity=sum(p["parity"] for p in parts) % 2))
    parity = sum(r["parity"] for r in rows) % 2
    return dict(report, rows=rows, parity=parity, excluded_by_parity=not parity)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
