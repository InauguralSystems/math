#!/usr/bin/env python3
"""Exact bottom-to-top phase barrier threshold on a rational polygon."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from heapq import heappop, heappush
from itertools import combinations, pairwise
import json
from pathlib import Path

from collarphase import _clip, _domain, _slices
from endpoint import cross, intersects, sub
from search import _number
from variation import lerp


def _segments(raw, scale, prefix, xs, ys):
    # On every line within the feasible clock slice, dg = lambda_W.
    # Its whole affine image is therefore a point or a lifted segment.
    for _, vertices in _slices(raw, scale, prefix):
        clip = _clip(_clip(vertices, 0, xs[0], xs[-1]), 1, ys[0], ys[-1])
        if not clip:
            continue
        a, b = min(clip), max(clip)
        for p in clip:
            if (cross(sub(p, a), sub(b, a)) or
                    2*(p[2]-a[2]) != cross(a, p)):
                raise ArithmeticError("invalid projection of a triple slice")
        if a[:2] != b[:2]:
            yield a, b


def _split(segments, anchor, area):
    """Pairwise cuts, then residue sets on the elementary segments."""
    cuts = [{a[:2], b[:2]} for a, b in segments]
    for i, j in combinations(range(len(segments)), 2):
        a, b = (p[:2] for p in segments[i])
        c, d = (p[:2] for p in segments[j])
        if not intersects(a, b, c, d):
            continue
        u, v = sub(b, a), sub(d, c)
        det = cross(u, v)
        if det:
            p = lerp(a, b, cross(sub(c, a), v)/det)
            cuts[i].add(p)
            cuts[j].add(p)
        else:
            # Both lists are ordered lexicographically along the line.
            overlap = {max(a, c), min(b, d)}
            cuts[i].update(overlap)
            cuts[j].update(overlap)

    x0, y0, f0 = anchor
    offsets = defaultdict(set)
    for (a, _), points in zip(segments, cuts):
        for p, q in pairwise(sorted(points)):
            x, y = p
            g = a[2]+cross(a, p)/2
            H = f0+x0*(y-y0)/2-y*(x-x0)/2
            offsets[p, q].add((g-H) % area)
    return offsets


def _tolerance(residues, delta, area, target):
    """Worst distance from a phase target over a shared increment interval."""
    lo, hi = sorted((F(0), delta))
    centers = sorted({(sign*target-c) % area for sign in (-1, 1) for c in residues})

    def nearest(t):
        return min(min((t-c) % area, (c-t) % area) for c in centers)

    worst = max(nearest(lo), nearest(hi))
    # In one period the distance to the nearest center peaks at gap
    # midpoints. Check if any translate of each midpoint lies in [lo,hi].
    for a, b in pairwise(centers+[centers[0]+area]):
        mid = (a+b)/2
        if lo+(mid-lo) % area <= hi:
            worst = max(worst, (b-a)/2)
    return worst


def _crossing(costs, bottom, top):
    """Minimize the largest edge tolerance on a bottom-to-top walk."""
    graph = defaultdict(list)
    for (p, q), cost in costs.items():
        graph[p].append((q, cost))
        graph[q].append((p, cost))
    best, previous, todo = {}, {}, []
    for p in graph:
        if p[1] == bottom:
            best[p], previous[p] = F(0), None
            heappush(todo, (F(0), p))
    while todo:
        cost, p = heappop(todo)
        if best[p] != cost:
            continue
        if p[1] == top:
            path = []
            while p is not None:
                path.append(p)
                p = previous[p]
            return cost, path[::-1]
        for q, weight in graph[p]:
            new = max(cost, weight)
            if q not in best or new < best[q]:
                best[q], previous[q] = new, p
                heappush(todo, (new, q))
    return None, []


def check(data, target=None, details=False):
    """By default maximize h. For a specified target minimize the tolerance."""
    raw, scale, prefix, xs, ys = _domain(data, (1, 1))
    area = prefix[-1]
    anchor = xs[0], ys[0], _number(data.get("f0"))
    tau = area/2 if target is None else _number(target)
    if not 0 <= tau <= area/2:
        raise ValueError("target must lie in [0, area/2]")
    segments = sorted(set(_segments(raw, scale, prefix, xs, ys)))
    residues = _split(segments, anchor, area)
    costs = {}
    for (p, q), values in residues.items():
        delta = ((p[0]+q[0])/2-xs[0])*(q[1]-p[1])
        costs[p, q] = _tolerance(values, delta, area, tau)
    cost, path = _crossing(costs, *ys)
    result = dict(status="Experimental", area=area, target=tau, minimum_tolerance=cost,
                  unfiltered_barrier=bool(path), critical_path=path, edges=len(costs))
    if target is None:
        h = _number(data.get("h"))
        if h <= 0:
            raise ValueError("h must be positive")
        critical = None if cost is None else area/2-cost
        result.update(maximum_h=critical, h=h, barrier=critical is not None and critical >= h)
    if details:
        result["arrangement"] = [
            dict(start=p, end=q, residues=sorted(residues[p, q]), tolerance=c)
            for (p, q), c in sorted(costs.items())]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--target", help="find the minimum tolerance around this phase gap")
    parser.add_argument("--details", action="store_true", help="show edges, residues and costs")
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(), parse_float=F), args.target, args.details)
        print(json.dumps(result, default=str, indent=2))
    except (ArithmeticError, ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
