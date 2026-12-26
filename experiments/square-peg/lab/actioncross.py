#!/usr/bin/env python3
"""Bracket a transverse equal-action crossing on two rectangle families above every square."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from math import ceil, floor, isqrt
from pathlib import Path

from radial import pair
from squarephase import _prefix


GRID = 10**10


def _root(x):
    n = isqrt((x.numerator*GRID**2)//x.denominator)
    lo = F(n, GRID)
    return lo, lo if lo*lo == x else F(n+1, GRID)


def _atan(x):
    """Outward bounds for atan on [0,1] by alternating rational partial sums."""
    if not 0 <= x <= 1:
        raise ValueError("atan argument outside [0,1]")
    power, total = x, F(0)
    for n in range(48):
        total += power/(2*n+1)
        power *= -x*x
    return F(floor(GRID*total), GRID), F(ceil(GRID*(total+power/97)), GRID)


def _endpoint(r, w, integral):
    a = w/2
    lo, hi = _root(r-a*a)
    # delta = pi/2 - beta = 2 atan((a-h)/(a+h)) decreases with h.
    low = 2*_atan((a-hi)/(a+hi))[0]
    high = 2*_atan((a-lo)/(a+lo))[1]
    b0, b1 = integral-w*hi, integral-w*lo
    return dict(r=r, height_half=(lo, hi), B=(b0, b1), dc_dr=(low, high),
                action=(r*low-b1, r*high-b0))


def _branch(upper, edges, limits):
    i, j = edges
    x, p = upper[i]
    u, q = upper[i+1]
    w = upper[j][0]-x
    if not (p < q and upper[j] == (x+w, p) and upper[j+1] == (u+w, q)):
        raise ValueError("Each pair must consist of translated ascending segments")
    a = w/2
    if not a*a+p*p < limits[0] < limits[1] < a*a+min(a, q)**2:
        raise ValueError("Require interior acute rectangles throughout the bracket")
    integral = sum((t-s)*(y+z) for (s, y), (t, z) in pairwise(upper[i:j+1]))
    return dict(edges=edges, width=w, twice_integral=integral,
                ends=[_endpoint(r, w, integral) for r in limits])


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("upper"), list):
        raise ValueError("Supply a piecewise linear upper graph")
    upper = list(map(pair, data["upper"]))
    if any(y <= 0 for _, y in upper) or any(a[0] >= b[0] for a, b in pairwise(upper)):
        raise ValueError("Require positive heights and strictly increasing abscissae")
    edges = data.get("ramps")
    if (not isinstance(edges, list) or len(edges) != 4 or
            any(type(i) is not int or not 0 <= i < len(upper)-1 for i in edges)
            or any(i >= j for i, j in pairwise(edges))):
        raise ValueError("Supply four strictly ordered upper segment indices")
    limits = pair(data.get("bracket"))
    square_bound = 2*max(h for _, h in upper)**2
    if limits[0] <= square_bound:
        raise ValueError("Bracket must lie above the strip bound for all squares")
    polygon = [(x, -y) for x, y in upper]+upper[::-1]
    area = _prefix(polygon+polygon[:1])[-1]
    left, right = (_branch(upper, e, limits) for e in (edges[:2], edges[2:]))
    if left["width"] >= right["width"]:
        raise ValueError("Require the left rectangle to be narrower")
    # Both derivatives decrease in r. The narrower rectangle has larger beta.
    gap = right["ends"][1]["dc_dr"][0]-left["ends"][0]["dc_dr"][1]
    difference = []
    for x, y in zip(left["ends"], right["ends"]):
        l, u = x["action"]
        p, q = y["action"]
        difference.append((l-q, u-p))
    crossing = (gap > 0 and difference[0][0] > 0 and difference[1][1] < 0
                and max(difference[0][1], -difference[1][0]) < area/2)
    return dict(status="certified" if crossing else "inconclusive",
                polygon=polygon, area=area, square_J_upper_bound=square_bound,
                bracket=limits, branches=[left, right], action_difference=difference,
                beta_separation_lower_bound=gap)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(), parse_float=F))
    except (ValueError, ArithmeticError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))
    raise SystemExit(int(result["status"] != "certified"))
