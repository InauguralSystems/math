#!/usr/bin/env python3
"""Proof draft A108 / L131. Signed exterior and interior contact comparisons."""
import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from bridge import _arc, _defect
from endpoint import direct_winding
from itinerary import Irregular
from route import _contacts, _input


def _row(inside, labels):
    """Common labels for the two readings of the same physical triangle."""
    if inside:
        a, b, c, d, n, g = labels
        h, j = n-b, d-n+g
    else:
        a, c, g, h, j = labels
    t = c+g-a
    row = dict(inside=inside, labels=labels, triangle=(a, c, g), t=t, h=h, j=j)
    if inside:
        row.update(x_side=(b-a, -a, t, n-a), z_side=(-t, n-c-g, d-c, -c),
                   U_ok=a == b == 0, P_ok=a == n == c+g, Q_ok=c == d == 0)
    else:
        row.update(flag_U=h > 0 and c >= 0, flag_P=-a > 0 and j >= 0)
    return row


def _read(poly, hit):
    u, p, q = hit["times"]
    r = hit["other"]
    g = int((q-u) % (len(poly)-1) < (p-u) % (len(poly)-1))
    a = _defect(poly, u, q, p, None)
    c = _defect(poly, q, u, p, None)
    if _defect(poly, p, u, q, None) != c+g-a:
        raise ArithmeticError("triangle label mismatch")
    h, j, k = (direct_winding(_arc(poly, s, t), r) for s, t in ((u, p), (p, q), (u, q)))
    if h+j != k+g*hit["inside"]:
        raise ArithmeticError("winding across the time seam")
    if hit["inside"]:
        b = _defect(poly, u, q, None, r)
        d = _defect(poly, q, u, None, r)
        n = a + _defect(poly, p, u, None, r)
        row = _row(True, (a, b, c, d, n, g))
        if (h, j) != (row["h"], row["j"]):
            raise ArithmeticError("interior winding mismatch")
    else:
        row = _row(False, (a, c, g, h, j))
    return dict(row, gap=hit["gap"], times=hit["times"], leg=hit["leg"], entry=hit["entry"])


def _tables(rows, transpose):
    """Signed balances, with separate tests for one loop and for the global hypothesis."""
    sums = Counter()

    def add(name, key, sign):
        sums[name, tuple(key)] += sign

    for row in rows:
        k, s = row["gap"], row["entry"]
        a, c, g = row["triangle"]
        t, h, j = row["t"], row["h"], row["j"]
        add("triangle", (k, a, c, g), s)
        add("three_gaps", (row["inside"], *row["labels"]), s)
        if row["inside"]:
            a, b, c, d, n, g = row["labels"]
            if k in "xz":
                add("both_inside", row[k+"_side"], s)
            if k == "x":
                add("mixed_left", (b-a, n-a, c), s)
            if k == "z":
                add("mixed_right", (n-c-g, d-c, -a), s)
            if k == "y":
                add("diagonal_inside", (a, b, c, d), s)
                add("diagonal_mixed", (b, d, t), s)
        else:
            if k == "x":
                add("both_outside", (h, c), s)
                add("mixed_right", (-a, t, h), -s)
            if k == "z":
                add("both_outside", (-a, j), s)
                add("mixed_left", (-t, -c, j), -s)
            if k == "y":
                add("diagonal_outside", (t, h+j), s)
    for row in transpose:
        s = row["entry"]
        if row["inside"]:
            a, b, c, d, _, _ = row["labels"]
            add("diagonal_inside", (d, c, b, a), s)
        else:
            a, c, _ = row["triangle"]
            k = row["h"]+row["j"]
            add("diagonal_outside", (-k, -row["t"]), s)
            add("diagonal_mixed", (c, a, -k), -s)
    return {name: not any(value for (key, _), value in sums.items() if key == name)
            for name in ("triangle", "both_inside", "both_outside", "mixed_left", "mixed_right",
                         "diagonal_inside", "diagonal_outside", "diagonal_mixed", "three_gaps")}


def _summary(rows):
    xi = [r for r in rows if r["gap"] == "x" and r["inside"]]
    xo = [r for r in rows if r["gap"] == "x" and not r["inside"]]
    yi = [r for r in rows if r["gap"] == "y" and r["inside"]]
    yo = [r for r in rows if r["gap"] == "y" and not r["inside"]]
    if any(not (r["P_ok"] or r["U_ok"]) for r in xi):
        raise ArithmeticError("support exclusion failed")
    if any(r["flag_U"] and r["flag_P"] for r in xo):
        raise ArithmeticError("exterior flags overlap")

    def total(events):
        return sum(r["entry"] for r in events)

    S = total(r for r in xi if r["P_ok"] and r["U_ok"])
    D = total(r for r in yi if not r["P_ok"])
    outer_S = total(r for r in xo if not r["flag_U"] and not r["flag_P"])
    outer_D = total(r for r in yo if r["flag_P"])
    T = total(r for r in xo if not r["triangle"][0] and not r["t"])
    J = total(r for r in yo if r["t"])
    H = total(r for r in xi if not r["triangle"][0] and not r["t"]
              and not (r["P_ok"] and r["U_ok"]))
    K = total(r for r in yi if not r["t"] and not r["P_ok"])
    # A109 separates the two side corrections by direction.
    X = total(r for r in xi if not r["t"] and not r["P_ok"])
    Z = total(r for r in rows if r["inside"] and r["gap"] == "z" and not r["t"]
              and not r["P_ok"])
    W = -total(r for r in xo if not r["t"]) - total(
        r for r in rows if not r["inside"] and r["gap"] == "z" and r["t"])
    if S+T+H or D+J-K or S-W+X-Z:
        raise ArithmeticError("signed comparison failed")
    return dict(x_inside=total(xi), x_outside=total(xo), S=S, D=D,
                S_out=outer_S, D_out=outer_D, T=T, J=J, H=H, K=K, X=X, Z=Z, W=W)


def _formal_rows():
    """Two formal signed tables, with precisely the same exterior rows."""
    zero = (0, 0, 0, 0, 0, 0)
    outer = [(False, (0, 0, 0, 0, 0), (-1, 1, 0))]
    delta = [
        ((0, 0, -1, -1, 0, 1), (-1, 1, 0)),
        ((0, 0, -1, 0, 0, 1), (1, -1, 0)),
        (zero, (1, -1, 0)),
        ((0, 0, 0, 0, 0, 1), (-1, 0, 1)),
        ((0, 0, 0, 0, 1, 1), (1, 0, -1)),
        ((0, 0, 0, 1, 0, 0), (0, 1, -1)),
        ((0, 0, 0, 1, 1, 0), (-1, 0, 1)),
    ]
    for case in (0, 1):
        weights = outer+[(True, zero, (1, -1, 0))]
        if case:
            weights += [(True, label, tuple(-s for s in counts)) for label, counts in delta]
        events = [dict(_row(inside, label), gap=k, entry=s)
                  for inside, label, counts in weights for k, s in zip("xzy", counts) if s]
        yield events


def _controls():
    results = []
    for case, events in enumerate(_formal_rows()):
        for r in events:
            if r["inside"]:
                a, b, c, d, n, g = r["labels"]
                ok = dict(x=r["U_ok"] or r["P_ok"], z=r["P_ok"] or r["Q_ok"],
                          y=r["U_ok"] or r["Q_ok"])
                if not ok[r["gap"]]:
                    raise ArithmeticError("formal support exclusion failed")
        checks = _tables(events, [r for r in events if r["gap"] == "y"])
        sums = _summary(events)
        flagged_z = sum(r["entry"] for r in events
                        if not r["inside"] and r["gap"] == "z" and r["flag_P"])
        checks["exterior_transfer"] = sums["x_outside"] == sums["S_out"]-sums["D_out"]-2*flagged_z
        checks["two_corrections"] = sums["K"]+sums["X"]+sums["Z"] == 0
        checks["interior_parity"] = (sums["S"]+sums["D"]) % 2 == 1
        checks["exterior_parity"] = (sums["S_out"]+sums["D_out"]) % 2 == 1
        if not all(checks.values()):
            raise ArithmeticError(str(checks))
        results.append(dict(table=case, signed=sums, checks=checks))
    return results


def check(data, details=False):
    poly, marks = _input(data)
    out = dict(status="Proof draft", test="A108", lemma="L131", supports=marks,
               formal_controls=_controls())
    try:
        rows = [_read(poly, hit) for k in "xzy" for hit in _contacts(poly, marks, k)]
        reverse = [_read(poly, hit) for hit in _contacts(poly, marks, "y", transpose=True)]
    except Irregular as error:
        return dict(out, regular=False, reason=str(error))
    checks = _tables(rows, reverse)
    three = checks.pop("three_gaps")
    if not all(checks.values()):
        raise ArithmeticError(str(checks))
    sums = _summary(rows)
    if three and sums["K"]+sums["X"]+sums["Z"]:
        raise ArithmeticError("signed three-gap comparison failed")
    out.update(regular=True, signed=sums, mod_two={k: v % 2 for k, v in sums.items()},
               loop_checks=checks, three_gaps_on_this_loop=three, contacts=len(rows))
    if details:
        out.update(hits=rows, transposed_diagonal=reverse)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="counterclockwise polygon and three support indices, or -")
    parser.add_argument("--details", action="store_true", help="include individual crossings")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        report = check(json.loads(raw, parse_float=F), args.details)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, default=str, indent=2))


if __name__ == "__main__":
    main()
