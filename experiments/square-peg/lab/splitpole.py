#!/usr/bin/env python3
"""Proof draft A110 / L133. Retain both windings at the exterior corner."""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import sys

import outside


def _key(r, gap):
    """Coordinates on the exterior face, expressed on either face of the same region."""
    if not r["inside"]:
        a, c, g, h, j = r["labels"]
        t = c+g-a
        return dict(x=(h, j, a, t), z=(h, j, c, t), y=(h, j, a, c))[gap]
    a, b, c, d, n, g = r["labels"]
    return dict(x=(-a, b, c+g-n, d-c), z=(-d, c, a-n, a-b),
                y=(n-c-g, a-n, d, b))[gap]


def _compare(rows, transpose):
    """Signed counts for every four-tuple. The second diagonal uses the swapped loop."""
    result = {}
    for gap, mate in zip("xzy", "zxy"):
        table = [Counter(), Counter()]
        for r in rows:
            if not r["inside"] and r["gap"] == gap:
                table[0][_key(r, gap)] += r["entry"]
        for r in transpose if gap == "y" else rows:
            if r["inside"] and r["gap"] == mate:
                table[1][_key(r, gap)] += r["entry"]
        left, right = table
        result[gap] = [dict(key=k, exterior=left[k], interior=right[k])
                       for k in sorted(left.keys() | right.keys())]
    return result


def _totals(rows, transpose):
    y = [r for r in rows if not r["inside"] and r["gap"] == "y"]
    inner = [r for r in transpose if r["inside"] and r["gap"] == "y"]
    return dict(D=sum(r["entry"] for r in inner if not r["P_ok"]),
                exterior_bad=sum(r["entry"] for r in y if r["h"] or r["j"]),
                exterior_good=sum(r["entry"] for r in y if not (r["h"] or r["j"])),
                K=sum(r["entry"] for r in inner if not r["t"] and not r["P_ok"]),
                cancellation=sum(r["entry"] for r in y if r["h"] and r["h"] == -r["j"]),
                nonzero_sum=sum(r["entry"] for r in y if r["h"]+r["j"]))


def _alternative():
    """A80 at twist -1, with matching exterior rows. Only a control for the stated balances."""
    pairs = [
        ((0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0), (1, -1, 0)),
        ((0, 0, -1, -1, 0, 1), (0, -1, 1, 0, -1), (-1, 1, 0)),
        ((0, 0, -1, 0, 1, 1), (0, -1, 1, 0, 0), (-1, 0, 1)),
        ((0, -1, 0, 0, 0, 0), (0, 0, 0, 1, -1), (0, 1, -1)),
    ]
    return [dict(outside._row(inside, label), gap=k, entry=weight if inside else -weight)
            for inner, outer, weights in pairs for inside, label in ((True, inner), (False, outer))
            for k, weight in zip("xzy", weights) if weight]


def _controls():
    results = []
    for index, rows in enumerate([*outside._formal_rows(), _alternative()]):
        if not all(outside._tables(rows, [r for r in rows if r["gap"] == "y"]).values()):
            raise ArithmeticError("A108 control failed")
        sums = outside._summary(rows)
        balances = _compare(rows, rows)
        failures = {k: [r for r in v if r["exterior"] != r["interior"]]
                    for k, v in balances.items()}
        results.append(dict(table=index, passes=not any(failures.values()),
                            S=sums["S"], D_out=sums["D_out"], signed=_totals(rows, rows),
                            failed_coefficients=failures))
    return results


def check(data, details=False):
    report = outside.check(data, details=True)
    out = dict(status="Proof draft", test="A110", lemma="L133", regular=report["regular"],
               formal_controls=_controls())
    if not report["regular"]:
        return dict(out, reason=report["reason"])
    rows, transposed = report["hits"], report["transposed_diagonal"]
    tables = _compare(rows, transposed)
    for gap, cells in tables.items():
        if any(cell["exterior"] != cell["interior"] for cell in cells):
            raise ArithmeticError(f"mixed count mismatch on {gap}")
    s = _totals(rows, transposed)
    loop = report["signed"]
    if (s["D"] != s["exterior_bad"] or s["K"] != s["cancellation"] or
            s["D"] != -s["exterior_good"] or s["D"] != loop["D"] or s["K"] != loop["K"] or s["nonzero_sum"] != -loop["J"]):
        raise ArithmeticError("diagonal comparison failed")
    out.update(signed=s, mixed_equalities={k: True for k in tables},
               S_on_loop=loop["S"], D_mod_two=s["exterior_bad"] % 2,
               scope="Loop identities only. The global parity conclusion needs square exclusion.")
    if details:
        out.update(tables=tables, exterior_diagonal=[r for r in rows if
                                                    r["gap"] == "y" and not r["inside"]],
                   interior_diagonal=[r for r in transposed if r["inside"]])
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon and three support indices as JSON, or -")
    parser.add_argument("--details", action="store_true", help="show all bins and diagonal hits")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=F), args.details)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
