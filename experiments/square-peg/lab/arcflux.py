#!/usr/bin/env python3
"""Proof draft A156. Compare a fixed gap, two endpoint degrees and labeled squares."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from endpoint import sub
from fourgood import _all_good, _corrections
from itinerary import Irregular
from observerbase import _cells, _good
from rootcuts import X, cuts
from sidefan import _hits


def _endpoint(poly, cells, gap, clock):
    """Signed degree in (p,t,g) with the second corner on a prescribed clock."""
    n = len(poly)-1
    for ids, pts, times, den, _, _ in cells:
        if ids[1] % n != int(clock):
            continue
        scale = X*den
        eq = times[1]-(clock % 1)*scale
        if not eq:
            raise Irregular("whole cell maps to an endpoint")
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
            end = (ids[3]-ids[0]-gap)*scale+times[3]-times[0]
            if sd*sign(end) > 0:
                continue
            if any(not sign(z) or not sign(scale-z) for z in times):
                raise Irregular("endpoint hit at a polygon vertex")
            if not _good(poly, ids, pts, scale, sign):
                continue
            if not sign(end):
                raise Irregular("endpoint on the fixed gap")
            direction = sign(eq.derivative())
            if not direction:
                raise Irregular("nontransverse endpoint")
            yield dict(edges=[j % n for j in ids], sign=direction)


def _values(data, key):
    raw = data.get(key)
    if not isinstance(raw, list) or not raw or any(type(x) not in (int, str) for x in raw):
        raise ValueError(f"supply nonempty {key} of integers or rational strings")
    return [F(x) for x in raw]


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    edges = [sub(v, u) for u, v in pairwise(poly)]
    n = len(edges)
    gaps, anchors = _values(data, "gaps"), _values(data, "anchors")
    if min(gaps) <= 0 or max(gaps) >= F(n, 2):
        raise ValueError("use gaps strictly below half a lap and above zero")
    if len(anchors) < 2 or anchors != sorted(set(anchors)) or any(
            not 0 < x < n or not x % 1 for x in anchors):
        raise ValueError("give at least two increasing distinct open-edge clocks")
    orbits = _corrections(data, poly)
    cells = list(_cells(poly))
    rows = []
    for gap in gaps:
        squares = []
        for orb in orbits:
            for i, label in enumerate(orb["labels"]):
                if label["gap"] == gap:
                    raise Irregular("square at the fixed gap")
                if label["gap"] < gap:
                    squares.append((orb["times"][(i+1) % 4], label["sign"]))
        direct = [(h["clocks"][1], -h["sign"])
                  for h in _hits(poly, edges, gap, (F(0), F(1)))
                  if _all_good(poly, h["clocks"])]
        if any(t in anchors for t, _ in direct+squares):
            raise Irregular("a gap or square hit is at an endpoint")
        hits = {x: list(_endpoint(poly, cells, gap, x)) for x in anchors}
        flux = {x: sum(h["sign"] for h in terms) for x, terms in hits.items()}
        readings = []
        for a, b in zip(anchors, anchors[1:]+anchors[:1]):
            def select(labels):
                return [s for t, s in labels if (a < t < b if a < b else t > a or t < b)]

            y, sq = select(direct), select(squares)
            correction = flux[b]-flux[a]
            if sum(y) != sum(sq)+correction:
                raise ArithmeticError(f"arc balance failed at gap {gap} on ({a}, {b})")
            item = dict(start=a, end=b, fixed_gap=sum(y), squares=sum(sq),
                        start_degree=flux[a], end_degree=flux[b], correction=correction)
            if details:
                item.update(gap_signs=y, square_signs=sq, start_hits=hits[a])
            readings.append(item)
        rows.append(dict(gap=gap, readings=readings))
    return dict(status="Proof draft", orbits=len(orbits), rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, ArithmeticError, Irregular, OSError) as exc:
        print(f"arcflux: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
