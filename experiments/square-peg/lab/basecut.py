#!/usr/bin/env python3
"""Proof draft A162. Signed degrees with either base endpoint fixed on an arc."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from components import _polygon
from fourgood import _corrections
from itinerary import Irregular
from observerbase import _cells, _good
from rootcuts import X, cuts


def _ends(poly, cells, clock, left):
    """Return gaps at the two oriented faces, with the boundary sign reversed."""
    n = len(poly)-1
    pole = 0 if left else 3
    for ids, pts, times, den, _, _ in cells:
        if ids[pole] % n != int(clock):
            continue
        scale = X*den
        eq = times[pole]-(clock % 1)*scale
        if not eq:
            raise Irregular("full endpoint cell")
        for cut in cuts(eq):
            sign = cut.sign
            sd = sign(den)
            if not sd:
                continue
            if any(sd*sign(z) < 0 or sd*sign(scale-z) < 0 for z in times):
                continue
            if any(ids[j] == ids[j+1] and sd*sign(times[j+1]-times[j]) <= 0
                   for j in range(3)):
                continue
            gap = (ids[3]-ids[0])*scale+times[3]-times[0]
            if sd*sign(gap-n*scale) >= 0:
                continue
            if any(not sign(z) or not sign(scale-z) for z in times):
                raise Irregular("vertex on endpoint rectangle")
            if not _good(poly, ids, pts, scale, sign):
                continue
            direction = sign(eq.derivative())*(1 if left else -1)
            if not direction:
                raise Irregular("multiple endpoint root")
            while not cut.lo or cut.hi == 1 or cut.hi-cut.lo > F(1, 10000):
                cut.refine()
            record = dict(edges=[j % n for j in ids], sign=direction,
                          reciprocal_aspect=[cut.lo, cut.hi], coefficients=list(eq))
            yield cut, gap, scale, sd, record


def _read(hits, length):
    selected = []
    for cut, gap, scale, sd, record in hits:
        location = sd*cut.sign(gap-length*scale)
        if not location:
            raise Irregular("rectangle on both cuts")
        if location < 0:
            selected.append(record)
    return selected


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    arcs = data.get("arcs")
    if not isinstance(arcs, list) or not arcs:
        raise ValueError("supply arcs as pairs of open-edge clocks")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    n = len(poly)-1
    cells = list(_cells(poly, wrap=True))
    orbits = _corrections(data, poly)
    cache, rows = {}, []
    for values in arcs:
        if (not isinstance(values, list) or len(values) != 2 or
                any(type(v) not in (int, str) for v in values)):
            raise ValueError("give two rational clocks per arc")
        a, b = (F(x) % n for x in values)
        if a == b or not a % 1 or not b % 1:
            raise ValueError("use distinct open-edge clocks")
        length = (b-a) % n
        signs = []
        for orb in orbits:
            if a in orb["times"] or b in orb["times"]:
                raise Irregular("square on a cut")
            for x, label in zip(orb["times"], orb["labels"]):
                if (x-a) % n + label["gap"] < length:
                    signs.append(label["sign"])
        for key in [(a, True), (b, False)]:
            if key not in cache:
                cache[key] = list(_ends(poly, cells, *key))
        first = _read(cache[a, True], length)
        last = _read(cache[b, False], length)
        left = sum(h["sign"] for h in first)
        right = sum(h["sign"] for h in last)
        if left+right != sum(signs):
            raise ArithmeticError(f"signed face mismatch on {a}, {b}")
        row = dict(start=a, end=b, first=left, last=right,
                   square_degree=sum(signs), hits=[len(first), len(last)])
        if details:
            row.update(first_hits=first, last_hits=last, square_signs=signs)
        rows.append(row)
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
        print(f"basecut: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
