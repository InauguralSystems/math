"""Proof draft A14. Compare only visits to the same squared radius."""
from fractions import Fraction as F
from itertools import pairwise
from math import ceil
import sys

from crossings import passages
from returns import first_hit, main, profile


def spread(knots, cutoff):
    """Maximum equal-level spread and witnesses, including constant segments."""
    levels = {cutoff}
    levels.update(x for x, _ in knots if x > cutoff)
    best = None
    for v in sorted(levels):
        visits = [(p, F(i)) for i, (r, p) in enumerate(knots) if r == v]
        for i, ((r, p), (s, q)) in enumerate(pairwise(knots)):
            if min(r, s) < v < max(r, s):
                t = F(v-r, s-r)
                visits.append((p+t*(q-p), i+t))
        if visits:
            lo, hi = min(visits), max(visits)
            if best is None or hi[0]-lo[0] > best[0]:
                best = hi[0]-lo[0], v, sorted([lo[1], hi[1]])
    if best is None:
        raise ValueError("The path does not reach the cutoff")
    return best


def first_range(knots, a, b):
    """Oscillation of the first-hit lift on [a,b], allowing one-sided limits."""
    values = [first_hit(knots, a)[1]]
    highest = 0
    for (r, p), (s, q) in pairwise(knots):
        lo, hi = max(highest, a), min(s, b)
        if lo < hi:
            values.extend(p+(q-p)*F(v-r, s-r) for v in (lo, hi))
        highest = max(highest, s)
        if highest >= b:
            return max(values)-min(values)
    raise ValueError("The path does not reach the outer level")


def check(data):
    knots, u, v = profile(data)
    b, level, times = spread(knots, u/2)
    h, k = first_range(knots, u, v), first_range(knots, v, 2*v)
    band = F(65, 100)*u, F(85, 100)*u
    count = len(list(passages((x for x, _ in knots), *band)))
    p = k + 6*b + 8
    step, n = ceil(b+2), 2*count+3
    cost = (v/u-1)*(p+1)
    threshold = 2*p + 2*b + 2*n*step + 2
    narrow = cost <= F(1, 1000)
    return {"test": "A14", "status": "certified" if narrow and h > threshold else "inconclusive",
            "B": b, "level": level, "maximizing_times": times, "H": h, "K": k,
            "P": p, "Q": count, "N": n, "L": step, "width_cost": cost,
            "narrow": narrow, "H_must_exceed": threshold}


if __name__ == "__main__":
    sys.exit(main(check, __doc__))
