"""Certify persistent squares in a uniform tube around a closed polygonal traversal."""
import argparse
from collections import deque
from fractions import Fraction as F
from functools import reduce
import json
from math import lcm
from pathlib import Path
import sys

from search import _candidates, _cube_vertices, _number, _reduce, expand_polygon


def canonical(cell):
    """Keep one representative of a cyclic orbit, without sorting the corners."""
    return min(cell[i:]+cell[:i] for i in range(4))


def term(i, p):
    # (A-B+C-D, B-D-i(A-C)) in four real coordinates.
    x, y = p
    return ((x, y, y, -x), (-x, -y, x, y),
            (x, y, -y, x), (-x, -y, -x, -y))[i]


def segments(points, label, margin):
    values = [term(label, p) for p in points]
    for j, a in enumerate(values):
        b = values[(j+1) % len(values)]
        yield (j, a, tuple(y-x for x, y in zip(a, b)),
               tuple(min(x, y)-margin for x, y in zip(a, b)),
               tuple(max(x, y)+margin for x, y in zip(a, b)))


def possible(points, margin):
    groups = [segments(points, j, margin) for j in range(4)]
    for combo in _candidates(groups, {"interval_rejected": 0}):
        cell = tuple(s[0] for s in combo)
        if cell == canonical(cell):
            yield cell, combo


def refine(points, subdivisions):
    # Scale coordinates to keep interpolants integral.
    for i, a in enumerate(points):
        b = points[(i+1) % len(points)]
        for k in range(subdivisions):
            yield tuple((subdivisions-k)*u + k*v for u, v in zip(a, b))


def clusters(cells, n):
    """Components in the cyclic quotient. All face neighbors suffice."""
    unseen = set(cells)
    for root in sorted(cells):
        if root not in unseen:
            continue
        unseen.remove(root)
        todo = deque([root])
        group = []
        while todo:
            cell = todo.popleft()
            group.append(cell)
            for i in range(4):
                for s in (-1, 1):
                    nb = canonical(cell[:i]+((cell[i]+s) % n,)+cell[i+1:])
                    if nb in unseen:
                        unseen.remove(nb)
                        todo.append(nb)
        yield group


def side_bound2(cell, boxes):
    """Integer lower bound for twice the squared side in scaled units."""
    best = 0
    for i, a in enumerate(cell):
        for j in range(i):
            b = cell[j]
            dist2 = sum(max(0, lo1-hi2, lo2-hi1)**2
                        for (lo1, hi1), (lo2, hi2) in zip(boxes[a], boxes[b]))
            best = max(best, dist2 * (2 if (i-j) % 2 else 1))
    return best


def root_type(combo):
    """Exclude every singular feasible system or possible grid-face root."""
    rows = [[s[2][i] for s in combo] + [-sum(s[1][i] for s in combo)] for i in range(4)]
    reduced, pivots = _reduce(rows)
    if reduced is None:
        return None
    vertex = next(_cube_vertices(reduced, len(pivots)), None)
    if vertex is None:
        return None
    if len(pivots) < 4 or not all(0 < z < 1 for z in vertex):
        return "unresolved_cells"
    return "regular_orbits"


def reference(points, margin, seed):
    # Perturb the knots reproducibly. Exact regularity checks decide acceptance.
    state = seed
    for x, y in points:
        pair = []
        for v in (x, y):
            state = (1664525*state + 1013904223) % 2**32
            pair.append(v + state % (2*margin+1) - margin)
        yield tuple(pair)


def certify(data, *, subdivisions=1, seed=1, include_cells=False):
    if not isinstance(data, dict) or not ("polygon" in data or "xy" in data):
        raise ValueError("Supply polygon or xy and error")
    if not isinstance(subdivisions, int) or subdivisions < 1:
        raise ValueError("subdivisions must be a positive integer")
    error = _number(data["error"])
    if error < 0:
        raise ValueError("error must be nonnegative")
    path = expand_polygon(data)["P"][:-1]
    if len(path) < 3 or any(not isinstance(v, (tuple, list)) or len(v) != 2 for v in path):
        raise ValueError("Supply at least three [x, y] knots")
    coords = [tuple(map(_number, v)) for v in path]
    scale = reduce(lcm, (x.denominator for p in coords for x in p), error.denominator)*65536
    knots = [tuple(int(x*scale) for x in p) for p in coords]
    margin = int(error*scale)
    points = list(refine(knots, subdivisions))
    n = len(points)
    delta = margin*subdivisions
    boxes = [tuple((min(a, b)-delta, max(a, b)+delta) for a, b in zip(p, points[(i+1) % n]))
             for i, p in enumerate(points)]
    cells = {cell for cell, _ in possible(points, delta)}
    groups, selected, near = [], {}, 0
    for group in clusters(cells, n):
        bound = min(side_bound2(cell, boxes) for cell in group)
        if not bound:
            near += 1
            continue
        info = {"first_cell": group[0], "cell_count": len(group),
                "side_squared_at_least": str(F(bound, 2*(scale*subdivisions)**2)),
                "regular_orbits": 0, "unresolved_cells": 0}
        if include_cells:
            info["cells"] = group
        groups.append(info)
        for cell in group:
            selected[cell] = info
    if selected:
        ref = knots if seed == 0 else list(reference(knots, margin, seed))
        if any(abs(x-y) > margin for a, b in zip(knots, ref) for x, y in zip(a, b)):
            raise ArithmeticError("Reference leaves the tube")
        for cell, combo in possible(list(refine(ref, subdivisions)), 0):
            if cell in selected:
                kind = root_type(combo)
                if kind:
                    selected[cell][kind] += 1
    for info in groups:
        info["odd"] = None if info["unresolved_cells"] else bool(info["regular_orbits"] % 2)
    wins = [F(g["side_squared_at_least"]) for g in groups if g["odd"]]
    return {"status": "certified" if wins else "inconclusive",
            "error_per_coordinate": str(error), "segments": n, "seed": seed,
            "candidate_cell_orbits": len(cells), "groups_without_size_bound": near,
            "separated_groups": groups,
            "side_squared_at_least": str(max(wins)) if wins else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon and error as JSON, or - for stdin")
    parser.add_argument("--subdivisions", type=int, default=1, help="number of subedges per edge")
    parser.add_argument("--seed", type=int, default=1, help="reference perturbation seed, 0 disables")
    parser.add_argument("--cells", action="store_true", help="include all separated grid groups")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = certify(json.loads(raw, parse_float=F), subdivisions=args.subdivisions,
                         seed=args.seed, include_cells=args.cells)
    except (ValueError, KeyError, OSError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))
    return int(result["status"] == "inconclusive")


if __name__ == "__main__":
    sys.exit(main())
