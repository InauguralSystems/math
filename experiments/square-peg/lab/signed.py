#!/usr/bin/env python3
"""Proof draft A25 (L48). Exact signed return costs on two polygonal passages."""
import argparse
from fractions import Fraction
from itertools import pairwise
import json
from pathlib import Path
import sys

import passages
from search import _number


def primitive(arc):
    """Vertex values of the signed integral of y dx, starting at zero."""
    values = [Fraction(0)]
    for (x, y), (u, v) in pairwise(arc):
        values.append(values[-1] + Fraction((u-x)*(v+y), 2))
    return values


def contacts(arc, values, level):
    """All point contacts and endpoints of vertical contacts in traversal order."""
    for i, ((x, y), (u, v)) in enumerate(pairwise(arc)):
        if x == level:
            yield {"time": Fraction(i), "y": y, "primitive": values[i]}
        elif min(x, u) < level < max(x, u):
            t = Fraction(level-x, u-x)
            ordinate = y + t*(v-y)
            action = values[i] + Fraction((level-x)*(y+ordinate), 2)
            yield {"time": i+t, "y": ordinate, "primitive": action}
    if arc[-1][0] == level:
        yield {"time": Fraction(len(arc)-1), "y": arc[-1][1], "primitive": values[-1]}


def window_cost(arc, window, values=None):
    """Largest primitive spread on a common vertical level in a closed window."""
    lo, hi = window
    levels = sorted({lo, hi} | {x for x, _ in arc if lo < x < hi})
    if values is None:
        values = primitive(arc)
    best = {"S": Fraction(0), "level": None, "minimum": None, "maximum": None}
    # Between event levels each pair of crossing edges gives a monotone
    # difference: its derivative is their height difference, of fixed sign.
    for level in levels:
        hits = list(contacts(arc, values, level))
        if not hits:
            continue
        first = min(hits, key=lambda h: h["primitive"])
        last = max(reversed(hits), key=lambda h: h["primitive"])
        spread = last["primitive"] - first["primitive"]
        if best["level"] is None or spread > best["S"]:
            best = {"S": spread, "level": level, "minimum": first, "maximum": last}
    best["levels_checked"] = len(levels)
    return best


def check(data):
    """Apply the A25 sufficient test. The input schema is shared with A19."""
    base = passages.check(data)
    arcs = {}
    for key in ("lower", "upper"):
        arc = [tuple(map(_number, p)) for p in data[key]]
        if arc[0][0] > arc[-1][0]:
            arc.reverse()
        arcs[key] = (arc, primitive(arc))

    rows = base["slabs"]
    left, middle, right = rows
    lower, _ = arcs["lower"]
    lo, hi = lower[0][0], lower[-1][0]
    reasons = []
    if not lo < left["slab"][0] or not right["slab"][1] < hi:
        reasons.append("test slabs need strict clearance from the passage ends")

    for label, row in zip(("left", "middle", "right"), rows):
        if row["d"] <= 0:
            reasons.append(f"{label} slab needs a strictly positive gap")
        elif label != "middle":
            costs = {key: [window_cost(arc, window, values) for window in row["windows"]]
                     for key, (arc, values) in arcs.items()}
            row["signed_returns"] = costs
            row["E"] = sum(item["S"] for pair in costs.values() for item in pair)

    margins = None
    case = None
    if all(row["d"] > 0 for row in rows):
        ends = (left, right)
        margins = {
            "H": middle["d"]**2 - max(e["D"]**2 + 2*e["E"] for e in ends),
            "L": min(e["d"]**2 - (e["D"]-e["d"])**2 - 2*e["E"] for e in ends)
                 - middle["D"]**2,
        }
        case = next((k for k, margin in margins.items() if margin > 0), None)
        if case is None:
            reasons.append("neither signed strict inequality holds")
    return {"test": "A25", "proof": "Proof draft", "height": base["height"],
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
