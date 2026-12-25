#!/usr/bin/env python3
"""Find exact square witnesses on four piecewise linear paths. See SEARCH.md."""

import argparse
from fractions import Fraction
from itertools import combinations, product
import json
from math import gcd, lcm, prod
import sys


def _number(value):
    if isinstance(value, bool) or not isinstance(value, (str, int, float, Fraction)):
        raise ValueError(f"expected a rational coordinate, got {value!r}")
    try:
        return Fraction(str(value)) if isinstance(value, float) else Fraction(value)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError(f"invalid rational coordinate {value!r}") from error


def expand_polygon(data):
    """Accept one polygon, including the repository's observer xy format."""
    if not isinstance(data, dict) or not ({"xy", "polygon"} & data.keys()):
        return data
    if "xy" in data and "polygon" in data or any(k in data for k in ("Q","T","P","P1","P2")):
        raise ValueError("give a polygon or explicit paths, not both")
    path = data.get("xy", data.get("polygon"))
    if not isinstance(path, list) or len(path) < 3:
        raise ValueError("polygon requires at least three vertices")
    if path[0] != path[-1]:
        path = path + [path[0]]
    return {"Q":path, "T":path, "P":path}


def _paths(data):
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object containing paths")
    names = ("Q", "T", "P", "P") if "P" in data else ("Q", "T", "P1", "P2")
    if "P" in data and ("P1" in data or "P2" in data):
        raise ValueError("give either P or the pair P1, P2")
    paths = {}
    scale = 1
    for name in dict.fromkeys(names):
        path = data.get(name)
        if not isinstance(path, (tuple, list)) or len(path) < 2:
            raise ValueError(f"{name} must be a list of at least two points")
        coords = []
        for i, point in enumerate(path):
            if not isinstance(point, (tuple, list)) or len(point) != 2:
                raise ValueError(f"{name}[{i}] must be [x, y]")
            x, y = map(_number, point)
            coords.append((x, y))
            scale = lcm(scale, x.denominator, y.denominator)
        paths[name] = coords
    # Integer arithmetic for elimination, even with decimal inputs.
    return names, scale, {
        name: [(int(x * scale), int(y * scale)) for x, y in path]
        for name, path in paths.items()
    }


def _term(label, point):
    """Contribution to (2Z-X-Y-i(Y-X), 2W-X-Y+i(Y-X)) as four reals."""
    x, y = point
    if label == "X":
        return -x-y, x-y, -x+y, -x-y
    if label == "Y":
        return -x+y, -x-y, -x-y, x-y
    if label == "Z":
        return 2*x, 2*y, 0, 0
    return 0, 0, 2*x, 2*y


def _segments(path, label):
    terms = [_term(label, p) for p in path]
    for i, (a, b) in enumerate(zip(terms, terms[1:])):
        col = tuple(v-u for u, v in zip(a, b))
        low = tuple(map(min, a, b))
        high = tuple(map(max, a, b))
        yield i, a, col, low, high


def _tree(segments):
    """Group consecutive segments and enclose each of the four equation terms."""
    if len(segments) == 1:
        s = segments[0]
        return (1, s[3], s[4], (), s)
    mid = len(segments)//2
    a, b = _tree(segments[:mid]), _tree(segments[mid:])
    return (len(segments), tuple(map(min, a[1], b[1])),
            tuple(map(max, a[2], b[2])), (a, b), None)


def _candidates(groups, stats):
    """Prune products of segment ranges before forming individual linear systems."""
    stack = [tuple(_tree(list(group)) for group in groups)]
    while stack:
        nodes = stack.pop()
        if any(sum(n[1][i] for n in nodes) > 0 or sum(n[2][i] for n in nodes) < 0
               for i in range(4)):
            stats["interval_rejected"] += prod(n[0] for n in nodes)
            continue
        j = max(range(4), key=lambda j: nodes[j][0])
        if nodes[j][0] == 1:
            yield tuple(n[4] for n in nodes)
        else:
            for child in reversed(nodes[j][3]):
                stack.append(nodes[:j] + (child,) + nodes[j+1:])


def _reduce(rows):
    """Integer Gauss-Jordan elimination. Return independent rows and pivot indices."""
    rows = list(rows)
    pivots = []
    for col in range(4):
        r = len(pivots)
        pivot = next((i for i in range(r, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        base = rows[r]
        for i, row in enumerate(rows):
            if i == r or not row[col]:
                continue
            divisor = gcd(base[col], row[col])
            a, b = base[col] // divisor, row[col] // divisor
            rows[i] = [a*u - b*v for u, v in zip(row, base)]
        pivots.append(col)
    if any(row[4] for row in rows[len(pivots):]):
        return None, pivots
    return rows[:len(pivots)], pivots


def _solution(rows):
    if any(not (min(0, row[i]) <= row[4] <= max(0, row[i]))
           for i, row in enumerate(rows)):
        return None
    return tuple(Fraction(row[4], row[i]) for i, row in enumerate(rows))


def _cube_vertices(rows, rank):
    """Enumerate vertices of the intersection with [0,1]^4, including tangencies."""
    if rank == 4:
        sol = _solution(rows)
        if sol is not None:
            yield sol
        return
    # At each vertex 4-rank active box constraints complete an independent system.
    for indices in combinations(range(4), 4-rank):
        for bits in product((0, 1), repeat=4-rank):
            fixed = [[int(i == j) for j in range(4)] + [v]
                     for i, v in zip(indices, bits)]
            reduced, pivots = _reduce(rows + fixed)
            if reduced is not None and len(pivots) == 4:
                sol = _solution(reduced)
                if sol is not None:
                    yield sol


def _point(path, i, t, scale):
    return tuple((u + t*(v-u))/scale for u, v in zip(path[i], path[i+1]))


def _residual(points):
    terms = [_term(label, p) for label, p in zip("XYZW", points)]
    return max(abs(sum(row)) for row in zip(*terms))


def search(data, *, either_order=False, max_cases=None):
    """Return a JSON-ready report. The input object uses P or P1/P2, plus Q and T."""
    names, scale, paths = _paths(expand_polygon(data))
    orders = [names]
    if either_order and names[2] != names[3]:
        orders.append((names[0], names[1], names[3], names[2]))
    count = len(orders)*prod(len(paths[name])-1 for name in names)
    if max_cases is not None and count > max_cases:
        raise ValueError(f"{count} segment combinations exceed --max-cases {max_cases}")

    stats = dict(combinations=count, interval_rejected=0, linear_systems=0,
                 singular=0, infeasible=0, collapsed_only=0, single_square=0,
                 ambiguous=0, duplicate_witnesses=0, unique_witnesses=0)
    squares, families, seen = [], [], {}
    for order in orders:
        segments = [_segments(paths[name], label) for name, label in zip(order, "XYZW")]
        for combo in _candidates(segments, stats):
            stats["linear_systems"] += 1
            rows = [[s[2][i] for s in combo] + [-sum(s[1][i] for s in combo)]
                    for i in range(4)]
            reduced, pivots = _reduce(rows)
            rank = len(pivots)
            if rank < 4:
                stats["singular"] += 1
            if reduced is None:
                stats["infeasible"] += 1
                continue

            indices = [s[0] for s in combo]
            first, witness, varies = None, None, False
            for ts in _cube_vertices(reduced, rank):
                points = tuple(_point(paths[n], i, t, scale)
                               for n, i, t in zip(order, indices, ts))
                if first is None:
                    first = points
                elif points != first:
                    varies = True
                if points[0] != points[1] and witness is None:
                    witness = points, ts
                if varies and witness is not None:
                    break
            if first is None:
                stats["infeasible"] += 1
                continue
            if witness is None:
                stats["collapsed_only"] += 1
                continue

            stats["ambiguous" if varies else "single_square"] += 1
            points, ts = witness
            residual = _residual(points)
            if residual:
                raise ArithmeticError(f"failed square residual check: {residual}")
            key = tuple(sorted(points))
            record = dict(paths=list(order), segments=indices, parameters=list(map(str, ts)))
            if key in seen:
                stats["duplicate_witnesses"] += 1
            else:
                seen[key] = len(squares)
                side2 = sum((a-b)**2 for a, b in zip(points[0], points[1])) / 2
                squares.append(dict(
                    vertices={k: list(map(str, p)) for k, p in zip("XYZW", points)},
                    side_squared=str(side2), residual=str(residual), **record))
            if varies:
                families.append(dict(witness_index=seen[key], **record))
    stats["unique_witnesses"] = len(squares)
    return dict(counts=stats, squares=squares, families=families,
                max_abs_residual="0" if squares else None,
                finite_list_complete=not families,
                scope="Only the given polygonal paths and tested corner assignments. "
                      "Each ambiguous combination contributes one sample; families may overlap.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file, or - for standard input")
    parser.add_argument("--either-order", action="store_true",
                        help="also try P2 for Z and P1 for W")
    parser.add_argument("--max-cases", type=int, help="stop before a search larger than this")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=Fraction)
        else:
            with open(args.input, encoding="utf-8") as f:
                data = json.load(f, parse_float=Fraction)
        result = search(data, either_order=args.either_order, max_cases=args.max_cases)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
