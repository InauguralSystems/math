#!/usr/bin/env python3
"""L201. Exact signed step counts at prescribed polygon clock spans."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path

from bridge import _arc, _defect
from clocktrap import _pieces
from components import _polygon
from endpoint import cross, direct_winding, dot, sub
from fourgood import _sign
from itinerary import Irregular, _at
from observerbase import _good
from rhombfan import _hits
from rootcuts import X
from search import search


def _straight(poly, gap):
    """Test the flat model on all edges before skipping collinear triples."""
    # The base piece parameter z is in [0,1]. In the flat model the two
    # targets are 2V-R, 2R-V. Each target's edge incidence, fractional
    # edge position and clock inequalities are affine in z.
    n = len(poly)-1
    for left, width, v, r, dv, dr in _pieces(poly, gap):
        start = left+width*X
        V = tuple(a+b*X for a, b in zip(v, dv))
        R = tuple(a+b*X for a, b in zip(r, dr))
        targets = [tuple(2*x-y for x, y in zip(a, b)) for a, b in [(V, R), (R, V)]]
        choices = [[], []]
        for j in range(int(left), int(left+width+gap)+1):
            edge = sub(poly[j % n+1], poly[j % n])
            for target, options in zip(targets, choices):
                offset = sub(target, poly[j % n])
                err = cross(edge, offset)
                s = dot(edge, offset)/dot(edge, edge)
                span = _clip((err, -err, s, 1-s, j+s-start, start+gap-j-s))
                if span:
                    options.append((span, j+s))
        for (a, b), sc in choices[0]:
            for (c, d), qc in choices[1]:
                span = _clip((qc-sc,), max(a,c), min(b,d))
                if span:
                    z = span[0]
                    # Nonzero base length makes the four clocks distinct.
                    yield (start(z), sc(z), qc(z), start(z)+gap), start(span[1])


def _clip(forms, lo=F(0), hi=F(1)):
    """Closed parameter interval on which every affine form is nonnegative."""
    for p in forms:
        if len(p) < 2:
            if p and p[0] < 0:
                return None
        elif p[1] > 0:
            lo = max(lo, -p[0]/p[1])
        else:
            hi = min(hi, -p[0]/p[1])
    return (lo, hi) if lo <= hi else None


def _flat_labels(poly, clocks):
    n = len(poly)-1
    v, s, q, r = clocks = [t % n for t in clocks]
    x, y = _at(poly, v)
    dx, dy = sub(_at(poly, r), (x, y))
    # Closing Q to S below VR gives a turn of -pi about V and R.
    via = (x+dx/2+dy, y+dy/2-dx)
    for j, (a, b) in enumerate(pairwise(clocks+clocks[:1])):
        arc = _arc(poly, a, b)
        if j == 1:
            arc.append(via)
        for pole in clocks:
            if pole not in (a, b) and direct_winding(arc, _at(poly, pole)):
                return False
    return True


def _flat_counts(poly, gap):
    n = len(poly)-1
    edges = [sub(b, a) for a, b in pairwise(poly)]
    h = n-gap
    rows = []
    blocks = set()
    for clocks, last in sorted(set(_straight(poly, gap))):
        v, s, q, r = clocks
        i = int(v)
        if 3*h < 1 and i+2*h <= v <= last <= i+1-h:
            # A single flat interval, including its two vertex incidences.
            if i in blocks:
                continue
            blocks.add(i)
            left = cross(edges[i-1], edges[i])
            right = cross(edges[i], edges[(i+1) % n])
            if not left or not right:
                raise Irregular("straight continuation at end of flat interval")
            rows.append(dict(interval=[i+2*h, i+1-h], sign=int(right < 0)-int(left > 0)))
            continue
        if last != v or any(not t % 1 for t in clocks):
            raise Irregular("unsupported flat interval or vertex")
        if not _flat_labels(poly, clocks):
            continue
        dv, ds, dq, dr = [edges[int(t) % n] for t in clocks]
        dx, dy = sub(_at(poly, r), _at(poly, v))
        turn = (-dy, dx)
        def row(edge, a, b):
            return cross(edge, tuple(2*x-y for x, y in zip(a, b))), cross(edge, turn)
        det = cross(row(ds, dv, dr), row(dq, dr, dv))
        if not det:
            raise Irregular("singular isolated straight hit")
        rows.append(dict(clocks=clocks, sign=-1 if det > 0 else 1))
    return rows


def _select(poly, ids, pts, scale, sign):
    side = sign(2*X-1)
    if not side:
        return False  # handled separately, including edge intervals
    return _good(poly, ids, pts, scale, sign, reverse_step=side > 0)


def _squares(data, poly):
    found = search(data)
    if not found["finite_list_complete"]:
        raise Irregular("nonisolated square family")
    n = len(poly)-1
    edges = [sub(b, a) for a, b in pairwise(poly)]
    mirrored = [(x, -y) for x, y in edges]
    for sq in found["squares"]:
        values = [(j+F(t)) % n for j, t in zip(sq["segments"], sq["parameters"])]
        if not all(t % 1 for t in values):
            raise Irregular("square at a vertex")
        for reverse, order in [(False, [0, 3, 1, 2]), (True, [0, 2, 1, 3])]:
            ts = [values[j] for j in order]
            if ts != sorted(ts, key=lambda t: (t-ts[0]) % n):
                continue
            for i in range(4):
                clocks = ts[i:]+ts[:i]
                if all(_defect(poly, pole, a, b, None) == int(reverse and j == 1)
                       for j, (a, b) in enumerate(pairwise(clocks+clocks[:1]))
                       for pole in clocks if pole not in (a, b)):
                    yield (clocks[3]-clocks[0]) % n, reverse, _sign(
                        mirrored if reverse else edges, clocks)


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a positive polygon")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    gaps = data.get("gaps")
    if not isinstance(gaps, list) or not gaps or any(type(g) not in (int, str) for g in gaps):
        raise ValueError("use gaps given by integers or rational strings")
    labels = list(_squares(data, poly))
    u = 2*X*(1-X)
    factors = 1-u, (-u, 2*X-1), (u, 2*X-1)
    rows = []
    for g in map(F, gaps):
        if not 0 < g < len(poly)-1:
            raise ValueError("gap outside an open lap")
        if any(d == g for d, _, _ in labels):
            raise Irregular("selected square on this span")
        flat = _flat_counts(poly, g)
        counts = [sum(s for d, rev, s in labels if d < g and rev == flag)
                  for flag in (False, True)]
        hits = list(_hits(poly, g, factors, select=_select))
        degree = sum(h["sign"] for h in hits+flat)
        if counts[0]-counts[1] != degree:
            raise ArithmeticError(f"degree mismatch at {g}: {counts} vs {degree}")
        row = dict(gap=g, positive=counts[0], reverse=counts[1], degree=degree, circular_hits=len(hits), flat=flat)
        if details:
            row["hits"] = hits
        rows.append(row)
    return dict(status="Proof draft", rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, OSError, Irregular) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
