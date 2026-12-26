#!/usr/bin/env python3
"""A163 and A169. Signed endpoint counts for rhombi and trapezoids."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from basecut import check as rectangles
from components import _polygon
from endpoint import sub
from itinerary import Irregular, _at
from rootcuts import X
from rhombfan import _piece_hits, _rays


def _faces(poly, a, b):
    """Both free clocks increase on the boundary path through (a,b)."""
    if b < a:
        b += len(poly)-1
    fixed = (F(0), F(0))
    first, last = [], []
    p, q = _at(poly, a), _at(poly, b)
    for x, y in pairwise([a, *range(int(a)+1, int(b)+1), b]):
        i = int((x+y)/2)
        v, w = _at(poly, x), _at(poly, y)
        first.append((int(a), i, p, v, fixed, sub(w, v)))
        last.append((i, int(b), v, q, sub(w, v), fixed))
    return first, last


def _paths(tilts):
    if tilts is None:
        yield from _rays()
        return
    # X=t/(1+t). The two horizontal components have opposite signs.
    for k in dict.fromkeys(tilts):
        if not isinstance(k, (F, int)) or k <= 0:
            raise ValueError("tilts must be positive rational numbers")
        yield f"tilt {k}", 1-X, (-k*X, -1), (k*X, -1)


def check(data, details=False, tilts=None):
    reference = rectangles(data)
    raw, scale, _ = _polygon(data, None)
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    rows = []
    for base in reference["rows"]:
        a, b = base["start"], base["end"]
        first, last = _faces(poly, a, b)
        probes = []
        for name, *factors in _paths(tilts):
            left = list(_piece_hits(poly, first, factors, strict=True))
            right = list(_piece_hits(poly, last, factors, strict=True))
            u, v = (sum(h["sign"] for h in part) for part in (left, right))
            if u+v != base["square_degree"]:
                raise ArithmeticError(f"boundary discrepancy at {a}, {b}, {name}")
            if name == "legs 1,1" and (u, v, [len(left), len(right)]) != (
                    base["first"], base["last"], base["hits"]):
                raise ArithmeticError("independent rectangle counts disagree")
            result = dict(path=name, first=u, last=v, hits=[len(left), len(right)])
            if details:
                result.update(first_hits=left, last_hits=right)
            probes.append(result)
        rows.append(dict(start=a, end=b, square_degree=base["square_degree"], probes=probes))
    return dict(status="Proof draft", rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--tilt", type=F, action="append", dest="tilts",
                        help="probe L198 at positive rational k instead (repeatable)")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details, args.tilts),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, Irregular, OSError) as exc:
        print(f"endfan: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
