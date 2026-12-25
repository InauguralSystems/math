#!/usr/bin/env python3
"""Proof draft A66 / L89. Exact tests at two marked tips of a Jordan polygon."""
import argparse
from fractions import Fraction as F
import json
from math import ceil
import sys

import components
import search
from sectors import _square


def _normalize(path, p, q):
    x0, y0 = path[p]
    dx, dy = path[q][0]-x0, path[q][1]-y0
    norm = dx*dx+dy*dy
    return [(F((x-x0)*dx+(y-y0)*dy, norm), F((y-y0)*dx-(x-x0)*dy, norm))
            for x, y in path[:-1]]


def _arms(points, p, q):
    """Both paths start at p. Each node records index, horizontal distance, height."""
    n = len(points)
    arms = {}
    for step in (1, -1):
        indices = [(p+step*i) % n for i in range((step*(q-p)) % n+1)]
        side = {1 if points[i][1] > 0 else -1 if points[i][1] < 0 else 0
                for i in indices[1:-1]}
        if len(side) != 1 or 0 in side or next(iter(side)) in arms:
            raise ValueError("the two open arms must lie strictly on opposite sides")
        if any(not 0 < points[i][0] < 1 for i in indices[1:-1]):
            raise ValueError("each open arm must project strictly between the tips")
        arms[side.pop()] = [(i, points[i][0], abs(points[i][1])) for i in indices]
    return arms


def _ray(arm, slope):
    """Squared distance intervals on one extreme ray, including isolated hits."""
    intervals = []
    previous = None
    for _, r, v in arm:
        if v != slope*r:
            previous = None
            continue
        d = r*r+v*v
        intervals.append((d, d) if previous is None else (min(previous, d), max(previous, d)))
        previous = d
    return intervals


def _sector(arms):
    upper, lower = arms[1], arms[-1]
    a, b = (max(v/r for _, r, v in arm[1:]) for arm in (upper, lower))
    if a*b > 1:
        raise ValueError("a tip has sector aperture greater than 90 degrees")
    if a*b == 1:
        for lo, hi in _ray(upper, a):
            for l, h in _ray(lower, b):
                if min(hi, h) > 0 and max(lo, l) <= min(hi, h):
                    raise ValueError("equal-radius perpendicular contacts at a tip")
    return dict(upper_slope=str(a), lower_slope=str(b), right_angle=a*b == 1)


def _clip(inequalities, strict):
    """Intersection of affine half-lines with [0,1], given endpoint values."""
    lo, hi = F(0), F(1)
    for a, b in inequalities:
        if a == b:
            if a < 0 or (strict and not a):
                return None
        elif a < b:
            lo = max(lo, a/(a-b))
        else:
            hi = min(hi, a/(a-b))
    if hi < lo or (strict and hi == lo):
        return None
    return lo, hi


def _opposite(arm, r, s):
    """Exact E(2r) and simultaneous search for B in the two strict ratio tests."""
    alpha, beta = s*s/(1+s*s), s*s/(1-s+s*s)
    peak = slope = cost = F(0)
    witness = None
    for (i, x, y), (j, z, w) in zip(arm, arm[1:]):
        peak = max(peak, y)
        if x:
            slope = max(slope, y/x)
        window = 2*r-x, 2*r-z
        part = _clip([window], False)
        if part:
            # On this edge the reversal is max(0, peak minus current height).
            cost = max(cost, *(peak-y-t*(w-y) for t in part))
        if witness is not None:
            continue
        inequalities = [window, (peak-y-alpha*x, peak-w-alpha*z)]
        if slope <= beta:
            # A larger slope must then occur at B itself.
            inequalities.append((y-beta*x, w-beta*z))
        part = _clip(inequalities, True)
        if part:
            t = sum(part)/2
            d, v = x+t*(z-x), y+t*(w-y)
            witness = dict(edge=[i, j], fraction=str(t), r=str(d), height=str(v),
                           reversal=str(peak-v), tail_slope=str(max(slope, v/d)))
    return cost, dict(reversal_ratio_threshold=str(alpha),
                      slope_threshold=str(beta), witness=witness)


def _probe(time, x, y, arms):
    sign = 1 if y > 0 else -1
    u, s = abs(y), abs(y)/x
    cost, ratios = _opposite(arms[-sign], x, s)
    count = ceil(u/cost) if cost else None
    total = count*u-count*(count-1)*cost/2 if count else None
    failures = []
    if u >= x:
        failures.append("inclination")
    if total is None or total >= x:
        failures.append("series")
    if ratios["witness"] is None:
        failures.append("ratios")
    return dict(time=str(time), arm="upper" if sign == 1 else "lower",
                r=str(x), height=str(u), slope=str(s), E=str(cost),
                terms=count, series=str(total) if total is not None else "infinite",
                ratios=ratios, failures=failures)


def tips(data, *, witness=False):
    path, scale, orientation = components._polygon(data, None)
    n = len(path)-1
    marks = data.get("tips")
    if (not isinstance(marks, list) or len(marks) != 2 or
            any(type(i) is not int or not 0 <= i < n for i in marks) or
            marks[0] == marks[1]):
        raise ValueError(f"tips must give two distinct vertex indices in 0..{n-1}")
    p, q = marks
    points = _normalize(path, p, q)
    forward = _arms(points, p, q)
    reverse = {k: [(i, 1-x, v) for i, x, v in reversed(arm)] for k, arm in forward.items()}
    raw = data.get("probes", [i for i in range(n) if i not in marks])
    if not isinstance(raw, list) or not raw:
        raise ValueError("probes must be a nonempty list of polygon times")
    probes = []
    for value in raw:
        t = search._number(value)
        if not 0 <= t < n or t in marks:
            raise ValueError(f"probe times must be in [0,{n}) away from both tips")
        i = int(t)
        x, y = (a+(t-i)*(b-a) for a, b in zip(points[i], points[(i+1) % n]))
        probes.append((t, x, y))

    results = []
    for tip, arms in ((p, forward), (q, reverse)):
        sector = _sector(arms)
        rows = [_probe(t, x if tip == p else 1-x, y, arms) for t, x, y in probes]
        results.append(dict(tip=tip, sector=sector, probes=rows,
                            excluded=any(row["failures"] for row in rows)))
    report = dict(status="Proof draft", test="A66", lemma="L89",
                  polygon_orientation=orientation, tips=results,
                  both_excluded=all(test["excluded"] for test in results))
    if witness and report["both_excluded"]:
        report["square"] = _square(path, scale, orientation, F(0))
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true", help="seek an ordered square on success")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as source:
                data = json.load(source, parse_float=F)
        report = tips(data, witness=args.witness)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
