#!/usr/bin/env python3
"""A28 / L51. Status: Proof draft. Check signed excursion depths on a vertical return."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
import sys

from endpoint import dot, point, sub
from variation import excursion_data, excursions, integral, validate


def domains(arc):
    """Assign the immediate enclosing excursion on each side of the common line."""
    result = []
    knots = [(F(i), p) for i, p in enumerate(arc)]
    for i, piece in enumerate(excursions(knots)):
        item = excursion_data(piece)
        u, v = item["start"][1], item["end"][1]
        right = piece[1][1][0] > arc[0][0]
        area = item["signed_area"]
        if not area or ((area > 0) != ((v > u) == right)):
            raise ValueError("orientation disagrees with the side and endpoints")
        result.append({"id": i, "interval": item["interval"],
                       "side": "right" if right else "left", "chord": sorted((u, v)),
                       "signed_area": area, "layer_area": abs(area)})

    for side in ("left", "right"):
        group = (e for e in result if e["side"] == side)
        stack = []
        for e in sorted(group, key=lambda e: (e["chord"][0], -e["chord"][1])):
            lo, hi = e["chord"]
            while stack and lo >= stack[-1]["chord"][1]:
                stack.pop()
            e.update(parent=None, height=1, signed_depth=1 if e["signed_area"] > 0 else -1)
            if stack:
                parent = stack[-1]
                if hi > parent["chord"][1] or e["chord"] == parent["chord"]:
                    raise ValueError("nonlaminar chord intervals")
                e["parent"] = parent["id"]
                e["height"] += parent["height"]
                e["signed_depth"] += parent["signed_depth"]
                parent["layer_area"] -= abs(e["signed_area"])
            stack.append(e)
    return result


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("arc"), (tuple, list)):
        raise ValueError("expected a JSON object with arc and epsilon")
    arc = [point(p) for p in data["arc"]]
    validate(arc)
    if arc[0][0] != arc[-1][0]:
        raise ValueError("endpoints must lie on the same vertical line")
    try:
        eps = point((data.get("epsilon"), 0))[0]
    except ValueError as exc:
        raise ValueError("expected a rational epsilon") from exc
    if eps <= 0:
        raise ValueError("epsilon must be positive")
    d2 = max(dot(v, v) for v in (sub(a, b) for a, b in combinations(arc, 2)))
    m = eps // (4*d2)
    pieces = domains(arc)
    signed = -sum(integral(a, b) for a, b in pairwise(arc))
    sides = {s: sum((e["signed_area"] for e in pieces if e["side"] == s), F(0))
             for s in ("left", "right")}
    side = max(sides, key=lambda s: abs(sides[s]))
    sign = 1 if sides[side] >= 0 else -1
    group = [e for e in pieces if e["side"] == side]
    chosen = [e for e in group if sign*e["signed_area"] > 0 and sign*e["signed_depth"] > m]
    selected_area = sum((abs(e["signed_area"]) for e in chosen), F(0))
    tail = sum((e["layer_area"] * max(0, sign*e["signed_depth"]-m) for e in group), F(0))
    lower = eps/2 - m*d2
    hypothesis = abs(signed) > eps
    checks = {
        "signed_identity": sum(sides.values()) == signed,
        "nonnegative_layers": all(e["layer_area"] >= 0 for e in pieces),
        "layer_integrals": all(
            sum(e["layer_area"]*e["signed_depth"] for e in pieces if e["side"] == s) == a
            for s, a in sides.items()),
        "support_bound": sum(e["layer_area"] for e in group) <= d2,
        "selection": selected_area >= tail,
        "lower_bound": tail > lower >= eps/4 if hypothesis else None,
    }
    return {"test": "A28", "lemma": "L51", "status": "Proof draft", "epsilon": eps,
            "diameter_squared": d2, "m": m, "signed_area": signed,
            "absolute_area_sum": sum((abs(e["signed_area"]) for e in pieces), F(0)),
            "side_integrals": sides, "chosen_side": side, "normalizing_sign": sign,
            "excursions": pieces, "selected_ids": [e["id"] for e in chosen],
            "selected_area": selected_area, "tail_integral": tail, "lower_bound": lower,
            "hypothesis": hypothesis, "checks": checks,
            "verified": hypothesis and all(checks.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON input file or - for standard input")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=str))
    return 0 if result["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
