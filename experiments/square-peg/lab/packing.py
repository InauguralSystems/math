#!/usr/bin/env python3
"""Proof draft A77 / L100. Exact integrals of two weighted drop envelopes."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

import components
import search
import secant
import tips
from sectors import _square


def _restricted_peak(prefix):
    """Largest prefix height with horizontal distance at most the probe's."""
    R = prefix[-1][1]
    peak = max(h for _, x, h in prefix if x <= R)
    for (_, x, h), (_, y, k) in pairwise(prefix):
        if min(x, y) < R < max(x, y):
            peak = max(peak, h+(k-h)*(R-x)/(y-x))
    return peak


def _clip(poly, values):
    """Clip even a point or segment, keeping the closed side values >= 0."""
    out = []
    for i, p in enumerate(poly):
        a, b = values[i-1], values[i]
        if a*b < 0:
            out.append(tuple((a*x-b*y)/(a-b) for x, y in zip(p, poly[i-1])))
        if b >= 0:
            out.append(p)
    return out


def _cell(zedge, bedge, same, R, H, a, lam):
    """Closure of positive-contribution pairs on two fixed polygon edges."""
    def margins(z, b):
        x, u = secant._mix(zedge, z)
        y, v = secant._mix(bedge, b)
        w, d = y-x, u-v
        c = w-v
        # All except the last must be strictly positive.
        return (x, 1-y, R-w, c-a, R+c-y, R+d-y, d-lam*w,
                b-z if same else F(1), H-c)

    poly = [(F(x), F(y)) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]
    for j in range(9):
        poly = _clip(poly, [margins(*p)[j] for p in poly])
        if not poly:
            return None
    middle = tuple(sum(column)/len(poly) for column in zip(*poly))
    if min(margins(*middle)[:-1]) <= 0:
        return None
    return poly, middle


def _roof(points, limit):
    """Upper boundary of a finite convex hull, clipped to [0,limit]."""
    high = {}
    for x, y in points:
        high[x] = max(y, high.get(x, y))
    hull = []
    for p in sorted(high.items()):
        while len(hull) >= 2 and components._turn(hull[-2], hull[-1], p) >= 0:
            hull.pop()
        hull.append(p)
    for (x, y), (u, v) in pairwise(hull):
        lo, hi = max(F(0), x), min(limit, u)
        if lo < hi:
            slope = (v-y)/(u-x)
            yield lo, hi, slope, y-slope*x


def _combine(first, second):
    """Pointwise maximum of two lists of disjoint affine pieces, up to endpoints."""
    if not first or not second:
        return first or second
    breaks = sorted({x for group in (first, second) for row in group for x in row[:2]})
    out = []
    i = j = 0
    for a, b in pairwise(breaks):
        while i < len(first) and first[i][1] <= a:
            i += 1
        while j < len(second) and second[j][1] <= a:
            j += 1
        lines = [rows[k][2:] for k, rows in ((i, first), (j, second))
                 if k < len(rows) and rows[k][0] <= a]
        if not lines:
            continue
        cuts = [a, b]
        if len(lines) == 2 and lines[0][0] != lines[1][0]:
            x = (lines[1][1]-lines[0][1])/(lines[0][0]-lines[1][0])
            if a < x < b:
                cuts.insert(1, x)
        for x, y in pairwise(cuts):
            m, c = max(lines, key=lambda p: p[0]*(x+y)/2+p[1])
            if out and out[-1][1:] == (x, m, c):
                x = out.pop()[0]
            out.append((x, y, m, c))
    return out


def _envelope(groups):
    while len(groups) > 1:
        groups = [_combine(groups[i], groups[i+1]) if i+1 < len(groups) else groups[i]
                  for i in range(0, len(groups), 2)]
    pieces, total = [], F(0)
    for a, b, m, c in (groups[0] if groups else []):
        u, v = m*a+c, m*b+c
        pieces.append([a, b, u, v])
        total += (b-a)*(u+v)/2
    return dict(integral=total, pieces=pieces)


def _probe(prefix, other, fraction, lam, witness):
    t, R, h = prefix[-1]
    H = _restricted_peak(prefix)
    W = min(R, H+max(v for _, _, v in other))
    a = fraction*h
    bound = (h*h-a*a)/2-lam*R*W
    groups_f, groups_g, sample = [], [], None
    edges = secant._edges(other)
    for j, bedge in enumerate(edges):
        for i, zedge in enumerate(edges[:j+1]):
            cell = _cell(zedge, bedge, i == j, R, H, a, lam)
            if cell is None:
                continue
            poly, (z0, b0) = cell
            straight, expanded = [], []
            for z, b in poly:
                x, u = secant._mix(zedge, z)
                y, v = secant._mix(bedge, b)
                d = u-v
                height = d-lam*(y-x)
                straight.extend(((x, height), (y, height)))
                expanded.extend(((x-d, height), (y, height)))
            groups_f.append(list(_roof(straight, R+H)))
            groups_g.append(list(_roof(expanded, R)))
            if sample is None:
                sample = dict(Z=secant._sample(zedge, z0), B=secant._sample(bedge, b0))
    f, g = _envelope(groups_f), _envelope(groups_g)
    failures = []
    if bound > 0:
        if 2*f["integral"] <= bound:
            failures.append("F")
        if g["integral"] <= bound:
            failures.append("G")
    row = dict(time=t, R=R, height=h, H=H, W=W, cutoff=a, threshold=bound,
               F=f, G=g, contributing_secant=sample, failures=failures)
    if witness:
        row["single_match"] = secant._match(prefix, other)
    return row


def packing(data, *, witness=False):
    path, scale, orientation = components._polygon(data, None)
    n = len(path)-1
    reference = tips.tips(data)
    fraction = search._number(data.get("cutoff_fraction", "2/5"))
    lam = search._number(data.get("lambda", 0))
    if not 0 < fraction < 1 or lam < 0:
        raise ValueError("require 0 < cutoff_fraction < 1 and lambda >= 0")
    p, q = data["tips"]
    forward = tips._arms(tips._normalize(path, p, q), p, q)
    reverse = {k: [(i, 1-x, v) for i, x, v in reversed(arm)] for k, arm in forward.items()}
    results = []
    for test, arms in zip(reference["tips"], (forward, reverse)):
        probes = []
        for probe in test["probes"]:
            sign = 1 if probe["arm"] == "upper" else -1
            prefix = secant._point_at(arms[sign], F(probe["time"]), n)
            row = _probe(prefix, arms[-sign], fraction, lam, witness)
            row["arm"] = probe["arm"]
            probes.append(row)
        results.append(dict(tip=test["tip"], probes=probes,
                            excluded=any(row["failures"] for row in probes)))
    out = dict(status="Proof draft", test="A77", lemma="L100",
               cutoff_fraction=fraction, tips=results,
               both_excluded=all(row["excluded"] for row in results))
    out["lambda"] = lam
    if witness and out["both_excluded"]:
        out["square"] = _square(path, scale, orientation, F(0))
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true",
                        help="seek exact single matches and an ordered square on exclusion")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = packing(data, witness=args.witness)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
