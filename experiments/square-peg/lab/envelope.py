#!/usr/bin/env python3
"""Proof draft (L74). Exact local envelope checks on moving disk profiles."""
import argparse
from bisect import bisect_right
from fractions import Fraction as F
from itertools import pairwise
import json
from math import ceil
import sys

from directional import distance2, hull
from search import _number

TURN = F(3, 2)


def narrowest(profile):
    """Shortest radius interval with lift oscillation >= 3/2 turns, or None."""
    best = None
    for x, y in profile:
        for (a, u), (b, v) in pairwise(profile):
            if u == v:
                continue
            for goal in (y-TURN, y+TURN):
                t = (goal-u)/(v-u)
                if 0 <= t <= 1:
                    z = a+t*(b-a)
                    candidate = abs(z-x), (z+x)/2
                    if best is None or candidate < best:
                        best = candidate
    return best


def value(profile, x):
    i = min(bisect_right(profile, x, key=lambda p: p[0]), len(profile)-1)
    (a, u), (b, v) = profile[i-1], profile[i]
    return u+(v-u)*(x-a)/(b-a)


def restrict(profile, a, b):
    return ([(a, value(profile, a))] + [(x, y) for x, y in profile if a < x < b]
            + [(b, value(profile, b))])


def oscillation(profile):
    ys = [y for _, y in profile]
    return max(ys)-min(ys)


def mean_abs(profile, baseline):
    area = 0
    for (a, x), (b, y) in pairwise(profile):
        u, v = x-baseline, y-baseline
        height = (u*u+v*v)/(abs(u)+abs(v)) if u*v < 0 else abs(u)+abs(v)
        area += (b-a)*height/2
    return area/(profile[-1][0]-profile[0][0])


def tail_bound(kappa, depth):
    # w/L = 2**depth. Each doubling costs at most 1 in integral ds/s.
    return TURN*(1+21*depth/kappa)


def read(data):
    if not isinstance(data, dict) or not isinstance(data.get("samples"), list):
        raise ValueError("expected samples, kappa and lambda")
    k, lam = _number(data.get("kappa")), _number(data.get("lambda"))
    rows = data["samples"]
    if not 0 < k <= lam < 1 or len(rows) < 2:
        raise ValueError("require 0 < kappa <= lambda < 1 and at least two samples")
    if any(not isinstance(row, (list, tuple)) or len(row) != 4 for row in rows):
        raise ValueError("samples must be [radius, center_x, center_y, lift_in_turns]")
    rows = [tuple(map(_number, row)) for row in rows]
    slopes = []
    for (a, x, y, _), (b, u, v, _) in pairwise(rows):
        if b <= a:
            raise ValueError("radii must be strictly increasing")
        slopes.append(((u-x)/(b-a), (v-y)/(b-a)))
    a, b = rows[0][0], rows[-1][0]
    if 256*(b-a) > a+b:
        raise ValueError("window width must be at most midpoint radius / 128")
    if (distance2(hull(slopes)) < k*k or
            max(x*x+y*y for x, y in slopes) > lam*lam):
        raise ValueError("center slope hull does not certify the requested bounds")
    return k, lam, [(x, y) for x, _, _, y in rows]


def check(data):
    k, lam, profile = read(data)
    (a, start), (b, end) = profile[0], profile[-1]
    q, w = (a+b)/2, b-a
    core = restrict(profile, q-w/8, q+w/8)
    narrow = narrowest(profile)
    out = dict(lemma="L74", proof="Proof draft", width=w, midpoint=q,
               minimum_turn_width=narrow[0] if narrow else None,
               exceptional_radius=narrow[1] if narrow else None)
    violations = []
    s = narrow[1] if narrow else q
    central = narrow is not None and abs(s-q) <= w/4
    if central:
        out["case"] = "central"
        L = (1-lam)*w/256
        lo, hi = (s-2*L)**2, (s+2*L)**2
        margins = dict(band=5*(s-2*w)**2/4-(s+2*w)**2,
                       initial=2*lo-hi-(s-64*L)**2, final=(s+64*L)**2-2*hi+lo)
        if min(margins.values()) <= 0:
            raise ArithmeticError("invalid frozen-center margins")
        tails = [oscillation(restrict(profile, a, s-L)),
                 oscillation(restrict(profile, s+L, b))]
        depth = (ceil(w/L)-1).bit_length()
        limit = tail_bound(k, depth)
        N = ceil(max(tails)+F(1, 3))
        G = 4*N+F(9, 4)
        uniform = 4*ceil(limit+F(1, 3))+F(9, 4)
        out.update(middle_half_width=L, squared_margins=margins, tail_spans=tails,
                   tail_bound=limit, N=N, absolute_net=abs(end-start),
                   strict_net_bound=G, uniform_strict_net_bound=uniform)
        if max(tails) > limit:
            violations.append("tail")
        if abs(end-start) >= G:
            violations.append("plateau")
        base = start
        budget = uniform+tail_bound(k, 5)
    else:
        out["case"] = "peripheral" if narrow else "short"
        base = core[0][1]
        budget = tail_bound(k, 3) if narrow else TURN
        if oscillation(core) > budget:
            violations.append("core")

    probes = []
    for depth in (4, 8, 12, 16):
        gap = w/(1 << depth)
        bound = uniform+tail_bound(k, depth) if central else budget
        pieces = [(q-w/8, min(q+w/8, s-gap)), (max(q-w/8, s+gap), q+w/8)]
        actual = max(abs(y-base) for l, h in pieces if l <= h
                     for _, y in restrict(profile, l, h))
        probes.append(dict(depth=depth, outside_max=actual, bound=bound,
                           exceptional_fraction_at_most=F(8, 1 << depth)))
        if actual > bound:
            violations.append(f"envelope at depth {depth}")
    mean = mean_abs(core, base)
    if mean > budget:
        violations.append("mean")
    return dict(out, baseline=base, core_mean_abs_deviation=mean,
                core_mean_bound=budget, probes=probes, violations=violations,
                status="square_forced" if violations else "inconclusive")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON input or - for standard input")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(out, indent=2, default=str))
    return 0 if out["status"] == "square_forced" else 1


if __name__ == "__main__":
    sys.exit(main())
