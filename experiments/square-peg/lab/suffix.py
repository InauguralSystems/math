#!/usr/bin/env python3
"""Proof draft A54 / L77. Exact fixed-gap right triangles and suffix winding."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from crosscuts import path, shoelace, simple_loop
from endpoint import cross, direct_winding, sub
from search import _number, search
from variation import lerp, restrict


def _at(ring, x):
    i = int(x)
    return lerp(ring[i], ring[i+1], x-i)


def _corners(ring, gap, x):
    a, d = _at(ring, x), _at(ring, x+gap)
    dx, dy = sub(d, a)
    b = (a[0]+dy, a[1]-dx)
    c = (d[0]+dy, d[1]-dx)
    return a, b, c, d


def _clip(lo, hi, left, right):
    """Intersect with (1-t)*left + t*right >= 0."""
    if left < 0 and right < 0:
        return F(1), F(0)
    if left < 0:
        lo = max(lo, left/(left-right))
    if right < 0:
        hi = min(hi, left/(left-right))
    return lo, hi


def _hits(ring, x, target, lower, upper):
    """Graphs (x,y) with p(y) = target(x) for affine target and bounds.

    Each input pair gives the two values at the ends of the x interval.
    Includes parallel edges, collinear overlap and constant targets.
    """
    for j in range(int(min(lower)), int(max(upper))+1):
        a, b = ring[j:j+2]
        v = sub(b, a)
        side = [cross(sub(t, a), v) for t in target]
        if side[0] == side[1]:
            if side[0]:
                continue
            lo, hi = F(0), F(1)
        else:
            lo = hi = side[0]/(side[0]-side[1])
            if not 0 <= lo <= 1:
                continue
        k = 0 if v[0] else 1
        y = [j+(t[k]-a[k])/v[k] for t in target]
        for bounds, sign in (([j, j], 1), ([j+1, j+1], -1), (lower, 1), (upper, -1)):
            lo, hi = _clip(lo, hi, *(sign*(t-b) for t, b in zip(y, bounds)))
        if lo <= hi:
            yield lerp((x[0], y[0]), (x[1], y[1]), lo), lerp((x[0], y[0]), (x[1], y[1]), hi)


def _contacts(ring, n, gap):
    marks = {F(j) for j in range(n+1)}
    marks.update(F(j)-gap for j in range(1, 2*n) if 0 < j-gap < n)
    segments = set()
    for x in pairwise(sorted(marks)):
        target = [_corners(ring, gap, t)[1] for t in x]
        segments.update(_hits(ring, x, target, x, [t+gap for t in x]))

    # The polygon is simple and gap < n, so y is unique for every admissible x.
    groups = []
    for a, b in sorted(segments):
        if not groups or a != groups[-1][-1]:
            groups.append([a])
        if a != b:
            groups[-1].append(b)
    if len(groups) > 1 and groups[0][0][0] == 0 and groups[-1][-1][0] == n:
        first = groups.pop(0)
        last = groups.pop()
        joined = last + [(x+n, y+n) for x, y in first[1:]]
        if joined[0][0] == n:
            groups.insert(0, first)
        else:
            groups.append(joined)
    return groups


def _winding(ring, x, y, z):
    return direct_winding([p for _, p in restrict(ring, [x, y])], z)


def _degrees(ring, n, gap, groups):
    if not groups:
        return []
    if groups[0][-1][0]-groups[0][0][0] == n:
        return [0]
    after = []
    for j, group in enumerate(groups):
        end = group[-1][0]
        start = groups[(j+1) % len(groups)][0][0] + (n if j+1 == len(groups) else 0)
        if not end < start:
            raise ArithmeticError("overlapping contact components")
        x = ((start+end)/2) % n
        after.append(_winding(ring, x, x+gap, _corners(ring, gap, x)[1]))
    # In normalized coordinates the endpoints are fixed, so only the two
    # end arcs of the isolating rectangle contribute to the boundary winding.
    return [w-after[j-1] for j, w in enumerate(after)]


def _boundary_square(ring, n, gap, group):
    for a, b in pairwise(group if len(group) > 1 else group*2):
        x, y = zip(a, b)
        target = [_corners(ring, gap, t)[2] for t in x]
        for (t, z), _ in _hits(ring, x, target, y, [s+gap for s in x]):
            u = y[0] if x[0] == x[1] else lerp(a, b, (t-x[0])/(x[1]-x[0]))[1]
            return dict(times=[s/n for s in (t, u, z, t+gap)],
                        vertices=_corners(ring, gap, t))
    return None


def _component(ring, n, gap, group, degree):
    x, y = group[0]
    a, b, c, d = _corners(ring, gap, x)
    if _at(ring, y) != b or not x < y < x+gap:
        raise ArithmeticError("invalid right-triangle contact")
    witness = _boundary_square(ring, n, gap, group)
    winding = None if witness else _winding(ring, y, x+gap, c)
    return dict(time_pairs=[[s/n, t/n] for s, t in group],
                sample=dict(a=a, b=b, c=c, d=d),
                signed_degree=degree, degree_mod2=degree % 2,
                suffix_winding=winding, boundary_square=witness)


def _comparison(polygon, h, mixed):
    """Count cyclic labelings whose first-to-last forward span is below h."""
    inventory = search(dict(polygon=polygon))
    rows, vertex_contact = [], False
    for i, square in enumerate(inventory["squares"]):
        times = {key: ((e+F(t))/len(polygon)) % 1 for key, e, t in
                 zip("XYZW", square["segments"], square["parameters"])}
        # Geometrically positive square order in search.py is X,W,Y,Z.
        labels = "XWYZ"
        offsets = [(times[key]-times["X"]) % 1 for key in labels]
        if offsets != sorted(offsets):
            continue
        for j, key in enumerate(labels):
            span = (times[labels[j-1]]-times[key]) % 1
            if span < h:
                rows.append(dict(square=i, first=key, span=span, side_squared=square["side_squared"]))
                vertex_contact |= any(F(t) in (0, 1) for t in square["parameters"])
    reasons = []
    if not inventory["finite_list_complete"]:
        reasons.append("continuous_square_family")
    if vertex_contact:
        reasons.append("vertex_on_counted_square")
    if mixed is None:
        reasons.append("square_at_gap")
    parity = None if reasons else len(rows) % 2
    if parity is not None and parity != mixed:
        raise ArithmeticError("short-span square parity disagrees with the mixed degree")
    return dict(status="inconclusive" if reasons else "verified", reasons=reasons,
                finite_list_complete=inventory["finite_list_complete"],
                sampled_squares=len(inventory["squares"]), short_labelings=rows,
                short_parity=parity)


def check(data, *, squares=False):
    if not isinstance(data, dict) or data.keys() - {"polygon", "gap", "status"}:
        raise ValueError("expected polygon, gap and optional status")
    if data.get("status", "Proof draft") != "Proof draft":
        raise ValueError("the optional status must be 'Proof draft'")
    polygon = path(data.get("polygon"))
    if polygon and polygon[0] == polygon[-1]:
        polygon.pop()
    simple_loop(polygon)
    if shoelace(polygon) <= 0:
        raise ValueError("supply the polygon in counterclockwise order")
    h = _number(data.get("gap"))
    if not 0 < h < 1:
        raise ValueError("gap must be strictly between 0 and 1")
    n = len(polygon)
    ring, gap = polygon*3 + polygon[:1], h*n
    groups = _contacts(ring, n, gap)
    degrees = _degrees(ring, n, gap, groups)
    contacts = [_component(ring, n, gap, group, degree)
                for group, degree in zip(groups, degrees, strict=True)]
    boundary = any(c["boundary_square"] for c in contacts)
    classes = signed = mixed = None
    if not boundary:
        totals = defaultdict(int)
        for row in contacts:
            totals[row["suffix_winding"]] += row["signed_degree"]
        classes = [dict(k=k, signed_degree=m, degree_mod2=m % 2) for k, m in sorted(totals.items())]
        signed = sum(k*m for k, m in totals.items())
        mixed = signed % 2
        if sum(totals.values()):
            raise ArithmeticError("total right-triangle degree must vanish")
    result = dict(test="A54", lemma="L77", proof="Proof draft", gap=h,
                  status="square_at_gap" if boundary else "computed", contacts=contacts,
                  classes=classes, mixed_degree=signed, D_mod2=mixed)
    if squares:
        result["comparison"] = _comparison(polygon, h, mixed)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for standard input")
    parser.add_argument("--squares", action="store_true",
                        help="compare with the exact short-span square count")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data, squares=args.squares)
        result = json.dumps(out, indent=2, default=str)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(result)
    return 0 if out["status"] == "computed" else 1


if __name__ == "__main__":
    sys.exit(main())
