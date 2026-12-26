#!/usr/bin/env python3
"""Proof draft A123 / L146. Detecting large squares from a single length."""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from bridge import _defect
from components import _polygon
from endpoint import point
from itinerary import Irregular
from mixedpair import _exterior
from orders import _multiplicity
from search import search
from sight import _loc
from smallturn import _clearance_squared, _hits


def _angles(poly, o, hit):
    a, b, c = hit["times"]
    d = hit["R"]
    return (_exterior(poly, o, a, b, None, d),
            _exterior(poly, o, b, c, a, None),
            -_exterior(poly, o, c, b, None, d))


def _weights(p, q):
    return [dict(r=k, half=p[k]//2, moment=q[k]) for k in sorted(p.keys() | q.keys())
            if p[k] or q[k]]


def _predict(poly, o, length, details):
    bins = [[0, 0], [0, 0]]
    p, q = Counter(), Counter()
    rows = []
    for hit in _hits(poly, o, length):
        x, y, z = _angles(poly, o, hit)
        sign = hit["sign"]
        bins[x % 2][y % 2] += sign
        p[x+z] += sign
        q[x+z] += y*sign
        rows.append(dict(times=hit["times"], exterior=(x, y, z), sign=sign,
                         corners=[hit[v] for v in "XYHR"]))
    if bins[0][0] != bins[1][1] or sum(map(sum, bins)) or any(n % 2 for n in p.values()):
        raise ArithmeticError("angle table failed its rotation checks")
    odd = (1+bins[0][0]) % 2
    crossed = (bins[0][0]+bins[0][1]) % 2
    weights = _weights(p, q)
    out = dict(contacts=len(rows), degrees=bins, cyclic_odd=odd,
               noncyclic=crossed, signed=weights,
               larger_square_forced=bool(odd or crossed or weights))
    if details:
        out["hits"] = rows
    return out


def _catalog(poly, length, details):
    """Independent comparison using the larger inscribed squares only."""
    found = search(dict(polygon=poly[:-1]))
    if not found["finite_list_complete"]:
        raise Irregular("continuous family in polygon square search")
    p, q, counts = Counter(), Counter(), Counter()
    rows = []
    n = len(poly)-1
    for row in found["squares"]:
        size = F(row["side_squared"])
        if size == length**2:
            raise ArithmeticError("undetected square on size cut")
        if size < length**2:
            continue
        times = [(e+F(t)) % n for e, t in zip(row["segments"], row["parameters"])]
        t = [times[i] for i in (0, 3, 1, 2)]
        angles = [_defect(poly, t[i], t[(i+1) % 4], t[i-1], None) for i in range(4)]
        laps = sum(a > b for a, b in zip(t, t[1:]+t[:1]))
        if sum(angles) != 1-laps:
            raise ArithmeticError("interior sum failed")
        r, s = [angles[i]+angles[i+2]+laps-2 for i in (0, 1)]
        degree = _multiplicity(poly[:-1], row)
        p[r] += 2*degree
        p[s] -= 2*degree
        q[r] += s*degree
        q[s] -= r*degree
        kind = "noncyclic" if laps == 2 else ("cyclic_odd" if r % 2 else "cyclic_even")
        counts[kind] += degree % 2
        rows.append(dict(side_squared=size, times=t, laps=laps, interior=angles,
                         pair=(r, s), degree=degree, kind=kind))
    report = dict(larger=len(rows), cyclic_odd=counts["cyclic_odd"] % 2,
                  noncyclic=counts["noncyclic"] % 2, signed=_weights(p, q))
    if details:
        report["squares"] = rows
    return report


def check(data, details=False, compare=False):
    raw, scale, direction = _polygon(data, None)
    if direction != "ccw":
        raise ValueError("supply a counterclockwise polygon")
    poly = [tuple(F(z, scale) for z in p) for p in raw]
    o = point(data.get("observer"))
    length = point([data.get("length"), 0])[0]
    if _loc(poly, o) != 1:
        raise ValueError("require a strictly interior observer")
    clearance = _clearance_squared(poly, o)
    if length <= 0 or length**2 >= 2*clearance:
        raise ValueError("need positive length with length squared < twice the squared clearance")
    out = dict(status="Proof draft", test="A123", lemma="L146",
               length=length, clearance_squared=clearance)
    try:
        prediction = _predict(poly, o, length, details)
    except Irregular as ex:
        return dict(out, regular=False, reason=str(ex))
    out.update(regular=True, **prediction)
    if compare:
        try:
            audit = _catalog(poly, length, details)
        except Irregular as ex:
            return dict(out, comparison=None, reason=str(ex))
        if any(audit[k] != prediction[k] for k in ("cyclic_odd", "noncyclic", "signed")):
            raise ArithmeticError(f"independent square comparison failed: {prediction} vs {audit}")
        out.update(comparison=True, catalog=audit)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--length", help="override the side length by a positive rational")
    parser.add_argument("--details", action="store_true", help="include individual solutions")
    parser.add_argument("--compare", action="store_true", help="independently enumerate squares")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        data = json.loads(raw, parse_float=F)
        if args.length is not None:
            if not isinstance(data, dict):
                raise ValueError("expected a JSON object")
            data["length"] = args.length
        report = check(data, args.details, args.compare)
    except (ValueError, OSError) as ex:
        parser.error(str(ex))
    print(json.dumps(report, indent=2, default=str))


if __name__ == "__main__":
    main()
