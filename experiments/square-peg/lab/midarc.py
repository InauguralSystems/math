#!/usr/bin/env python3
"""Proof draft A158. Angular degrees with a prescribed point on the middle arc."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from contactlift import _square_steps, _turn
from endpoint import dot, point, sub
from fourgood import _corrections
from itinerary import Irregular, _at
from observerbase import _cells, _hits, _scale
from sight import _loc


def _nearest(poly, o):
    n = len(poly)-1
    choices = []
    for i, (a, b) in enumerate(pairwise(poly)):
        e = sub(b, a)
        t = min(1, max(0, dot(sub(o, a), e)/dot(e, e)))
        w = sub(sub(o, a), _scale(t, e))
        choices.append((dot(w, w), (i+t) % n))
    d = min(x for x, _ in choices)
    return d, sorted({F(t) for x, t in choices if x == d})


def _inside_clock(poly, ids, pts, scale, sign, x):
    """Test X on the forward S-to-Q arc, comparing exact edge coordinates."""
    n = len(poly)-1
    if x < ids[1]:
        x += n

    def compare(j):
        if int(x) != ids[j]:
            return 1 if x > ids[j] else -1
        edge = sub(poly[ids[j] % n+1], poly[ids[j] % n])
        diff = sub(_scale(scale, _at(poly, x % n)), pts[j])
        return sign(dot(diff, edge))*sign(scale)

    return compare(1) > 0 and compare(2) < 0


def _reading(poly, cells, orbits, o, x, ray, details):
    n = len(poly)-1

    def classify(ids, pts, scale, sign):
        arc = [pts[3]]+[_scale(scale, poly[t % n])
                        for t in range(ids[3]+1, ids[0]+n+1)]+[pts[0]]
        path = [sub(v, _scale(scale, o)) for v in arc]
        return dict(turn=_turn(path, sign),
                    middle=_inside_clock(poly, ids, pts, scale, sign, x))

    marked = []
    steps = iter(_square_steps(poly, orbits, o, ray))
    for orb in orbits:
        for i in range(4):
            m, orientation = next(steps)
            a, b = orb["times"][(i+1) % 4], orb["times"][(i+2) % 4]
            if m > 0 and 0 < (x-a) % n < (b-a) % n:
                marked.append(orientation)
    hits = [h for h in _hits(poly, cells, observer=o, angle=ray, classify=classify)
            if h["turn"] == 0 and h["middle"]]
    direct = sum(h["sign"] for h in hits)
    if direct != sum(marked):
        raise ArithmeticError(f"middle arc mismatch at {o}, {x}, {ray}")
    row = dict(ray=ray, square_degree=sum(marked), angular_degree=direct, hits=len(hits))
    if details:
        row.update(square_signs=marked, contacts=hits)
    return row


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    if not isinstance(data.get("observers"), list) or not data["observers"]:
        raise ValueError("supply a list of interior observers")
    observers = [point(x) for x in data["observers"]]
    if any(_loc(poly, o) != 1 for o in observers):
        raise ValueError("observer must be strictly inside")
    cells = list(_cells(poly, wrap=True))
    orbits = _corrections(data, poly)
    rows = []
    for o in observers:
        d, nearest = _nearest(poly, o)
        for x in nearest:
            probes = [_reading(poly, cells, orbits, o, x, ray, details)
                      for ray in [(-1, 1), (-1, 0), (-1, -1)]]
            rows.append(dict(observer=o, radius_squared=d, contact_clock=x, readings=probes))
    return dict(status="Proof draft", rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, Irregular, OSError) as exc:
        print(f"midarc: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
