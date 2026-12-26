#!/usr/bin/env python3
"""Proof draft A126 / L149. Recover angular types from fixed-length triangles."""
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
from smallturn import _clearance_squared, _triangles


ORDERS = tuple(tuple(map(int, s)) for s in ("0000", "0011", "0110", "1001", "1100", "1111"))
PENALTY = (3, 0, 2, 0, 2, 1)
PRICE = (4, 5, 4, 6, 3, 2)
PIVOT = (1, 5, 3, 4, 0, 2)


def _clean(table):
    return Counter({key: value for key, value in table.items() if value})


def _rot(t, i):
    return t[i:]+t[:i]


def _shift(key, i):
    return tuple(_rot(t, i) for t in key)


def _orbit(key):
    return {_shift(key, i) for i in range(4)}


def _complete(row, a, b):
    i = row//2
    return _rot(a+(-sum(a),), -i), _rot(b+(b[1]-a[0]-a[1],), -i)


def _infer(row, a, b):
    bits = ORDERS[PIVOT[row]]
    j = (row//2-1) % 4
    alpha, beta = list(a), list(b)
    alpha[j] -= sum(bits)//2
    beta[j] -= bits[j]
    return bits, tuple(alpha), tuple(beta)


def _rows(key):
    bits, a, b = key
    for i in range(4):
        row = 2*i+bits[i]
        yield row, *_complete(row, _rot(a, i)[:3], _rot(b, i)[:3])


def _score(item):
    row, _, b = item
    return 4*(b[0]+b[3])-PRICE[row]


def _valid(key):
    bits, a, b = key
    return bits in ORDERS and all(b[i]+a[(i+1) % 4]+a[(i+2) % 4]-b[(i+2) % 4] == -bits[i]
                                  for i in range(4))


def restore(slice_table):
    """Greedily remove the largest visible score. All eight rows must vanish."""
    work = Counter()
    for (bit, a, b), degree in slice_table.items():
        for i in range(4):
            row = 2*i+bit
            work[row, *_complete(row, a, b)] += (-1)**i*degree
    work = _clean(work)
    out = Counter()
    # The reverse scoring in A126 bounds how far any valid inversion can go.
    floor = min((4*(b[0]+b[3]) for r, a, b in work if r < 6), default=0)-6
    while work:
        high = max((item for item in work if item[0] < 6), key=_score, default=None)
        if high is None or _score(high) < floor:
            raise ArithmeticError("slice failed the unused rows or the lower score bound")
        key = _infer(*high)
        if not _valid(key) or key in out:
            raise ArithmeticError("incompatible angular type")
        degree = work[high]
        out[key] = degree
        for item in _rows(key):
            work[item] -= degree
            if not work[item]:
                del work[item]
    return out


def _negative(t):
    return int((t[0] > t[1])+(t[1] > t[2])+(t[2] > t[0]) == 2)


def _angles(poly, o, times, fourth=None):
    def label(i, j, k):
        if o is None:
            return _defect(poly, times[i], times[j], times[k], fourth)
        return _exterior(poly, o, times[i], times[j], times[k], fourth)

    star = int(o is not None)
    if len(times) == 3:
        times += (None,)
        a = (label(0, 1, 3), label(1, 2, 0), -label(2, 1, 3))
        b = (label(0, 1, 2), label(1, 2, 3), -label(2, 0, 3))
        bit = _negative(times[:3]) ^ star
        if b[0]+a[1]+a[2]-b[2] != -bit:
            raise ArithmeticError("triangle orientation and defect sum disagree")
        return bit, a, b
    a = tuple(label(i, (i+1) % 4, i-1) for i in range(4))
    b = tuple(label(i, (i+1) % 4, (i+2) % 4) for i in range(4))
    bits = tuple(_negative(_rot(times, i)[:3]) ^ star for i in range(4))
    if not _valid((bits, a, b)):
        raise ArithmeticError("invalid full angular type")
    return bits, a, b


def parities(larger, stars):
    result = Counter()
    for key, value in larger.items():
        orbit = _orbit(key)
        if any(larger.get(_shift(key, i)) != (-1)**i*value for i in range(4)):
            raise ArithmeticError("rotation sign mismatch")
        if key == min(orbit):
            divisor = 4//len(orbit)
            if divisor == 4 or value % divisor:
                raise ArithmeticError("incompatible stabilizer")
            result[key] = (value//divisor) % 2
    if stars is not None:
        missing = Counter({0: 1})
        for key, value in stars.items():
            bits, _, b = key
            if bits == (1,)*4 and sum(b) % 4 == 3 and key == min(_orbit(key)):
                missing[(sum(b)+1)//4] += value
        for (bits, _, b), parity in result.items():
            if bits == (0,)*4 and sum(b) % 4 == 0:
                missing[sum(b)//4] += parity
        for k, value in missing.items():
            result[(0,)*4, (0,)*4, (k,)*4] = value % 2
    return _clean(result)


def _audit(poly, length, o, larger, stars, odd):
    direct = search(dict(polygon=poly[:-1]))
    if not direct["finite_list_complete"]:
        raise Irregular("continuous family in polygon square search")
    n = len(poly)-1
    high, low, orbit = Counter(), Counter(), Counter()
    count = 0
    for row in direct["squares"]:
        z = [(e+F(t)) % n for e, t in zip(row["segments"], row["parameters"])]
        times = tuple(z[j] for j in (0, 3, 1, 2))
        size = F(row["side_squared"])
        if size == length**2:
            raise ArithmeticError("square missed at the cut")
        big = size > length**2
        count += big
        if not big and o is None:
            continue
        degree = _multiplicity(poly[:-1], row)
        key = _angles(poly, None if big else o, times)
        if big and (o is not None or len(_orbit(key)) > 1):
            orbit[min(_orbit(key))] += degree
        for i in range(4):
            (high if big else low)[_shift(key, i)] += (-1)**i*degree
    if larger != _clean(high) or (stars is not None and stars != _clean(low)):
        raise ArithmeticError("direct and reconstructed signed degrees disagree")
    if odd != Counter({key: 1 for key, m in orbit.items() if m % 2}):
        raise ArithmeticError("direct and reconstructed parities disagree")
    return dict(larger=count, smaller=len(direct["squares"])-count)


def _records(table):
    return [dict(bits=bits, alpha=a, beta=b, value=v)
            for (bits, a, b), v in sorted(table.items()) if v]


def check(data, compare=False, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("require a positive traversal")
    poly = [tuple(F(z, scale) for z in p) for p in raw]
    length = point([data.get("length"), 0])[0]
    if length <= 0:
        raise ValueError("need a positive side length")
    report = dict(status="Proof draft", lemma="L149", test="A126", length=length)
    o = None
    if "observer" in data:
        o = point(data["observer"])
        if _loc(poly, o) != 1:
            raise ValueError("observer must be interior")
        report["clearance_squared"] = _clearance_squared(poly, o)
        if length**2 >= 2*report["clearance_squared"]:
            o = None
    inside, outside = Counter(), Counter()
    contacts = [0, 0]
    try:
        for times, (_, _, _, d), status, sign in _triangles(poly, length, include_interior=True):
            contacts[int(status < 0)] += 1
            # The shared enumerator negates its first output. Undo it on both sides.
            if status > 0:
                inside[_angles(poly, None, tuple(times), d)] -= sign
            elif o is not None:
                outside[_angles(poly, o, tuple(times), d)] -= sign
    except Irregular as ex:
        return dict(report, regular=False, reason=str(ex))
    larger = restore(inside)
    stars = restore(outside) if o is not None else None
    odd = parities(larger, stars)
    report.update(regular=True, inside=contacts[0], outside=contacts[1],
                  all_parities=o is not None, signed_larger=_records(larger),
                  odd_larger=_records(odd), larger_square_forced=bool(larger or odd))
    if stars is not None:
        report.update(signed_smaller_exterior=_records(stars))
    if details:
        report.update(interior_slice=_records(inside))
        if o is not None:
            report.update(exterior_slice=_records(outside))
    if compare:
        try:
            catalog = _audit(poly, length, o, larger, stars, odd)
        except Irregular as ex:
            return dict(report, comparison=None, reason=str(ex))
        report.update(comparison=True, catalog=catalog)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--length", help="override the side length by a positive rational")
    parser.add_argument("--details", action="store_true", help="include the two input tables")
    parser.add_argument("--compare", action="store_true", help="independently enumerate squares")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        data = json.loads(raw, parse_float=F)
        if args.length is not None:
            if not isinstance(data, dict):
                raise ValueError("expected a JSON object")
            data["length"] = args.length
        report = check(data, args.compare, args.details)
    except (ValueError, OSError) as ex:
        parser.error(str(ex))
    print(json.dumps(report, indent=2, default=str))


if __name__ == "__main__":
    main()
