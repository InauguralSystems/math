#!/usr/bin/env python3
"""Proof draft A31 (L54). Horizontal step tests for two polygonal paths."""
import argparse
from fractions import Fraction
from itertools import pairwise
import json
from math import ceil
from pathlib import Path
import sys

from endpoint import point
from passages import extremes


def mismatch_bound(path, lo, hi, e, g, count):
    """Upper bound on a sum of at most count oscillations at g-separated levels."""
    if not count or not e:
        return Fraction(0)
    cuts = sorted({lo, hi} | {s for x, _ in path for s in (x-e, x+e) if lo < s < hi})
    heights = [extremes(path, x-e, x+e) for x in cuts]
    spread = [v-u for u, v in heights]
    # On a cell each ordinate extremum comes from a fixed vertex or an
    # affine cut point. Thus spread is bounded by the larger endpoint value.
    cells = [(max(spread[i], spread[i+1]), ceil((v-u)/g))
             for i, (u, v) in enumerate(pairwise(cuts))]
    total = Fraction(0)
    for weight, capacity in sorted(cells, reverse=True):
        used = min(count, capacity)
        total += used*weight
        count -= used
        if not count:
            break
    return total


def check(data):
    if not isinstance(data, dict):
        raise ValueError("expected an object with lower, upper and band")
    paths = []
    for key in ("lower", "upper"):
        raw = data.get(key)
        if not isinstance(raw, (list, tuple)) or len(raw) < 2:
            raise ValueError(f"{key} must have at least two vertices")
        paths.append([point(p) for p in raw])
    lower, upper = paths
    a, b = point(data.get("band"))
    xs, ys = zip(*upper)
    L, R = min(xs), max(xs)
    if not L < a < b < R:
        raise ValueError("band must increase strictly inside the upper horizontal range")
    bottom = [y for _, y in lower]
    e = max(bottom)-min(bottom)
    g, G = min(ys)-max(bottom), max(ys)-min(bottom)
    left, right = sorted([lower[0][0], lower[-1][0]])
    reasons = []
    if g <= 0:
        reasons.append("the upper path needs strictly positive global separation")
    if left >= L-e or right <= R+e:
        reasons.append("the lower endpoints must extend strictly beyond [L-e,R+e]")
    if b-a < G:
        reasons.append("the band needs width at least G")

    out = {"test": "A31", "proof": "Proof draft", "band": [a, b], "upper_extent": [L, R],
           "e": e, "g": g, "G": G, "regions": {}, "margins": {}, "case": None,
           "method": None, "reasons": reasons, "status": "inconclusive"}
    if reasons:
        return out

    for name, lo, hi in (("left", L, L), ("middle", a, b), ("right", R, R)):
        p = extremes(lower, lo-e, hi+e)
        q = extremes(upper, lo, hi)
        out["regions"][name] = {"lower": p, "upper": q, "d": q[0]-p[1], "D": q[1]-p[0]}
    for name, lo, hi in (("left", L, a), ("right", b, R)):
        n = ceil((hi-lo)/g)
        out["regions"][name].update(steps=n, M=mismatch_bound(lower, lo, hi, e, g, n-1))

    middle = out["regions"]["middle"]
    ends = [out["regions"][name] for name in ("left", "right")]
    # For a height test take the best of all upper contacts at either end.
    for method in ("height", "adjusted_height", "gap"):
        if method == "gap":
            high = middle["d"]-max(end["D"]+end["M"] for end in ends)
            low = min(end["d"]-end["M"] for end in ends)-middle["D"]
        else:
            costs = [end["steps"]*e if method == "height" else e+end["M"] for end in ends]
            high = middle["upper"][0]-max(end["upper"][0]+c for end, c in zip(ends, costs))
            low = min(end["upper"][1]-c for end, c in zip(ends, costs))-middle["upper"][1]
        out["margins"][method] = {"H": high, "L": low}
        if out["case"] is None and max(high, low) > 0:
            out.update(case="H" if high > 0 else "L", method=method, status="certified")
    if out["case"] is None:
        reasons.append("no strictly positive comparison margin")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        result = check(json.loads(raw, parse_float=Fraction))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=str))
    return 0 if result["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
