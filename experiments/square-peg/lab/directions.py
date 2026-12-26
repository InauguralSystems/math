#!/usr/bin/env python3
"""Proof draft A34 (L57). Compute every inscribed square direction of a convex polygon."""
import argparse
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import lcm
from pathlib import Path
import sys

from search import _reduce
from width import dimensions, dot, edges, polygon, sub


def _edge_rows(p, q):
    """Four inequalities n.c + (J^(-j)n).(u,v) <= n.p, one for each corner."""
    dx, dy = sub(q, p)
    x, y = dy, -dx
    h = dot((x, y), p)
    scale = lcm(x.denominator, y.denominator, h.denominator)
    x, y, h = int(scale*x), int(scale*y), int(scale*h)
    a, b = x, y
    for _ in range(4):
        yield [x, y, a, b, h]
        a, b = b, -a


def _eligible(rows, j):
    # Corner j can touch this edge only if its normal projection is maximal.
    # Compare at both ends of the first-quadrant chart (1-t,t), keeping ties.
    lo, hi = F(0), F(1)
    a, b = rows[j][2:4]
    for row in rows:
        left, right = a-row[2], b-row[3]
        if left < 0 and right < 0:
            return None
        if left < 0:
            lo = max(lo, F(-left, right-left))
        if right < 0:
            hi = min(hi, F(left, left-right))
    return (lo, hi) if lo <= hi else None


def _vertices(rows, rank, constraints):
    # Complete the independent contact equations at a vertex of the bounded
    # feasible set. The variables are free center coordinates and u,v >= 0.
    for active in combinations(constraints, 4-rank):
        if active:
            matrix, pivots = _reduce([*rows, *active])
            if matrix is None or len(pivots) != 4:
                continue
        else:
            matrix = rows
        point = tuple(F(row[4], row[i]) for i, row in enumerate(matrix))
        x, y, u, v = point
        if u < 0 or v < 0 or u+v == 0:
            continue
        if all(a*x+b*y+d*u+e*v <= h for a, b, d, e, h in constraints):
            yield v/(u+v), point


def _witness(point):
    x, y, u, v = point
    return {"center": [x, y], "diagonal": [u, v]}


def _pieces(poly, counts):
    rows = [list(_edge_rows(p, q)) for p, q in edges(poly)]
    constraints = [row for group in rows for row in group]
    constraints.extend([[0, 0, -1, 0, 0], [0, 0, 0, -1, 0]])
    choices = [[] for _ in range(4)]
    for i, group in enumerate(rows):
        for j in range(4):
            interval = _eligible(group, j)
            if interval is not None:
                choices[j].append((i, *interval))

    for contacts in product(*choices):
        if max(t[1] for t in contacts) > min(t[2] for t in contacts):
            continue
        counts["systems"] += 1
        indices = [t[0] for t in contacts]
        reduced, pivots = _reduce(rows[i][j] for j, i in enumerate(indices))
        rank = len(pivots)
        counts["singular"] += rank < 4
        if reduced is None:
            continue
        vertices = set(_vertices(reduced, rank, constraints))
        if not vertices:
            continue
        counts["feasible"] += 1
        (lo, a), (hi, b) = min(vertices), max(vertices)
        yield {"interval": [lo, hi], "edges": indices,
               "endpoints": [_witness(a), _witness(b)]}


def check(data):
    if not isinstance(data, dict) or ("polygon" in data) == ("xy" in data):
        raise ValueError("give one convex polygon under polygon or xy")
    poly = polygon(data.get("polygon", data.get("xy")))
    counts = {"assignments": len(poly)**4, "systems": 0, "singular": 0, "feasible": 0}
    pieces = sorted(_pieces(poly, counts),
                    key=lambda p: (p["interval"][0], -p["interval"][1]))
    # Keep a chain of witnesses covering the union, including isolated points.
    covered, cover = [], []
    for piece in pieces:
        lo, hi = piece["interval"]
        if not covered or lo > covered[-1][1]:
            covered.append([lo, hi])
        elif hi > covered[-1][1]:
            covered[-1][1] = hi
        else:
            continue
        cover.append(piece)
    gaps = [(a, b) for (_, a), (b, _) in
            zip([[F(0), F(0)]]+covered, covered+[[F(1), F(1)]]) if a < b]
    missing = None
    if gaps:
        a, b = max(gaps, key=lambda gap: gap[1]-gap[0])
        t = (a+b)/2
        missing = {"open_interval": [a, b], "t": t, "diagonal": [1-t, t]}
    size = dimensions(poly)
    ratio2 = size["diameter_squared"]/size["width_squared"]
    return {"test": "A34", "lemma": "L57", "status": "Proof draft",
            "verified": bool(gaps), "all_directions": not gaps, "aspect_squared": ratio2, "missing": missing,
            "polygon": poly, "covered": covered, "cover": cover, "counts": counts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.file == "-" else Path(args.file).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))
    return 0 if result["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
