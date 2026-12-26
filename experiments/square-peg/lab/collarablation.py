#!/usr/bin/env python3
"""Reproduce the matched comparison registered in notes/collar-prereg.md."""
import argparse
import csv
from fractions import Fraction as F
from io import StringIO
from itertools import product
import json
from pathlib import Path

from collarphase import check
from defect import _gap_bounds

RESULTS = Path(__file__).with_suffix(".csv")
PAIRS = ((5, 7), (7, 5), (6, 9), (9, 6), (7, 8), (8, 7))
VARIANTS = ("base", "early", "late")
RULES = ("full", "geometry_only", "frozen_anchor")
GRIDS = (16, 8, 32)
DENOMINATORS = (16, 8)
BOTTOM, TOP = F(5, 4), F(7, 4)


def fixture(a, b, variant, grid, denominator):
    detour = F(a*b, 8) if variant != "base" else F(0)
    area = F(a*b, 2) + detour
    polygon = [[0, 0]]
    if detour:
        left = {"early": F(13, 16), "late": F(17, 16)}[variant]
        right = left + F(1, 8)
        polygon += [[left, 0], [left, -a*b], [right, -a*b], [right, 0]]
    polygon += [[a, 0], [0, b]]
    f0 = F(5, 8) + (detour if variant == "early" else 0)
    data = dict(polygon=polygon, f0=f0, h=area/denominator, grid=[grid, grid],
                band=[[1, 2], [BOTTOM, TOP]])
    return data, detour, area


def case(a, b, variant, grid, denominator):
    data, detour, area = fixture(a, b, variant, grid, denominator)
    polygon = data["polygon"]
    full = check(data)
    frozen = check(dict(data, f0=F(5, 8))) if variant == "early" else full
    if full["area"] != area or frozen["area"] != area or full["raw_marked"] != frozen["raw_marked"]:
        raise ArithmeticError("inconsistent area or unfiltered geometry")

    # For every t in [BOTTOM, TOP], X=(0,t) and Z=(t,0) lie on the
    # closing and last horizontal edges, and Y=0 gives W=(t,t).
    # Modulo area, f(X)+f(Z)-f(Y) is the detour area. The phase on this
    # particular family is increasing, so its entire range is known.
    if not (polygon[-3][0] <= BOTTOM < TOP <= min(a, b)):
        raise ArithmeticError("diagonal witness leaves the trace")
    for rule, result in zip(RULES, (full, full, frozen)):
        geometry = rule == "geometry_only"
        shift = detour + F(5, 8) - result["f0"]
        lo, hi = (shift + t*t/2 - t for t in (BOTTOM, TOP))
        minimum = _gap_bounds(lo, hi, area)[0]
        witness = geometry or minimum >= result["h"]
        route = result["unfiltered_route"] if geometry else "path" in result
        if witness and route:
            raise ArithmeticError(f"diagonal conflict at {(a, b, variant, grid, denominator, rule)}")
        path = result["path"] if route else []
        error = result["max_prefix_discrepancy"] if route else None
        decision = "barrier" if witness else "unresolved"
        if route and error <= result["h"]/2:
            decision = "clear"
        yield dict(a=a, b=b, variant=variant, grid=grid, threshold=f"A/{denominator}",
                   rule=rule, area=area, h=result["h"], f0=result["f0"],
                   marked=result["raw_marked" if geometry else "marked"],
                   diagonal_min_gap=None if geometry else minimum, decision=decision,
                   max_prefix_discrepancy=error,
                   path=json.dumps(path, default=str, separators=(",", ":")) if path else None)


def cohort():
    for grid, denominator, (a, b), variant in product(GRIDS, DENOMINATORS, PAIRS, VARIANTS):
        yield from case(a, b, variant, grid, denominator)


def render(rows):
    out = StringIO()
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def report(rows):
    for grid, denominator in product(GRIDS, DENOMINATORS):
        threshold = f"A/{denominator}"
        group = [r for r in rows if (r["grid"], r["threshold"]) == (grid, threshold)]
        primary = grid == denominator == 16
        print(f"{'primary' if primary else 'sensitivity'} {grid}x{grid} {threshold}")
        clearances = {}
        for rule in RULES:
            outcomes = {(r["a"], r["b"], r["variant"]): r["decision"]
                        for r in group if r["rule"] == rule}
            clearances[rule] = {key for key, value in outcomes.items() if value == "clear"}
            counts = [sum(key[2] == v for key in clearances[rule]) for v in VARIANTS]
            unresolved = [f"{a},{b}/{v}" for (a, b, v), value in outcomes.items()
                          if value == "unresolved"]
            print(f"  {rule} clear (base,early,late) {counts} "
                  f"barriers {list(outcomes.values()).count('barrier')} "
                  f"unresolved {len(unresolved)}", *unresolved)
            if rule != "full":
                print(f"    lost full clearances {len(clearances['full'] - clearances[rule])}")
        if primary:
            passed = all(r["decision"] == ("barrier" if r["variant"] == "late" else "clear")
                         for r in group if r["rule"] == "full")
            print("  strong prediction", "PASS" if passed else "FAIL")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check", action="store_true", help="compare all rows with collarablation.csv")
    modes.add_argument("--write", action="store_true", help="regenerate collarablation.csv")
    args = parser.parse_args()
    rows = list(cohort())
    report(rows)
    if args.write:
        RESULTS.write_bytes(render(rows))
    if args.check:
        if not RESULTS.exists() or RESULTS.read_bytes() != render(rows):
            parser.error(f"{RESULTS.name} is missing or differs from recomputation")
        print(f"{len(rows)} rows match {RESULTS.name}")


if __name__ == "__main__":
    main()
