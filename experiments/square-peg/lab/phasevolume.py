#!/usr/bin/env python3
"""Proof draft A117 / L140. Signed phase degrees from the two contact faces."""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from bridge import _arc, _defect, _inward
from components import _polygon
from endpoint import direct_winding, point
from itinerary import Irregular, _at, _corners, _crossings
from sight import _loc


def _faces(poly, gap, index):
    size = len(poly)-1
    h = size*gap
    # R,X,Y,H in geometric order. The two interior entries have opposite signs.
    sign = 1 if index == 2 else -1
    for r, v, entry in _crossings(poly, h, index):
        x = (r+h) % size
        corners = _corners(poly, r, h)
        if corners[index] != _at(poly, v):
            raise ArithmeticError("wrong completed corner")
        inside = corners[5-index]
        where = _loc(poly, inside)
        if not where:
            raise Irregular("inscribed square at this gap")
        if where < 0:
            continue
        arc = _arc(poly, r, x)
        hit_depth = direct_winding(arc, _inward(poly, v, (arc[0], arc[-1])))
        other_depth = direct_winding(arc, inside)
        ky, kh = (hit_depth, other_depth) if index == 2 else (other_depth, hit_depth)
        j, c = (sign*_defect(poly, p, v, None, inside) for p in (r, x))
        a = _defect(poly, r, v, x, None)
        b = _defect(poly, x, r, v, None)
        if hit_depth != a+b or ky-kh != j-c:
            raise ArithmeticError("clock lift and arc winding disagree")
        yield dict(times=(r, x, v), entry=entry, sign=sign*entry, depths=(ky, kh),
                   labels=(-ky, j, c), phase=gap-ky, endpoint_turns=(a, b))


def check(data, details=False):
    raw, _, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("supply a counterclockwise polygon")
    poly = [tuple(map(F, p)) for p in raw]
    gap = point([data.get("gap", "1/2"), 0])[0]
    if not 0 < gap < 1:
        raise ValueError("gap must be strictly between zero and one")
    out = dict(status="Proof draft", test="A117", lemma="L140", gap=gap)
    try:
        hits = {key: list(_faces(poly, gap, ix)) for key, ix in (("Y", 2), ("H", 3))}
    except Irregular as err:
        return dict(out, regular=False, reason=str(err))
    degrees = {k: Counter() for k in hits}
    for k, rows in hits.items():
        for row in rows:
            degrees[k][row["labels"]] += row["sign"]
    d, e = degrees["Y"], degrees["H"]
    if d != e:
        raise ArithmeticError("two face computations of the signed phase degree disagree")
    table = [dict(labels=a, Y=d[a], H=e[a]) for a in sorted(d.keys() | e.keys())]
    p = d[0, 0, 0]
    out.update(regular=True, degrees=table, principal=p, remaining=sum(d.values())-p,
               total=sum(d.values()), comparison=True, counts={k: len(v) for k, v in hits.items()},
               scope="One traversal gap. Global square exclusion is not inferred.")
    if details:
        out["hits"] = hits
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon and gap in JSON, or - for stdin")
    parser.add_argument("--details", action="store_true", help="include signed angle and winding data")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        out = check(json.loads(raw, parse_float=F), args.details)
    except (ValueError, OSError) as err:
        parser.error(str(err))
    print(json.dumps(out, indent=2, default=str))


if __name__ == "__main__":
    main()
