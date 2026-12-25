#!/usr/bin/env python3
"""Proof draft A89 / L112. Compare two paths through the product of complementary arcs."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
import sys

import components
from endpoint import direct_winding, point
from faces import _witness
from farthest import _corners, _square, _squared
from itinerary import _at
from sectors import _separation
from split import _cuts, _excluded, _mix, _side


DEFAULT = [[[0, 0], ["3/4", 0], [1, "1/4"], [1, 1]],
           [[0, 0], [0, "3/4"], ["1/4", 1], [1, 1]]]
DIRECTIONS = [(1, 0), (1, 1), (0, 1), (-1, 1),
              (-1, 0), (-1, -1), (0, -1), (1, -1)]


def _schedule(raw):
    if not isinstance(raw, list) or len(raw) < 2:
        raise ValueError("each schedule needs at least two nodes")
    nodes = [point(p) for p in raw]
    if nodes[0] != (0, 0) or nodes[-1] != (1, 1):
        raise ValueError("each schedule must run from (0,0) to (1,1)")
    if (0, 1) in nodes or (1, 0) in nodes:
        raise ValueError("a schedule cannot use a collapsed pair")
    if any(p == q or p[0] > q[0] or p[1] > q[1] for p, q in pairwise(nodes)):
        raise ValueError("both clocks must be nondecreasing with no repeated consecutive node")
    return nodes


def _at_level(nodes, u):
    for a, b in pairwise(nodes):
        if sum(a) <= u <= sum(b):
            return _mix(a, b, (u-sum(a))/(sum(b)-sum(a)))
    raise ArithmeticError("level outside schedule")


def _partition(schedules):
    """In coordinates (s+t,s) both paths are graphs. Split at every intersection."""
    knots = sorted({sum(z) for path in schedules for z in path})

    def diff(u):
        return _at_level(schedules[0], u)[0]-_at_level(schedules[1], u)[0]

    roots = []
    for u, v in pairwise(knots):
        a, b = diff(u), diff(v)
        if a*b < 0:
            roots.append(u+(v-u)*a/(a-b))
    knots = sorted(knots+roots)
    paths = [[_at_level(path, u) for u in knots] for path in schedules]
    equal = [i for i, z in enumerate(paths[0]) if z == paths[1][i]]
    bands = [(i, j) for i, j in pairwise(equal) if j > i+1]
    return paths, bands


def _times(mark, span, n, pair):
    s, t = pair
    return mark+s*span, mark+span+t*(n-span)


def _pieces(left, right):
    """Split a linear schedule step at all polygon vertices of either clock."""
    cuts = {F(0), F(1)}
    for a, b in zip(left, right):
        cuts.update((i-a)/(b-a) for i in range(int(a)+1, int(b)+1) if i < b)
    yield from pairwise(sorted(cuts))


def _trace(poly, mark, span, nodes, sign):
    n = len(poly)-1
    turns, start, previous = [], None, None

    def corners(pair):
        return _corners(*(_at(poly, t) for t in pair), sign)

    for z, w in pairwise(nodes):
        left, right = (_times(mark, span, n, p) for p in (z, w))
        units = 0
        for a, b in _pieces(left, right):
            d, c = corners(_mix(left, right, a))
            e, g = corners(_mix(left, right, b))
            cuts = {F(0), F(1)}
            for x, y in ((d, e), (c, g)):
                if x != y:  # A target may be stationary for a whole step.
                    cuts.update(_cuts(x, y, poly))
            for lo, hi in pairwise(sorted(cuts)):
                for u in (lo, (lo+hi)/2, hi):
                    code = _side(poly, _mix(d, e, u)), _side(poly, _mix(c, g, u))
                    if code == (0, 0):
                        r = a+(b-a)*u
                        p_time, q_time = _mix(left, right, r)
                        hit = _square(poly, p_time % n, q_time % n, sign)
                        return dict(k=None, hit=dict(pair=_mix(z, w, r), square=hit)), None
                    direction = DIRECTIONS.index(code)
                    if previous is None:
                        start = direction
                    else:
                        delta = (direction-previous+4) % 8-4
                        if abs(delta) > 1:
                            raise ArithmeticError("missed an axis crossing")
                        units += delta
                    previous = direction
        turns.append(units)

    # Represent each open quadrant by its bisector. Both endpoint angles use
    # the branch cut in the first quadrant, so code 0 is read as 8 there.
    k, residue = divmod(sum(turns)+(start or 8)-(previous or 8), 8)
    if residue:
        raise ArithmeticError("nonintegral angle correction")
    return dict(k=k), turns


def _gap(mark, span, n, nodes):
    differences = [b-a for a, b in (_times(mark, span, n, u) for u in nodes)]
    return min(min(differences), n-max(differences))


def _localized(path, scale, mark, span, tests):
    """Each solution cell entering the open band stays there if both paths avoid hits."""
    n = len(path)-1
    stats = dict(interval_rejected=0, linear_systems=0, infeasible=0,
                 collapsed_only=0, positive_cells=0)
    pending = list(tests)
    for _, samples, _ in components._cells(path, stats):
        for times in samples:
            for row, loop in pending[:]:
                p, q = times[:2] if row["direction"] == "plus" else times[1::-1]
                z = ((p-mark) % n / span, (q-mark-span) % n / (n-span))
                if not (0 < z[0] < 1 and 0 < z[1] < 1):
                    continue
                winding = direct_winding(loop, z)
                if winding:
                    square = components._sample(path, scale, times)
                    if F(square["side_squared"]) < row["side_lower_bound_squared"]:
                        raise ArithmeticError("witness below certified lower bound")
                    row["witness"] = dict(pair=z, parameter_winding=winding, square=square)
                    pending.remove((row, loop))
            if not pending:
                return
    raise ArithmeticError("missing square between the schedules")


def check(data, *, witness=False):
    path, scale, orientation = components._polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [(F(x, scale), F(y, scale)) for x, y in path]
    n = len(poly)-1
    if "marks" in data:
        a, b = point(data["marks"])
        if a == b or not (0 <= a < n and 0 <= b < n):
            raise ValueError("marks must be distinct edge times in [0,n)")
    else:
        a, b = map(F, max(combinations(range(n), 2),
                          key=lambda ij: _squared(poly[ij[0]], poly[ij[1]])))
    if not _excluded(poly, _at(poly, a), _at(poly, b)):
        raise ValueError("both directed mark chords must have a strictly exterior target")
    raw = data.get("schedules", DEFAULT)
    if not isinstance(raw, list) or len(raw) != 2:
        raise ValueError("give exactly two schedules")
    schedules = [_schedule(line) for line in raw]
    paths, bands = _partition(schedules)
    span = (b-a) % n
    rows = [dict(nodes=nodes) for nodes in schedules]
    result = dict(status="Proof draft", test="A89", lemma="L112", marks=[a, b],
                  schedules=rows, differences=[])
    tests = []
    for name, sign in (("plus", 1), ("minus", -1)):
        counts, turns = [], []
        for row, nodes in zip(rows, paths):
            reading, units = _trace(poly, a, span, nodes, sign)
            row[name] = reading
            counts.append(reading["k"])
            turns.append(units)
        if None in counts:
            continue
        total = 0
        for i, j in bands:
            delta, residue = divmod(sum(turns[0][i:j])-sum(turns[1][i:j]), 8)
            if residue:
                raise ArithmeticError("nonintegral winding between paths")
            if not delta:
                continue
            total += delta
            loop = paths[0][i:j+1]+paths[1][j-1:i:-1]
            gap = _gap(a, span, n, loop)
            bound, times = _separation(path, scale, gap)
            test = dict(direction=name, levels=[sum(paths[0][i]), sum(paths[0][j])],
                        difference=delta, gap_laps=gap/n, minimizing_times=times,
                        side_lower_bound_squared=bound)
            tests.append((test, loop))
            result["differences"].append(test)
        if total != counts[0]-counts[1]:
            raise ArithmeticError("band windings do not sum to the global difference")

    if tests:
        result["reason"] = "different_counts"
        if witness:
            _localized(path, scale, a, span, tests)
    elif any(row[k]["k"] is None for row in rows for k in ("plus", "minus")):
        result["reason"] = "square_on_schedule"
    elif (rows[0]["plus"]["k"]+rows[0]["minus"]["k"]) % 2 == 0:
        result["reason"] = "even_sum"
        gap = min(F(n, 4), max(_gap(a, span, n, nodes) for nodes in schedules))
        bound, times = _separation(path, scale, gap)
        result.update(eta_laps=gap/n, minimizing_times=times, side_lower_bound_squared=bound/2)
        if witness:
            result["witness"] = _witness(path, scale, bound/2)
    else:
        result["reason"] = "inconclusive"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true",
                        help="seek an exact witness for each successful winding test")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data, witness=args.witness)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, default=str))


if __name__ == "__main__":
    main()
