#!/usr/bin/env python3
"""Proof draft A142. Signed near and far crossings for one pocket triangle."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from bridge import _arc, _defect
from components import _polygon
from endpoint import cross, direct_winding, dot, sub
from faces import _gaps
from itinerary import _at
from pocket import _corners
from sight import _loc
from split import _cuts, _mix
from supportarc import _hull


def _input(data):
    pts, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("supply a positive traversal")
    poly = [tuple(F(z, scale) for z in p) for p in pts]
    hull = [poly.index(z) for z in _hull(poly)]
    n = len(poly)-1
    gaps = [[i % n, j % n] for a, b in pairwise(hull+hull[:1]) for i, j in _gaps(poly, a, b)]
    gap, clocks = data.get("gap"), data.get("clocks")
    if gap not in gaps or any(type(i) is not int for i in gap):
        raise ValueError("give one whole open gap by its vertex indices")
    if data.get("pivot") not in ("A", "B"):
        raise ValueError("pivot must be A or B")
    if not isinstance(clocks, list) or len(clocks) != 2 or any(type(t) not in (int, str) for t in clocks):
        raise ValueError("give two rational gap clocks")
    try:
        s, q = map(F, clocks)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid gap clock") from exc
    a, b = gap
    end = (b-a) % n
    v = 0 if data["pivot"] == "A" else end
    if not (0 < s < end and 0 < q < end and s != q):
        raise ValueError("two distinct clocks in the open gap are required")
    p = [poly[i % n] for i in range(a, a+n+1)]
    pocket = p[:end+1]+[p[0]]
    u = _at(p, s)
    w = sub(_at(p, q), u)
    if _corners(p[v], w)[0] != u:
        raise ValueError("the triangle is not a positive square completion")
    r = _corners(p[v], w)[2]
    if _loc(pocket, r) != 1:
        raise ValueError("R must be in the open pocket")
    return p, pocket, v, s, q, r


def _crossings(path, c, r):
    """Read all components of the line preimage, including collinear runs."""
    w = sub(r, c)
    values = [cross(w, sub(z, c)) for z in path]
    if not values[0] or not values[-1]:
        raise ValueError("crossing subarc ends on test line")
    indices = [i for i, x in enumerate(values) if x]
    for i, j in pairwise(indices):
        x, y = values[i], values[j]
        sign = int(y > 0)-int(x > 0)
        if j > i+1:
            points = path[i+1:j]
        elif sign:
            points = [_mix(path[i], path[j], x/(x-y))]
        else:
            continue
        ts = [dot(w, sub(z, c))/dot(w, w) for z in points]
        lo, hi = min(ts), max(ts)
        if lo <= 0 <= hi or lo <= 1 <= hi:
            raise ArithmeticError("crossing arc meets a forbidden point")
        part = "near" if 0 < lo < 1 else "far" if lo > 1 else "behind"
        yield dict(part=part, interval=(lo, hi), sign=sign)


def _interior(poly, c, r):
    cuts = sorted({F(0), F(1), *_cuts(c, r, poly)})
    for x, y in pairwise(cuts):
        t = (x+y)/2
        if _loc(poly, _mix(c, r, t)) > 0:
            return t
    return None


def _reading(poly, disk, z, end, base, r, expected, details):
    c = _at(poly, base)
    arc = _arc(poly, z, end) if z < end else _arc(poly, end, z)[::-1]
    hits = list(_crossings(arc, c, r))
    counts = tuple(sum(row["sign"] for row in hits if row["part"] == k) for k in ("near", "far"))
    pocket_turn = _defect(disk, z, base, None, r)
    if counts != expected or counts[0] != pocket_turn:
        raise ArithmeticError("pocket lift and direct crossings disagree")
    sample = _interior(poly, c, r)
    if counts[0] and sample is None:
        raise ArithmeticError("nonzero crossing without interior point")
    result = dict(near=counts[0], far=counts[1], pocket_turn=pocket_turn, inside_at=sample)
    if details:
        result.update(crossings=hits)
    return result


def check(data, details=False):
    p, disk, v, s, q, r = _input(data)
    h = direct_winding(_arc(p, v, s), r)
    j = direct_winding(_arc(p, s, q), r)
    e = _defect(p, s, v, q, None)
    end = 0 if v else len(disk)-2
    rows = {}
    for name, z, m in [("S", s, h), ("Q", q, h+j)]:
        expect = (m, 1-m) if v else (m+1, -m-1)
        rows[f"{name} on VR"] = _reading(p, disk, z, end, v, r, expect, details)
    if not v and s < q:
        rows["S on QR"] = _reading(p, disk, s, 0, q, r, (h-e, -h), details)
    return dict(status="Proof draft", pair=(h, j), defect_at_S=e, R=r, readings=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, OSError, ArithmeticError) as exc:
        print(f"legcross: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
