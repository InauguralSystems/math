#!/usr/bin/env python3
"""Proof draft A23 (L46). Test polygonal passages using bounds on return areas."""
import argparse
from fractions import Fraction
from itertools import pairwise
import json
from pathlib import Path
import sys

import passages
from search import _number


def level_bounds(arc, s):
    """Two area bounds for disjoint returns to x=s, on a rational polyline."""
    cuts = [arc[0]]
    for (x, y), (u, v) in pairwise(arc):
        if min(x, u) < s < max(x, u):
            cuts.append((s, y + (v-y)*Fraction(s-x, u-x)))
        cuts.append((u, v))
    hits = [i for i, (x, _) in enumerate(cuts) if x == s]
    if len(hits) < 2:
        return Fraction(0), Fraction(0)

    # All exact returns lie in this one time interval. A vertical edge on
    # the cut contributes both its ends, even if it is the only contact.
    span = cuts[hits[0]:hits[-1]+1]
    xs, ys = zip(*span)
    vx = sum(abs(b-a) for a, b in pairwise(xs))
    vy = sum(abs(b-a) for a, b in pairwise(ys))
    # The horizontal variation of a return is at least twice its width.
    return ((max(ys)-min(ys))*Fraction(vx, 2), (max(xs)-min(xs))*vy)


def window_bound(arc, window):
    """Uniform upper bound for all levels of one closed window."""
    lo, hi = window
    levels = sorted({lo, hi} | {x for x, _ in arc if lo < x < hi})
    costs = [level_bounds(arc, s) for s in levels]
    worst = None
    # Include singleton windows. Between events the horizontal range and
    # variation of the first-to-last span are constant (or both zero).
    # Its vertical range is convex and its vertical variation affine.
    for i in range(max(1, len(levels)-1)):
        j = min(i+1, len(levels)-1)
        h = max(costs[i][0], costs[j][0])
        w = max(costs[i][1], costs[j][1])
        # Maximize each bound separately BEFORE taking the smaller one.
        if worst is None or min(h, w) > worst["bound"]:
            worst = {"bound": min(h, w), "interval": [levels[i], levels[j]],
                     "height_times_half_x_variation": h, "width_times_y_variation": w,
                     "levels_checked": len(levels)}
    return worst


def check(data):
    """Apply A23 to the same input as passages.check, with exact arithmetic."""
    base = passages.check(data)
    # A19 has validated both paths, their disjointness and the center order.
    arcs = {key: [tuple(map(_number, p)) for p in data[key]] for key in ("lower", "upper")}
    rows = base["slabs"]
    left, middle, right = rows
    lo, hi = sorted((arcs["lower"][0][0], arcs["lower"][-1][0]))
    reasons = []
    if not lo < left["slab"][0] or not right["slab"][1] < hi:
        reasons.append("test slabs need strict clearance from the passage ends")

    for label, row in zip(("left", "middle", "right"), rows):
        if row["d"] <= 0:
            reasons.append(f"{label} slab needs a strictly positive gap")
        elif label != "middle":
            bounds = {key: [window_bound(arc, window) for window in row["windows"]]
                      for key, arc in arcs.items()}
            row["return_bounds"] = bounds
            row["E"] = sum(b["bound"] for pair in bounds.values() for b in pair)

    case = None
    margins = None
    if all(row["d"] > 0 for row in rows):
        ends = (left, right)
        margins = {
            "H": middle["d"]**2 - max(e["D"]**2 + 2*e["E"] for e in ends),
            "L": min(e["d"]**2 - (e["D"]-e["d"])**2 - 2*e["E"] for e in ends)
                 - middle["D"]**2,
        }
        case = next((k for k, margin in margins.items() if margin > 0), None)
        if case is None:
            reasons.append("neither corrected strict inequality holds")
    return {"test": "A23", "proof": "Proof draft", "height": base["height"],
            "center_interval": base["center_interval"], "slabs": rows,
            "a19_case": base["case"], "margins": margins, "case": None if reasons else case,
            "reasons": reasons, "status": "inconclusive" if reasons else "certified"}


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
