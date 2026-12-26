#!/usr/bin/env python3
"""L204. Exact reverse rectangle counts on polygons and their changes over gap ranges."""
import argparse
from fractions import Fraction as F
from functools import partial
import json
from pathlib import Path

from components import _polygon
from itinerary import Irregular
from observerbase import _good
from rhombfan import _hits
from rootcuts import X
from stepgap import _squares, check as step_counts


def _cuts(data, period):
    """Clock gaps use one unit per edge. A zero lower limit denotes the empty count."""
    def number(x):
        if type(x) not in (int, str):
            raise ValueError("give each gap as an integer or rational string")
        try:
            return F(x)
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError("invalid rational gap") from error

    gaps, ranges = data.get("gaps", []), data.get("ranges", [])
    if not isinstance(gaps, list) or not isinstance(ranges, list) or not (gaps or ranges):
        raise ValueError("supply a list of gaps or a list of gap ranges")
    endpoints = set(map(number, gaps))
    if any(not 0 < g < period for g in endpoints):
        raise ValueError("gap outside an open lap")
    bands = []
    for interval in ranges:
        if not isinstance(interval, list) or len(interval) != 2:
            raise ValueError("give a gap range as [lower, upper]")
        a, b = map(number, interval)
        if not 0 <= a < b < period:
            raise ValueError("need 0 <= lower < upper < period")
        endpoints.add(b)
        if a:
            endpoints.add(a)
        bands.append((a, b))
    return sorted(endpoints), bands


def check(data, details=False, balance=False):
    """Use the full starting clock circle, with no additional cut on S or Q."""
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a positive polygon")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    endpoints, bands = _cuts(data, len(poly)-1)
    labels = sorted((g, sign) for g, reverse, sign in _squares(data, poly) if reverse)
    if any(g in endpoints for g, _ in labels):
        raise Irregular("selected reverse square on a gap cut")

    def square_count(a, b):
        inside = [dict(gap=g, sign=s) for g, s in labels if a < g < b]
        out = dict(squares=sum(h["sign"] for h in inside), labels=len(inside))
        if details:
            out["square_labels"] = inside
        return out

    # X = t/(1+t) increases with t. Both reverse targets translate by
    # +i(R-V)/(1-X). _hits already reports the negative degree in (p,X).
    reverse_factors = 1-X, (0, 1), (0, 1)
    select = partial(_good, reverse_step=True)
    direct = {F(0): 0}
    rows = []
    for g in endpoints:
        hits = list(_hits(poly, g, reverse_factors, select=select))
        direct[g] = sum(h["sign"] for h in hits)
        row = dict(gap=g, reverse=direct[g], contacts=len(hits), **square_count(0, g))
        if row["reverse"] != row["squares"]:
            raise ArithmeticError(f"reverse rectangle degree mismatch at gap {g}")
        if details:
            row["hits"] = hits
        rows.append(row)

    changes = []
    for a, b in bands:
        # At the lower gap face the boundary orientation is reversed.
        row = dict(lower=a, upper=b, change=direct[b]-direct[a], **square_count(a, b))
        if row["change"] != row["squares"]:
            raise ArithmeticError(f"reverse degree change mismatch over ({a}, {b})")
        changes.append(row)

    if balance:
        # This optional comparison also requires the forward square cut and
        # every straight component of the equal-step computation to be regular.
        steps = step_counts(dict(data, gaps=list(map(str, endpoints))))["rows"]
        for row, step in zip(rows, steps, strict=True):
            g = row["gap"]
            forward = list(_hits(poly, g, (1-X, (0, -1), (0, -1))))
            degree = sum(h["sign"] for h in forward)
            if step["gap"] != g or degree != step["degree"] + row["reverse"]:
                raise ArithmeticError(f"rectangle and equal-step balance failed at gap {g}")
            row.update(forward=degree, steps=step["degree"],
                       forward_contacts=len(forward), circular_contacts=step["circular_hits"],
                       flat_degree=sum(h["sign"] for h in step["flat"]))
    return dict(status="Proof draft", rows=rows, ranges=changes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true", help="include root intervals and square labels")
    parser.add_argument("--balance", action="store_true", help="also check forward = steps + reverse")
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text()), args.details, args.balance)
        print(json.dumps(result, default=str, indent=2))
    except (ArithmeticError, ValueError, OSError, Irregular) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
