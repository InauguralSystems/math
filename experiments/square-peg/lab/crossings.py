"""Proof draft A12. Count crossings and test for a concentrated winding burst."""
from fractions import Fraction as F
from math import ceil
import sys

from returns import main, max_return, oscillation, profile


def passages(radii, lower, upper):
    """Pairs of knot indices witnessing a maximum family of disjoint passages.

    A linear segment visits the two closed sides in endpoint order. Deleting
    interior knots and merging repeated sides leaves alternating visits.
    """
    if lower >= upper:
        raise ValueError("The band must have positive width")
    previous, index = 0, None
    for i, r in enumerate(radii):
        side = -1 if r <= lower else 1 if r >= upper else 0
        if side:
            if previous and previous != side:
                yield index, i
            previous, index = side, i


def check(data):
    knots, u, v = profile(data)
    return compare(knots, u, v, u, max_return(knots, u/2))


def compare(knots, u, v, base, return_data):
    """Use a common band and return bound at base for a nested interval."""
    if not base <= u < v <= F(101, 100)*base:
        raise ValueError("The burst must be inside the base interval")
    band = (F(65, 100)*base, F(85, 100)*base)
    runs = list(passages((r for r, _ in knots), *band))
    c, times = return_data
    h, k = oscillation(knots, u, v), oscillation(knots, v, 2*v)
    p = k + 2*(c+4)
    width_cost = (v/u-1)*(p+1)
    step, n = ceil(c+2), 2*len(runs)+3
    threshold = 4*c+p+2*(c+1)+2*(p+2*n*step+2)
    narrow = width_cost <= F(1, 1000)
    return {"test": "A12", "status": "certified" if narrow and h > threshold else "inconclusive",
            "band": band, "passage_knots": runs, "Q": len(runs),
            "C": c, "maximizing_times": times, "H": h, "K": k,
            "P": p, "L": step, "N": n, "width_cost": width_cost,
            "narrow": narrow, "H_must_exceed": threshold}


if __name__ == "__main__":
    sys.exit(main(check, __doc__))
