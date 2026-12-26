#!/usr/bin/env python3
"""Proof draft A140. Exact endpoint returns in one open gap of a polygon."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from bridge import _arc, _defect
from components import _polygon
from endpoint import direct_winding, dot, intersects, sub
from faces import _gaps
from pocket import _corners, _curves
from sight import _loc
from split import _cuts, _mix
from supportarc import _hull


def _when(path, w):
    for i, (a, b) in enumerate(pairwise(path)):
        if intersects(a, b, w, w):
            e = sub(b, a)
            return i + dot(sub(w, a), e)/dot(e, e)
    return None


def _samples(path, other, third):
    """Contacts with the other path, including overlap cells split at third."""
    for i, (a, b) in enumerate(pairwise(path)):
        cuts = set(_cuts(a, b, other))
        if not cuts:
            continue
        cuts.update(_cuts(a, b, third))
        order = sorted(cuts)
        for t in order + [(x+y)/2 for x, y in pairwise(order)]:
            u = i+t
            if not 0 < u < len(path)-1:
                continue
            w = _mix(a, b, t)
            v = _when(other, w)
            if v is not None and 0 < v < len(other)-1:
                yield u, v, w


def _returns(poly, end, pivot, reading):
    """Gap clocks (0,end). In SQ split also where the pole crosses the lid."""
    v = poly[pivot]
    s, q, r = _curves(poly, v)
    sg, qg, rg = (path[:end+1] for path in (s, q, r))
    pocket = rg + [rg[0]]
    if reading == "SQ":
        for i, j, w in _samples(sg, qg, pocket):
            if _loc(pocket, w) != 1:
                continue
            pole = _corners(v, w)[2]
            h = direct_winding(_arc(poly, pivot, i), pole)
            k = direct_winding(_arc(poly, i, j), pole)
            yield (h, k), dict(times=(i, j), w=w)
    else:
        first = reading == "RS"
        for i, j, w in _samples(rg, sg if first else qg, q if first else s):
            a, b, _ = _corners(v, w)
            if _loc(poly, b if first else a) != 1:
                continue
            h = _defect(poly, i, pivot, j if first else None, a)
            total = _defect(poly, i, pivot, None if first else j, b)
            yield (h, total-h), dict(times=(i, j), w=w)


def _case(poly, end):
    return {name: {k: dict(_returns(poly, end, pivot, k)) for k in ("RS", "RQ", "SQ")}
            for name, pivot in (("A", 0), ("B", end))}


def _possible(hits, opposite):
    """Use the same pair in RS and RQ. SQ may swap the two entries."""
    for h, j in sorted(hits["A"]["RS"].keys() | hits["B"]["RS"].keys()):
        if not (h or j):
            continue
        if any((h, j) not in hits[endpoint][key]
               for endpoint, free in (("A", -1), ("B", 0))
               for key, m in (("RS", h), ("RQ", h+j)) if m != free):
            continue
        both = [z for z, free in (("A", -1), ("B", 0)) if free not in (h, h+j)]
        if both:
            if all((h, j) in hits[z]["SQ"] for z in both):
                yield h, j
        elif any((h, j) in hits[z]["SQ"] or (j, h) in opposite[z]["SQ"] for z in "AB"):
            yield h, j


def _report(hits, opposite, details):
    table = {z: {k: sorted(items) for k, items in hits[z].items()} for z in "AB"}
    out = dict(labels=table, possible=list(_possible(hits, opposite)))
    if details:
        out["samples"] = [dict(endpoint=z, reading=k, pair=b, **d)
                          for z in "AB" for k, entries in hits[z].items()
                          for b, d in sorted(entries.items())]
    return out


def check(data, details=False):
    poly, scale, direction = _polygon(data, None)
    if direction != "ccw":
        raise ValueError("use a positive traversal")
    poly = [tuple(F(t, scale) for t in p) for p in poly[:-1]]
    n = len(poly)
    hull = [poly.index(p) for p in _hull(poly)]
    gaps = []
    for i, j in pairwise(hull+hull[:1]):
        for a, b in _gaps(poly+[poly[0]], i, j):
            end = b-a
            direct = [poly[t % n] for t in range(a, a+n+1)]
            reflected = [(x, -y) for x, y in (poly[t % n] for t in range(b, b-n-1, -1))]
            left, right = _case(direct, end), _case(reflected, end)
            gaps.append(dict(gap=(a % n, b % n), original=_report(left, right, details),
                             reflected=_report(right, left, details)))
    return dict(status="Proof draft", gaps=gaps, excludes_odd_D_assuming_no_square=not any(
        g[key]["possible"] for g in gaps for key in ("original", "reflected")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, OSError, ArithmeticError) as exc:
        print(f"gapreturn: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
