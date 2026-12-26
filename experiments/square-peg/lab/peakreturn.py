#!/usr/bin/env python3
"""Certify robust interior distance extrema on a product of two polygon arcs."""
import argparse
from fractions import Fraction as F
from itertools import chain, pairwise, product
import json
from pathlib import Path

from components import _polygon
from diamphase import _range
from endpoint import sub
from search import _number


def _arc(vertices, ends):
    n = len(vertices)
    if not isinstance(ends, list) or len(ends) != 2 or any(
            type(i) is not int or not 0 <= i < n for i in ends):
        raise ValueError("each arc needs two zero-based vertex indices")
    i, j = ends
    if i == j:
        raise ValueError("arc endpoints must differ")
    return vertices[i:j+1] if i < j else vertices[i:] + vertices[:j+1]


def _bounds(cells):
    # Each edge pair maps to a parallelogram under subtraction. A singleton
    # edge on one side recovers all distances along a product boundary cell.
    low, high = None, 0
    for left, right in cells:
        a, b = _range([sub(x, z) for x, z in product(left, right)])
        low = a if low is None else min(low, a)
        high = max(high, b)
    return low, high


def _gap(a, b, epsilon):
    """Exact test for sqrt(a) - sqrt(b) > 4 epsilon, all inputs nonnegative."""
    delta = a - b - 16*epsilon**2
    return delta > 0 and delta**2 > 64*epsilon**2*b


def check(data):
    path, scale, _ = _polygon(data, None)
    vertices = [(F(x, scale), F(y, scale)) for x, y in path[:-1]]
    arcs = data.get("arcs")
    if not isinstance(arcs, list) or len(arcs) != 2:
        raise ValueError("give two disjoint arcs")
    left, right = (_arc(vertices, ends) for ends in arcs)
    if set(left).intersection(right):
        raise ValueError("arcs must be disjoint including endpoints")
    epsilon = _number(data.get("epsilon", 0))
    if epsilon < 0:
        raise ValueError("epsilon must be nonnegative")

    lo, hi = _bounds(product(pairwise(left), pairwise(right)))

    def endpoints(arc):
        return [(arc[0],), (arc[-1],)]

    blo, bhi = _bounds(chain(product(endpoints(left), pairwise(right)),
                             product(pairwise(left), endpoints(right))))
    certified = []
    if _gap(blo, lo, epsilon):
        certified.append("minimum")
    if _gap(hi, bhi, epsilon):
        certified.append("maximum")
    return dict(epsilon=epsilon, product_squared=[lo, hi], boundary_squared=[blo, bhi],
                certified=certified, status="certified" if certified else "inconclusive")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        report = check(json.loads(args.input.read_text(), parse_float=F))
    except (OSError, ValueError, ArithmeticError) as error:
        parser.error(str(error))
    print(json.dumps(report, default=str, indent=2))


if __name__ == "__main__":
    main()
