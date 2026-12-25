#!/usr/bin/env python3
"""Proof draft A24. Check thin elliptical blocks without sampling their turns."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from math import ceil
import sys

from search import _number


def block(n, a, b, c, d, target, turns):
    """Start at semiaxes a,b and interpolate linearly to c,d."""
    required = max(20002, ceil(target/(c*d)))
    if turns is None:
        turns = required
    if type(turns) is not int or turns < 2:
        raise ValueError("supply an integer of at least two turns, or null")
    # The determinant cross term integrates to zero over the full block.
    mean_product = (2*a*b + a*d + c*b + 2*c*d)/6
    u = a + 2*(c-a)/turns
    v = b + 2*(d-b)/turns
    changes = [(a-u)/u, (b-v)/v]
    square = u >= 128*v and max(changes) <= F(1, 10000)
    return {"n": n, "start": [a, b], "end": [c, d], "turns": turns,
            "required_turns": required, "target": target, "area_over_pi": turns*mean_product,
            "diameter_upper": 2*a, "weighted_turns": a*a*turns,
            "two_turn_minima": [u, v], "relative_drops": changes,
            "A21_test": square, "meets_construction": turns >= required and square}


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("cutoffs"), list):
        raise ValueError("expected an object with cutoffs")
    levels = list(map(_number, data["cutoffs"]))
    if len(levels) < 2:
        raise ValueError("each block needs two successive cutoff levels")
    if any(x < y for x, y in pairwise(levels)):
        raise ValueError("cutoffs must be nonincreasing as the radii shrink")
    axes = []
    for n, value in enumerate(levels, 1):
        a = F(1, 2**n)
        if not 0 < value <= a/4:
            raise ValueError(f"cutoff {n} must be positive and at most {a/4}")
        axes.append((a, a*value/16))

    count = len(levels)-1
    raw = data.get("targets", list(range(1, count+1)))
    turns = data.get("turns", [None]*count)
    if not all(isinstance(v, list) and len(v) == count for v in (raw, turns)):
        raise ValueError("supply one target and one turn count per block")
    blocks = []
    for n, (start, end) in enumerate(pairwise(axes), 1):
        target = _number(raw[n-1])
        if target < n:
            raise ValueError(f"target {n} must be at least {n}")
        blocks.append(block(n, *start, *end, target, turns[n-1]))
    ok = all(b["meets_construction"] for b in blocks)
    return {"proof": "Proof draft", "test": "A24", "blocks": blocks,
            "status": "passes" if ok else "inconclusive"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            report = check(json.load(sys.stdin, parse_float=F))
        else:
            with open(args.input, encoding="utf-8") as source:
                report = check(json.load(source, parse_float=F))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["status"] == "passes" else 1


if __name__ == "__main__":
    sys.exit(main())
