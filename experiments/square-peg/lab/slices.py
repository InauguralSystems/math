#!/usr/bin/env python3
"""Proof draft A26. Integrate height variation over parallel slices of a simple arc."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from endpoint import point
from search import _number
from variation import integral, restrict, validate


def read_arc(data):
    if not isinstance(data, dict) or not isinstance(data.get("arc"), list):
        raise ValueError("expected an object containing an arc")
    arc = [point(p) for p in data["arc"]]
    validate(arc)
    if "interval" in data:
        arc = [p for _, p in restrict(arc, data["interval"])]
    return arc


def crossings(arc, s):
    """Return signed crossings of a level away from vertex abscissas."""
    for i, ((x, y), (u, v)) in enumerate(pairwise(arc)):
        if min(x, u) < s < max(x, u):
            slope = F(v-y, u-x)
            yield i, 1 if x < u else -1, y+(s-x)*slope, slope


def cells(arc):
    for left, right in pairwise(sorted({p[0] for p in arc})):
        yield left, right, list(crossings(arc, (left+right)/F(2)))


def check(data):
    arc = read_arc(data)
    offset = _number(data.get("offset", 0))
    height = max(abs(y-offset) for x, y in arc)
    rows = []
    total = signed = F(0)
    for left, right, hits in cells(arc):
        heights = [y for _, _, y, _ in hits]
        signs = [d for _, d, _, _ in hits]
        if not hits or any(d == e for d, e in pairwise(signs)):
            raise ArithmeticError("expected alternating crossings")
        # The order of heights cannot change inside a cell. Each absolute
        # difference is affine there, so midpoint quadrature is exact.
        variation = sum((abs(b-a) for a, b in pairwise(heights)), F(0))
        density = sum(d*y for _, d, y, _ in hits)
        width = right-left
        total += width*variation
        signed += width*density
        rows.append(dict(cell=[left, right], levels_at_midpoint=heights,
                         edges=[i for i, *_ in hits], directions=signs,
                         variation_area=width*variation, signed_area=width*density))

    direct = sum(integral(a, b) for a, b in pairwise(arc))
    delta = arc[-1][0]-arc[0][0]
    bound = height*abs(delta)+total
    return dict(test="A26", lemma="L49", status="Proof draft", cells=rows,
                integrated_variation=total, integral_by_slices=signed,
                integral_by_edges=direct, offset=offset, adjusted_integral=direct-offset*delta,
                bound=bound, verified=(direct == signed and abs(signed-offset*delta) <= bound))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    args = parser.parse_args()
    try:
        if args.input == "-":
            report = check(json.load(sys.stdin, parse_float=F))
        else:
            with open(args.input, encoding="utf-8") as source:
                report = check(json.load(source, parse_float=F))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
