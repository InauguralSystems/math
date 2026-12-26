#!/usr/bin/env python3
"""Proof draft A139. Trace connected families on two independently extended rays."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import sys

from bridge import _defect
from components import _polygon
from endpoint import cross, dot, sub
from faces import _gaps
from itinerary import _at
from sight import _add, _loc, _rot, _step
from supportarc import _hull


def _input(data):
    points, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [tuple(F(x, scale) for x in p) for p in points]
    n = len(poly)-1
    p, gap = data.get("pivot"), data.get("gap")
    if not isinstance(gap, list) or len(gap) != 2 or any(
            type(i) is not int or not 0 <= i < n for i in [p]+gap):
        raise ValueError("give a vertex pivot and two vertex indices under gap")
    hull = [poly.index(z) for z in _hull(poly)]
    sides = list(pairwise(hull+hull[:1]))
    tangents = [sub(poly[b], poly[a]) for a, b in sides
                if (p-a) % n < (b-a) % n and
                cross(sub(poly[b], poly[a]), sub(poly[p], poly[a])) == 0]
    gaps = {(l % n, r % n) for i, j in sides for l, r in _gaps(poly, i, j)}
    if not tangents or tuple(gap) not in gaps:
        raise ValueError("use a supported pivot and one whole open gap")
    a, b = gap
    if (p-a) % n <= (b-a) % n:
        raise ValueError("pivot must be outside the closed gap")
    u, v = tangents[0], sub(poly[b], poly[a])
    if cross(u, v) < 0 or (cross(u, v) == 0 and
                           (dot(u, v) < 0 or dot(u, sub(poly[a], poly[p])) <= 0)):
        raise ValueError("hull turn from the pivot must be strictly below pi")
    return poly, p, a, a+(b-a) % n


def _rays(w):
    d = _rot((-w[0], -w[1]))
    return d, _add(w, d)


def _events(poly, v, lo, hi):
    """Partition the R clock at every change of edge feasibility."""
    n = len(poly)-1
    times = {F(lo)}
    for j in range(lo, hi):
        times.add(F(j+1))
        for d, f in zip(_rays(sub(poly[j % n], v)), _rays(sub(poly[(j+1) % n], v))):
            for a, b in pairwise(poly):
                edge = sub(b, a)
                y = sub(a, v)

                def tests(e):
                    return (cross(e, edge), cross(e, y), cross(sub(y, e), edge),
                            e[0]-y[0], e[1]-y[1])

                for left, right in zip(tests(d), tests(f)):
                    if left*right < 0:
                        times.add(j+left/(left-right))
    ordered = sorted(times)
    return sorted(times | {(a+b)/2 for a, b in pairwise(ordered)})


def _fiber(poly, v, d):
    """Edge index -> attainable closed scale interval, retaining overlaps."""
    out = {}
    for i, (a, b) in enumerate(pairwise(poly)):
        y, z, e = sub(a, v), sub(b, v), sub(b, a)
        det = cross(d, e)
        if det:
            u, k = cross(y, d)/det, cross(y, e)/det
            if 0 <= u <= 1 <= k:
                out[i] = (k, k)
        elif not cross(y, d):
            lo, hi = sorted(dot(w, d)/dot(d, d) for w in (y, z))
            if hi >= 1:
                out[i] = (max(F(1), lo), hi)
    return out


def _time(poly, edge, z):
    a, b = poly[edge:edge+2]
    e = sub(b, a)
    return (edge+dot(sub(z, a), e)/dot(e, e)) % (len(poly)-1)


def _pair(poly, p, clock, s, q, t, u):
    h = _defect(poly, clock, p, t, s)
    return h, _defect(poly, clock, p, u, q)-h


def _entries(poly, p, rows, index):
    n = len(poly)-1
    counts = Counter()
    i = 0
    while i < len(rows):
        if rows[i][1][index] or rows[i][1][1-index] < 0:
            i += 1
            continue
        clock, _, points, hits = rows[i]
        j = i
        while i < len(rows) and not rows[i][1][index]:
            i += 1
        if not j or i == len(rows):
            raise ArithmeticError("closed sign region reached a gap end")
        sign = (rows[i][1][index]-rows[j-1][1][index])//2
        times = [None, None]
        edge = next(k for k, interval in hits[index].items() if interval[0] == 1)
        times[index] = _time(poly, edge, points[index])
        pair = _pair(poly, p, clock % n, *points, *times)
        counts[pair] += sign
    return counts


def _components(poly, p, rows):
    n, v = len(poly)-1, poly[p]
    nodes, neighbors, previous = {}, {}, {}
    for i, (r, _, _, (ss, qq)) in enumerate(rows):
        current = {}

        def connect(a, b):
            neighbors[a].add(b)
            neighbors[b].add(a)

        for s, q in product(ss, qq):
            key = (i, s, q)
            nodes[key] = ss[s], qq[q]
            neighbors[key] = set()
            if (s, q) in previous:
                connect(key, previous[s, q])
            if i % 2 and (s, q) not in previous:
                raise ArithmeticError("open edge family lost its left limit")
            for other in current.values():
                if all(max(a, c) <= min(b, d)
                       for (a, b), (c, d) in zip(nodes[key], nodes[other])):
                    connect(key, other)
            current[s, q] = key
        if not i % 2 and not previous.keys() <= current.keys():
            raise ArithmeticError("open edge family lost its right limit")
        previous = current

    def witness(k):
        row, i, j = k
        r = rows[row][0] % n
        a, b = (box[0] for box in nodes[k])
        s, q = _rays(sub(_at(poly, r), v))
        s, q = _step(v, s, a), _step(v, q, b)
        t, u = _time(poly, i, s), _time(poly, j, q)
        order = "".join(sorted("SQR", key=lambda z: (dict(S=t, Q=u, R=r)[z]-p) % n))
        pair = _pair(poly, p, r, s, q, t, u)
        return pair, order, dict(R=r, S=t, Q=u, scales=(a, b))

    seen = set()
    for k in nodes:
        if k in seen:
            continue
        todo = [k]
        pair, order, _ = witness(k)
        ends = {}
        while todo:
            z = todo.pop()
            if z in seen:
                continue
            seen.add(z)
            todo.extend(neighbors[z]-seen)
            h, o, value = witness(z)
            if (h, o) != (pair, order):
                raise ArithmeticError("defect or order changed within a component")
            for tag, scale in zip("SQ", value["scales"]):
                if scale == 1:
                    ends.setdefault(tag, value)
        yield dict(pair=pair, order="V"+order, meets=sorted(ends), ends=ends)


def check(data, details=False):
    poly, p, lo, hi = _input(data)
    v, n = poly[p], len(poly)-1
    rows = []
    out = dict(status="Proof draft", pivot=p, gap=[lo, hi % n])
    for r in _events(poly, v, lo, hi):
        directions = _rays(sub(_at(poly, r), v))
        points = [_add(v, d) for d in directions]
        signs = [_loc(poly, pt) for pt in points]
        if signs == [0, 0]:
            return dict(out, square_on_gap=r % n)
        rows.append((r, signs, points, [_fiber(poly, v, d) for d in directions]))
    s, q = [_entries(poly, p, rows, i) for i in range(2)]
    families = list(_components(poly, p, rows))
    paired = Counter(c["pair"] for c in families if len(c["meets"]) == 2)
    for b in s.keys() | q.keys():
        if s[b] != -q[b] or (s[b] and not paired[b]):
            raise ArithmeticError("entry and family tests disagree")
    out.update(cells=len(rows)//2, degrees=[dict(pair=b, N=s[b], spanning=paired[b])
               for b in sorted(s.keys() | q.keys() | paired.keys())],
               spanning=sum(paired.values()))
    if details:
        out["families"] = families
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, OSError, ArithmeticError) as exc:
        print(f"raypair: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
