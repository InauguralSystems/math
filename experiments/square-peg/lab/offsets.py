#!/usr/bin/env python3
"""Proof draft A42 (L65). Exact polygonal tests in two offset annuli."""
import argparse
from fractions import Fraction as F
import json
import sys

from annuli import norm2, radii2, span, twelfths
from endpoint import point, sub
from search import _number, search


def level(data):
    if not isinstance(data, dict):
        raise ValueError("each level needs a center, radius and path")
    center, radius = point(data.get("center")), _number(data.get("radius"))
    raw = data.get("path")
    if radius <= 0 or not isinstance(raw, (list, tuple)) or len(raw) < 2:
        raise ValueError("expected a positive radius and at least two path vertices")
    return center, radius, [point(p) for p in raw]


def within(s, R, d2):
    """Compare |sqrt(s)-R| <= sqrt(d2)/20 without rounding."""
    left = s+R*R-d2/400
    return left <= 0 or left*left <= 4*R*R*s


def measure(row, d2):
    center, R, path = row
    local = [sub(p, center) for p in path]
    lo, hi = radii2(local)
    count = twelfths(span(local)) if lo > 0 else None
    return dict(center=center, radius=R, squared_range=[lo, hi],
                annulus_ok=within(lo, R, d2) and within(hi, R, d2),
                floor_twelfths=count, angle_ok=count is not None and count >= 17)


def check(data, *, witness=False):
    if not isinstance(data, dict) or not isinstance(data.get("levels"), (list, tuple)):
        raise ValueError("expected an object with two levels")
    if len(data["levels"]) != 2:
        raise ValueError("supply exactly two levels")
    levels = sorted(map(level, data["levels"]), key=lambda row: row[1])
    (p, R, first), (q, S, second) = levels
    d2 = norm2(sub(q, p))
    reports = [measure(row, d2) for row in levels]
    certified = (0 < d2 <= R*R and S <= 2*R
                 and all(row["annulus_ok"] and row["angle_ok"] for row in reports))
    bound = 4*R*R/9 if certified else None
    out = dict(test="A42", lemma="L65", proof="Proof draft", levels=reports, offset_squared=d2,
               offset_ok=0 < d2 <= R*R, ratio_ok=S <= 2*R, tolerance_squared=d2/400,
               status="certified" if certified else "inconclusive", side_squared_lower_bound=bound)
    if witness:
        # A,B on first and C,D on second, with X=A, Y=C, Z=D, W=B.
        report = search(dict(Q=first, T=second, P1=second, P2=first))
        square = max(report["squares"], key=lambda s: F(s["side_squared"]), default=None)
        out["witness"] = None
        if square is not None:
            out["witness"] = {"vertices": {j: square["vertices"][key]
                                          for j, key in zip("ABCD", "XWYZ")},
                              "side_squared": square["side_squared"], "residual": square["residual"],
                              "meets_bound": F(square["side_squared"]) >= bound if certified else None}
        if certified and (square is None or report["finite_list_complete"]
                          and not out["witness"]["meets_bound"]):
            raise ArithmeticError("polygonal search disagrees with the offset test")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON input or - for standard input")
    parser.add_argument("--witness", action="store_true", help="also run exact square search")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data, witness=args.witness)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(out, indent=2, default=str))
    return 0 if out["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
