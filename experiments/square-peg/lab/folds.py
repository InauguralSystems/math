#!/usr/bin/env python3
"""Proof draft A40 (L63). Exact angle checks at the ends of three crossings."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from localchains import differences, path
from search import _number, search


def slope(points, lo, hi):
    """Least nonnegative k with y <= k*x on a closed band, or None."""
    candidates = [(x, y) for x, y in points if lo <= x <= hi]
    for (x, y), (s, t) in pairwise(points):
        for d in (lo, hi):
            if min(x, s) < d < max(x, s):
                candidates.append((d, y+(t-y)*(d-x)/(s-x)))
    if any(not d and y > 0 for d, y in candidates):
        return None
    return max([F(0)]+[y/d for d, y in candidates if d])


def angle(outer, middle, left, L, g, H):
    # Reflect the right end in both axes to give the left-end inequalities.
    if not left:
        outer = [(L-x, -y) for x, y in reversed(outer)]
        middle = [(L-x, -y) for x, y in reversed(middle)]
    tip = middle[0][1]
    alpha = slope([(x, tip-y) for x, y in outer], F(0), H)
    beta = slope([(x, y-tip) for x, y in middle], g, H)
    margin = None if alpha is None else 1-alpha-beta-alpha*beta
    return dict(alpha=alpha, beta=beta, margin=margin, verified=margin is not None and margin >= 0)


def minimum_gap(p, q, g, H):
    return min(differences(p, q, g, H)[0], differences(p, q, -H, -g)[0])


def check(data, *, witness=False):
    if not isinstance(data, dict):
        raise ValueError("expected lower, middle and upper paths")
    p, m, q = [path(data.get(key)) for key in ("lower", "middle", "upper")]
    L = max(x for x, _ in m)
    for row in (p, m, q):
        if row[0][0] > row[-1][0]:
            row.reverse()
        if (L <= 0 or row[0][0] != 0 or row[-1][0] != L
                or any(not 0 <= x <= L for x, _ in row)):
            raise ValueError("each path must cross the same strip from x=0 to x=L or in reverse")
    if ("g" in data) != ("H" in data):
        raise ValueError("supply both g and H or omit both")
    if "g" in data:
        g, H = _number(data["g"]), _number(data["H"])
        if not 0 < g <= H <= L:
            raise ValueError("require 0 < g <= H <= L")
    else:
        g = min(y for _, y in q)-max(y for _, y in p)
        H = max(y for _, y in q)-min(y for _, y in p)
    out = dict(test="A40", lemma="L63", proof="Proof draft", L=L, g=g, H=H,
               status="inconclusive", side_squared_lower_bound=None)
    if not 0 < g <= H <= L:
        out["reason"] = "global gap or height fails, try local g and H"
    else:
        outer = differences(p, q, -H, H)
        lower = minimum_gap(p, m, g, H)
        upper = minimum_gap(m, q, g, H)
        change = max(map(abs, differences(m, m, g, H)))
        outer_ok = g <= outer[0] and outer[1] <= H
        local_ok = lower >= 0 or upper >= 0 or change <= g
        left, right = angle(p, m, True, L, g, H), angle(q, m, False, L, g, H)
        out.update(outer_gap=outer, outer_ok=outer_ok, lower_middle_min=lower,
                   middle_upper_min=upper, middle_change=change, local_ok=local_ok,
                   left=left, right=right)
        if outer_ok and local_ok and left["verified"] and right["verified"]:
            out.update(status="certified", side_squared_lower_bound=g*g/2)
    if witness:
        # The search uses X=A, Y=C, Z=D, W=B.
        squares = search(dict(Q=p, T=q, P=m))["squares"]
        square = next(iter(squares), None)
        if out["status"] == "certified" and (square is None or F(square["side_squared"]) < g*g/2):
            raise ArithmeticError("exact search disagrees with the fold certificate")
        out["witness"] = None
        if square is not None:
            out["witness"] = {"vertices": {j: square["vertices"][key]
                                          for j, key in zip("ABCD", "XWYZ")},
                              "side_squared": square["side_squared"], "residual": square["residual"]}
    return out


def cascade(widths, a="1/4"):
    """Build a finite polygonal prefix of A40 §5. Denominators grow very rapidly."""
    a = _number(a)
    widths = [_number(w) for w in widths]
    if not widths or not 0 < a <= F(1, 4) or not 0 < widths[-1] <= widths[0] <= 1:
        raise ValueError("need widths in (0,1] and a in (0,1/4]")
    if any(w < v for w, v in pairwise(widths)):
        raise ValueError("widths must be nonincreasing")
    x, y = widths[0], F(0)
    result = [(x, y)]
    for i, width in enumerate(widths):
        x += width if i % 2 else -width
        y += a*a
        result.append((x, y))
        if i+1 < len(widths):
            a = a**3
            y += a
            result.append((x, y))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true", help="also search for a labelled square")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data, witness=args.witness)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=str))
    return 0 if result["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
