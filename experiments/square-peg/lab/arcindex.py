#!/usr/bin/env python3
"""Proof draft A84 / L107. Arc winding of geometric square orbits."""
import argparse
from bisect import bisect_right
from fractions import Fraction as F
from itertools import product
import json
import sys

from components import _cells, _polygon, _sample
from split import check as split_check


def _winding(labels, n):
    k = n//2
    steps = [(b-a+k) % n-k for a, b in zip(labels, labels[1:]+labels[:1])]
    if sum(steps) % n or abs(sum(steps)) > n:
        raise ArithmeticError("invalid walk winding")
    return sum(steps)//n


def _choices(t, marks):
    j = (bisect_right(marks, t)-1) % len(marks)
    return (j, (j-1) % len(marks)) if marks[j] == t else (j,)


def _orbit(times, marks):
    options = [_choices(t, marks) for t in times]
    walks = {}
    for labels in product(*options):
        w = _winding(labels, len(marks))
        walks.setdefault(w, labels)
    return walks


def check(data):
    result = split_check(data)
    out = dict(status="Proof draft", test="A84", lemma="L107", choice=result["choice"])
    if result["choice"] == "square":
        return dict(out, square=result["square"], reason="perpendicular diameters")
    marks = result["marks"]
    path, scale, _ = _polygon(data, None)
    parity = result.get("parity")
    if parity is None:
        out["split_square"] = result["square"]
    out.update(marks=marks, split_sum_mod_two=parity)
    stats = dict(interval_rejected=0, linear_systems=0, infeasible=0,
                 collapsed_only=0, positive_cells=0)
    transverse = True
    visited = set()
    found = []
    for _, vertices, _ in _cells(path, stats):
        # With no split, the winding is constant on each convex cell.
        if len(vertices) > 1:
            transverse = False

        for row in vertices:
            times = min(row[i:]+row[:i] for i in range(4))
            if any(t % 1 == 0 for t in times):
                transverse = False
            if times in visited:
                continue
            visited.add(times)
            walks = _orbit(times, marks)
            if parity is not None and len(walks) != 1:
                raise ArithmeticError("mark assignment depends on the choice")
            for w, labels in walks.items():
                if w:
                    found.append(dict(_sample(path, scale, times), labels=labels, winding=w))
                    break
    if parity is None:
        # A split square can be in the interior of a solution cell.
        times = tuple(_time(path, scale, p) for p in result["square"])
        w, labels = next((a, b) for a, b in _orbit(times, marks).items() if a)
        out["split_witness"] = dict(_sample(path, scale, times), labels=labels, winding=w)
    elif parity == 0 and not found:
        raise ArithmeticError("missing winding witness")
    out.update(samples=found, transverse=transverse, sampled_orbits=len(visited))
    if transverse and parity is not None:
        if len(found) % 2 == parity:
            raise ArithmeticError("orbit parity disagreement")
        out.update(winding_orbits=len(found), parity_verified=True)
    return out


def _time(path, scale, point):
    from endpoint import dot, intersects, sub
    from itertools import pairwise
    p = tuple(scale*v for v in point)
    for i, (a, b) in enumerate(pairwise(path)):
        if intersects(a, b, p, p):
            edge = sub(b, a)
            return (i+dot(sub(p, a), edge)/dot(edge, edge)) % (len(path)-1)
    raise ArithmeticError("witness vertex off the polygon")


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
