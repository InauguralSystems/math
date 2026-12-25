#!/usr/bin/env python3
"""Proof draft A94 / L117. Signed degrees on two arms at two marks."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
import sys

from components import _polygon
from endpoint import cross, dot, intersects, sub
from faces import _witness
from itinerary import _at
from search import _number
import split


def _norm2(v):
    return dot(v, v)


def _marks(data, poly):
    n = len(poly)-1
    if "marks" not in data:
        a, b = max(combinations(range(n), 2),
                   key=lambda ij: _norm2(sub(poly[ij[0]], poly[ij[1]])))
        return [F(a), F(b)], "diameter"
    raw = data["marks"]
    if not isinstance(raw, list) or len(raw) != 2:
        raise ValueError("give two mark times in edge units")
    marks = [_number(t) for t in raw]
    if marks[0] == marks[1] or not all(0 <= t < n for t in marks):
        raise ValueError("mark times must be distinct and in one lap")
    return marks, "specified"


def _exterior_ray(i, j):
    # In the positive traversal the interior angle runs CCW from i to j.
    # Choosing the frame allows pi/8 and the ray adds strictly less than pi/8.
    c, s = dot(i, j), cross(i, j)
    return s >= 0 or (c < 0 and s > c)


def _radius2(pivot, arms):
    """Squared distance to the nearest cut vertex or nonincident edge."""
    best = min(_norm2(sub(z, pivot)) for arc in arms.values() for z in arc if z != pivot)
    for arc in arms.values():
        for a, b in pairwise(arc):
            if pivot in (a, b):
                continue
            edge, w = sub(b, a), sub(pivot, a)
            if 0 < dot(edge, w) < _norm2(edge):
                best = min(best, cross(edge, w)**2/_norm2(edge))
    if best <= 0:
        raise ArithmeticError("incident disk has zero radius")
    return best


def _trim(pivot, arc, radius2):
    # Cut only U. For all omitted U, |Q-pivot|=|U-pivot| and
    # |R-pivot|=sqrt(2)|U-pivot| are strictly inside the incident disk.
    index, neighbor = (0, 1) if arc[0] == pivot else (-1, -2)
    step = radius2 / (4*_norm2(sub(arc[neighbor], pivot)))
    trimmed = arc[:]
    trimmed[index] = split._mix(pivot, arc[neighbor], step)
    return trimmed, trimmed[index]


def _square_on_overlap(poly, pivot, u_path, q_path):
    """Keep simultaneous hits visible even for an unbounded contact family."""
    def corners(u):
        q = split._plus(pivot, split._rot(sub(u, pivot), -1))
        return q, split._plus(q, sub(u, pivot))

    for a, b in pairwise(u_path):
        q, r = corners(a)
        v, w = corners(b)
        cuts = {F(0), F(1), *split._cuts(q, v, q_path), *split._cuts(r, w, poly)}
        for t in sorted(cuts):
            u = split._mix(a, b, t)
            z, last = corners(u)
            if split._side(poly, last) == 0 and any(
                    intersects(x, y, z, z) for x, y in pairwise(q_path)):
                return [pivot, z, last, u]
    return None


def _sector(poly, pivot, u_path, cut, q_path):
    q = split._plus(pivot, split._rot(sub(cut, pivot), -1))
    r = split._plus(q, sub(cut, pivot))
    neighbor = q_path[1] if pivot == q_path[0] else q_path[-2]
    coincident = intersects(pivot, neighbor, q, q)
    if coincident and split._side(poly, r) == 1:
        # Every sufficiently small positive radius supplies a contact.
        square = _square_on_overlap(poly, pivot, u_path, q_path)
        row = dict(degree=None, reason="contacts_to_pivot")
        if square is not None:
            row["square"] = square
        return row
    part = split._part(poly, pivot, u_path, q_path, -1)
    if "square" in part:
        return dict(degree=None, reason="marked_square", square=part["square"])
    # The moving variable is U. The residual Q - (pivot - i(U-pivot))
    # is i times U - pivot - i(Q-pivot), with the same orientation.
    return dict(degree=sum(part["degrees"]), pieces=part["degrees"],
                coincident_ray=coincident)


def _pivot(poly, time, other):
    p = _at(poly, time)
    arms = {"I": split._arc(poly, time, other), "J": split._arc(poly, other, time)}
    ray = _exterior_ray(sub(arms["I"][1], p), sub(arms["J"][-2], p))
    radius2 = _radius2(p, arms)
    parts, cuts = {}, {}
    for u, arc in arms.items():
        trimmed, cuts[u] = _trim(p, arc, radius2)
        for q, path in arms.items():
            parts[u+q] = _sector(poly, p, trimmed, cuts[u], path)
    ii, jj, ij = (parts[key]["degree"] for key in ("II", "JJ", "IJ"))
    same = ii+jj if None not in (ii, jj) else None
    total = same+2*ij if None not in (same, ij) else None
    return dict(pivot=time, other=other, point=p, exterior_ray=ray,
                radius_squared=radius2, cuts=cuts, parts=parts, same=same,
                cross=ij, exchange=total)


def check(data, *, witness=False):
    path, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [(F(x, scale), F(y, scale)) for x, y in path]
    marks, choice = _marks(data, poly)
    a, b = marks
    if not split._excluded(poly, _at(poly, a), _at(poly, b)):
        raise ValueError("the marked chord fails exclusion")
    rows = [_pivot(poly, a, b), _pivot(poly, b, a)]
    square = next((part["square"] for row in rows for part in row["parts"].values()
                   if "square" in part), None)
    values = [row["exchange"] for row in rows]
    total = sum(values) if None not in values else None
    report = dict(status="Proof draft", test="A94", lemma="L117", choice=choice,
                  marks=marks, rows=rows, total=total,
                  parity=None if total is None else total % 2)
    if square is not None:
        report.update(reason="marked_square", square=square)
    elif total is None:
        report.update(reason="inconclusive", limitation="contacts_to_pivot")
    elif not all(row["exterior_ray"] for row in rows):
        report.update(reason="inconclusive", limitation="exterior_ray")
    elif total % 2 == 0:
        report.update(reason="even_total")
    else:
        report.update(reason="inconclusive", limitation="odd_total")
    if witness:
        report["witness"] = _witness(path, scale, F(0))
        if report["witness"] is None:
            raise ArithmeticError("no noncollapsed polygon witness found")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    parser.add_argument("--witness", action="store_true",
                        help="independently find a square on the polygon")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data, witness=args.witness)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
