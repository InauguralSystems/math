#!/usr/bin/env python3
"""Proof draft A19 (L42). Test two polygonal passages for a square."""
import argparse
from fractions import Fraction
from itertools import pairwise
import json
from pathlib import Path
import sys

from endpoint import intersects, point, validate
from search import _number


def passage(values, name):
    if not isinstance(values, (list, tuple)) or len(values) < 2:
        raise ValueError(f"{name} must contain at least two vertices")
    arc = [point(p) for p in values]
    if arc[0][0] > arc[-1][0]:
        arc.reverse()
    left, right = arc[0][0], arc[-1][0]
    if left == right or any(not left < x < right for x, _ in arc[1:-1]):
        raise ValueError(f"{name} must meet its end fibers only at its endpoints")
    # The strict left fiber makes this auxiliary observer safe for validate().
    validate(arc, (left, arc[0][1]+1))
    return arc


def extremes(arc, lo, hi):
    """Heights on a closed slab, including every visit and both boundary cuts."""
    heights = [y for x, y in arc if lo <= x <= hi]
    for (x, y), (u, v) in pairwise(arc):
        for cut in (lo, hi):
            if min(x, u) < cut < max(x, u):
                heights.append(y+(v-y)*(cut-x)/(u-x))
    return [min(heights), max(heights)]


def obstructions(arc, windows):
    """Non-rightward edges whose closed horizontal projections touch a window."""
    return [i for i, (p, q) in enumerate(pairwise(arc))
            if q[0] <= p[0] and any(q[0] <= hi and lo <= p[0] for lo, hi in windows)]


def check(data):
    if not isinstance(data, dict):
        raise ValueError("expected an object with lower, upper and centers")
    lower, upper = (passage(data.get(name), name) for name in ("lower", "upper"))
    left, right = lower[0][0], lower[-1][0]
    if (left, right) != (upper[0][0], upper[-1][0]):
        raise ValueError("the two passages must have the same horizontal extent")
    if any(intersects(a, b, c, d) for a, b in pairwise(lower) for c, d in pairwise(upper)):
        raise ValueError("the two passages must be disjoint")
    raw = data.get("centers")
    if not isinstance(raw, (list, tuple)) or len(raw) != 3:
        raise ValueError("centers must be [left test, middle test, right test]")
    centers = list(map(_number, raw))
    if not left < centers[0] < centers[1] < centers[2] < right:
        raise ValueError("centers must increase strictly inside the horizontal extent")

    heights = [y for _, y in lower+upper]
    height = max(heights)-min(heights)
    reasons = []
    if not left+height/2 < centers[0] or not centers[2] < right-height/2:
        reasons.append("test slabs need strict clearance from the passage ends")

    rows = []
    for name, x in zip(("left", "middle", "right"), centers):
        slab = [x-height/2, x+height/2]
        a, b = extremes(lower, *slab), extremes(upper, *slab)
        d, D = b[0]-a[1], b[1]-a[0]
        row = {"x": x, "slab": slab, "lower": a, "upper": b, "d": d, "D": D}
        if d <= 0:
            reasons.append(f"{name} slab needs a strictly positive gap")
        elif name != "middle":
            windows = [[x-D/2, x-d/2], [x+d/2, x+D/2]]
            bad = {"lower": obstructions(lower, windows), "upper": obstructions(upper, windows)}
            row.update(windows=windows, obstructing_edges=bad)
            if any(bad.values()):
                reasons.append(f"{name} corner windows fail the graph test")
        rows.append(row)

    ends = (rows[0], rows[2])
    margins = {
        "H": rows[1]["d"]-max(e["D"] for e in ends),
        "L": min(e["d"]**2-(e["D"]-e["d"])**2 for e in ends)-rows[1]["D"]**2,
    }
    case = next((k for k, margin in margins.items() if margin > 0), None)
    if case is None:
        reasons.append("neither strict inequality holds")
    return {"test": "A19", "proof": "Proof draft", "height": height,
            "center_interval": [centers[0], centers[2]], "slabs": rows,
            "margins": margins, "case": None if reasons else case, "reasons": reasons,
            "status": "inconclusive" if reasons else "certified"}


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
