#!/usr/bin/env python3
"""Proof draft A155. Separate actual angle increments at every integer turn."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import cross, dot, point, sub
from fourgood import _corrections
from itinerary import Irregular, _at
from observerbase import _cells, _hits, _scale
from sight import _loc


def _turn(path, sign):
    """floor of the increment in turns. Count crossings of the initial positive ray."""
    initial = path[0]
    lower = [sign(cross(initial, v)) < 0 for v in path]
    turns = 0
    for i, (a, b) in enumerate(pairwise(path)):
        if lower[i] != lower[i+1]:
            direction = sign(cross(a, b))
            if lower[i] and direction > 0:
                turns += 1
            elif lower[i+1] and direction < 0:
                turns -= 1
    return turns


def _half(z):
    return int(z[1] < 0 or (z[1] == 0 and z[0] < 0))


def _after(ray, phase):
    if _half(ray) != _half(phase):
        return _half(phase) > _half(ray)
    delta = cross(ray, phase)
    if delta == 0:
        raise Irregular("square at an angular cut")
    return delta > 0


def _square_steps(poly, orbits, o, ray):
    n = len(poly)-1
    for orbit in orbits:
        times = orbit["times"]
        for k, label in enumerate(orbit["labels"]):
            a, b = times[k-1], times[k]
            if b < a:
                b += n
            arc = [_at(poly, a)]+[poly[t % n] for t in range(int(a)+1, int(b)+1)]
            arc.append(_at(poly, b % n))
            path = [sub(x, o) for x in arc]
            phase = dot(path[0], path[-1]), cross(path[0], path[-1])
            turns = _turn(path, lambda x: (x > 0)-(x < 0))
            yield turns+int(_after(ray, phase)), label["sign"]


def _compute(poly, cells, orbits, o, ray, details):
    n = len(poly)-1

    def classify(ids, pts, scale, sign):
        arc = [pts[3]]+[_scale(scale, poly[t % n])
                        for t in range(ids[3]+1, ids[0]+n+1)]+[pts[0]]
        center = _scale(scale, o)
        path = [sub(x, center) for x in arc]
        return dict(turn=_turn(path, sign))

    steps = list(_square_steps(poly, orbits, o, ray))
    hits = list(_hits(poly, cells, observer=o, angle=ray, classify=classify))
    labels = [0]+[v for v, _ in steps]+[h["turn"] for h in hits]
    rows = []
    for k in range(min(labels), max(labels)+1):
        selected = [h for h in hits if h["turn"] == k]
        direct = sum(h["sign"] for h in selected)
        predicted = sum(s*((m > k)-(0 > k)) for m, s in steps)
        if predicted != direct:
            raise ArithmeticError(f"lift mismatch at {o} for {ray} and turn {k}")
        row = dict(turn=k, direct=direct, predicted=predicted, contacts=len(selected))
        if details:
            row["hits"] = selected
        rows.append(row)
    return dict(observer=o, ray=ray, degrees=rows)


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a positive polygon")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    if any(not isinstance(data.get(k), list) or not data[k] for k in ("observers", "rays")):
        raise ValueError("supply observers and angular rays")
    eyes = [point(x) for x in data["observers"]]
    rays = [point(x) for x in data["rays"]]
    if any(not y and x >= 0 for x, y in rays):
        raise ValueError("use a ray of argument strictly between 0 and 2pi")
    if any(_loc(poly, o) != 1 for o in eyes):
        raise ValueError("use strictly interior observers")
    orbits = _corrections(data, poly)
    cells = list(_cells(poly, wrap=True))
    return dict(status="Proof draft", orbits=len(orbits),
                readings=[_compute(poly, cells, orbits, o, ray, details)
                          for o in eyes for ray in rays])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, ArithmeticError, Irregular, OSError) as exc:
        print(f"contactlift: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
