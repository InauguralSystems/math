#!/usr/bin/env python3
"""Proof draft A125 / L148. One exterior angle and two prescribed lengths."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from bridge import _arc, _defect, _first
from components import _polygon
from endpoint import cross, dot, point, sub
from itinerary import Irregular, _at
from lengthbins import _catalog
from mixedpair import _exterior
from sharparc import _level, _opposite, _sq
from sight import _loc, _target
from smallturn import _clearance_squared, _hits


def _read(data):
    raw, scale, direction = _polygon(data, None)
    if direction != "ccw":
        raise ValueError("use a positive traversal")
    poly = [tuple(F(v, scale) for v in pt) for pt in raw]
    o = point(data.get("observer"))
    if _loc(poly, o) != 1:
        raise ValueError("require an interior reference point")
    return poly, o


def _tests(poly, o, hit):
    a, b, c = hit["times"]
    d = hit["R"]
    return (_exterior(poly, o, a, b, c, None),
            _exterior(poly, o, b, c, None, d),
            -_exterior(poly, o, c, a, None, d))


def _compare(poly, length, details):
    rows = _catalog(poly, length, True)["squares"]
    total = 0
    for row in rows:
        t = row["times"]
        angles = [_defect(poly, t[i], t[(i+1) % 4], t[(i+2) % 4], None) for i in range(4)]
        bit = (sum(angles)+row["laps"]) % 2
        total += row["degree"]*bit
        row.update(diagonal=angles, selected=bit)
    out = dict(larger=len(rows), parity=total % 2)
    if details:
        out["squares"] = rows
    return out


def count(data, compare=False, details=False):
    poly, o = _read(data)
    s = point([data.get("length"), 0])[0]
    clearance = _clearance_squared(poly, o)
    if s <= 0 or s*s >= 2*clearance:
        raise ValueError("length must be positive and below sqrt(2) times the clearance")
    out = dict(status="Proof draft", test="A125", lemma="L148",
               length=s, clearance_squared=clearance)
    rows, degrees = [], [Counter() for _ in range(3)]
    try:
        for hit in _hits(poly, None, s):
            tests = _tests(poly, o, hit)
            for table, value in zip(degrees, tests):
                table[value] += hit["sign"]
            rows.append(dict(abc=hit["times"], D=hit["R"], sign=hit["sign"], tests=tests))
    except Irregular as ex:
        return dict(out, regular=False, reason=str(ex))
    table = sorted(set().union(*degrees))
    signed = [dict(value=j, degrees=[t[j] for t in degrees]) for j in table]
    if any(a != -b or a != c for a, b, c in (r["degrees"] for r in signed)):
        raise ArithmeticError("rotated tests disagree")
    odd = sum(degrees[2][j] for j in table if j % 2)
    parity = (odd+1) % 2
    out.update(regular=True, contacts=len(rows), signed=signed, odd_degree=odd,
               predicted_parity=parity, larger_square_forced=bool(parity))
    if details:
        out["hits"] = rows
    if compare:
        try:
            audit = _compare(poly, s, details)
        except Irregular as ex:
            return dict(out, comparison=None, reason=str(ex))
        if parity != audit["parity"]:
            raise ArithmeticError("independent square comparison failed")
        out.update(comparison=True, catalog=audit)
    return out


def _suffix(path, a, target):
    if _sq(path[0], a) == target:
        return path
    for i, (v, w) in enumerate(pairwise(path)):
        if _sq(w, a) >= target:
            x = _level([v, w], a, a, target)
            return [x]+path[i+1:]
    raise ArithmeticError("base crossing missing")


def _exit(path, a, target):
    """Certify the first exit from two disks. The point can have degree four."""
    u = path[0]
    for v, w in pairwise(path):
        if max(_sq(w, a), _sq(w, u)) < target:
            continue
        if max(_sq(v, a), _sq(v, u)) >= target:
            raise ArithmeticError("exit needs an interior starting point")
        # Each closed disk cuts out a prefix. Taking the smaller positive
        # root specifies Q exactly even for nested radicals.
        quadratics = []
        step = sub(w, v)
        for center in (a, u):
            if _sq(w, center) >= target:
                quadratics.append([dot(step, step), 2*dot(step, sub(v, center)),
                                   _sq(v, center)-target])
        certificate = dict(segment=[v, w], positive_roots=quadratics)
        if all(isinstance(x, F) for p in (v, w, u) for x in p):
            certificate["point"] = _level([v, w], a, u, target)
        return certificate
    raise ArithmeticError("leg crossing missing")


def extract(data):
    poly, o = _read(data)
    n = len(poly)-1
    start = point([data.get("start", 0), 0])[0] % n
    axis = point(data.get("axis"))
    abc = data.get("abc")
    if not isinstance(abc, list) or len(abc) != 3:
        raise ValueError("give three boundary times abc")
    a, b, c = [point([z, 0])[0] % n for z in abc]
    A, B, C = [_at(poly, z) for z in (a, b, c)]
    s2 = _sq(A, B)
    if not s2 or _target(A, B, "H") != C:
        raise ValueError("require three consecutive corners of a positive square")
    D = _target(A, B, "A")
    if _loc(poly, D) != -1:
        raise ValueError("D must be strictly exterior")
    u = _first(poly, D, A)
    U = _at(poly, u)
    ta, tc, tu = [start+(v-start) % n for v in (a, c, u)]
    window = _arc(poly, min(ta, tc, tu), max(ta, tc, tu))
    if any(dot(sub(p, o), axis) <= 0 for p in window+[D]):
        raise ValueError("arc and D must pass the open semicircle test")
    T = -_exterior(poly, o, c, a, None, D)
    if not T % 2:
        raise ValueError("need an odd exterior defect at C")
    if a == u or _exterior(poly, o, c, u, a, None) != T:
        raise ArithmeticError("clipping changed the test")
    middle = min(ta, tu) < tc < max(ta, tu)
    if middle:
        p = C
        path = _arc(poly, tu, tc) if tu < tc else _arc(poly, tc, tu)[::-1]
    else:
        arc = _arc(poly, ta, tu) if ta < tu else _arc(poly, tu, ta)[::-1]
        prefix = _opposite(arc, C)
        p = prefix[-1]
        path = arc[len(prefix)-1:][::-1]+[p]
    if cross(sub(C, A), sub(p, C)) or dot(sub(C, A), sub(p, C)) < 0:
        raise ArithmeticError("diagonal extension failed")
    base2 = point([data.get("base_squared", _sq(A, U)), 0])[0]
    if not _sq(A, U) <= base2 < s2:
        raise ValueError("require AU squared <= base_squared < side squared")
    trimmed = _suffix(path, A, base2)
    x = trimmed[0]
    if _sq(x, A) != base2:
        raise ArithmeticError("wrong base")
    return dict(status="Proof draft", test="A125", lemma="L148", T=T, corners=[A, B, C, D],
                U=U, P=p, pole_between=middle, A_first=ta < tu, endpoint=x,
                middle=_exit(trimmed, A, 2*s2), base_squared=base2,
                longer_leg_squared=2*s2, ratio_squared=2*s2/base2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--case", help="select an example by name")
    parser.add_argument("--details", action="store_true", help="include individual contacts")
    parser.add_argument("--compare", action="store_true", help="enumerate larger squares")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        data = json.loads(raw, parse_float=F)
        if args.case:
            if not isinstance(data, dict) or args.case not in data:
                raise ValueError("unknown case")
            data = data[args.case]
        if isinstance(data, dict) and "abc" in data:
            if args.compare or args.details:
                raise ValueError("use --compare and --details with count examples")
            report = extract(data)
        else:
            report = count(data, args.compare, args.details)
    except (ValueError, OSError) as ex:
        parser.error(str(ex))
    print(json.dumps(report, indent=2, default=str))


if __name__ == "__main__":
    main()
