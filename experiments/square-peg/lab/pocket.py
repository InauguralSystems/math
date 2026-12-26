#!/usr/bin/env python3
"""Proof draft A134. Three exact degree calculations with one prescribed vertex."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from bridge import _arc, _defect
from components import _polygon
from endpoint import cross, direct_winding, dot, intersects, sub
from faces import _gaps
from itinerary import Irregular, _at
from sight import _add, _loc, _rot, _step
from supportarc import _hull


def _pockets(poly, clock):
    n = len(poly)-1
    hull = [poly.index(z) for z in _hull(poly)]
    for a, b in pairwise(hull+hull[:1]):
        for lo, hi in _gaps(poly, a, b):
            if (clock-lo) % n > hi-lo:
                arc = [poly[i % n] for i in range(lo, hi+1)]
                yield (lo % n, hi % n), arc+[arc[0]]


def _corners(v, w):
    s = sub(v, _rot(w))
    return s, _add(s, w), _add(v, w)


def _curves(poly, v):
    # In w coordinates these positively oriented curves give S,Q,R on Gamma.
    r = [sub(a, v) for a in poly]
    s = [_rot(z) for z in r]
    q = [_step(a, sub(b, a), F(1, 2)) for a, b in zip(r, s)]
    return s, q, r


def _crossings(first, second):
    for i, (a, b) in enumerate(pairwise(first)):
        for j, (c, d) in enumerate(pairwise(second)):
            if not intersects(a, b, c, d):
                continue
            e, f = sub(b, a), sub(d, c)
            det = cross(e, f)
            if not det:
                if (0, 0) in (a, b) and (0, 0) in (c, d) and dot(_add(a, b), _add(c, d)) < 0:
                    continue
                raise Irregular("overlapping or collinear transformed edges")
            t, u = cross(sub(c, a), f)/det, cross(sub(c, a), e)/det
            w = _step(a, e, t)
            if w != (0, 0):
                yield i+t, j+u, w, 1 if det > 0 else -1


def _axis(poly, v, w):
    """Visible pocket interval along V->R, in units of the side."""
    hits = {}
    n = len(poly)-1
    for i, (a, b) in enumerate(pairwise(poly)):
        e = sub(b, a)
        det = cross(w, e)
        if not det:
            if cross(w, sub(a, v)) == 0:
                raise Irregular("collinearity on the clipping line")
            continue
        u = cross(sub(a, v), w)/det
        if 0 <= u <= 1:
            hits[cross(sub(a, v), e)/det] = (i+u) % n
    lo, hi = max(t for t in hits if t < 1), min(t for t in hits if t > 1)
    return ((lo, hits[lo]), (hi, hits[hi]))


def _rows(poly, clock, slots):
    v, n = _at(poly, clock), len(poly)-1
    curves = _curves(poly, v)
    for k, label in enumerate("sqr"):
        i, j = (k+1) % 3, (k+2) % 3
        for x, y, w, orient in _crossings(curves[i], curves[j]):
            pts = _corners(v, w)
            status = _loc(poly, pts[k])
            if not status:
                raise Irregular("inscribed square at the fixed vertex")
            if status != (-1 if k == 2 else 1):
                continue
            times = [None]*3
            times[i], times[j] = x % n, y % n
            sc, qc, rc = times
            if rc is not None:
                h = _defect(poly, rc, clock, sc, pts[0])
                j2 = _defect(poly, rc, clock, qc, pts[1])-h
            else:
                h = direct_winding(_arc(poly, clock, sc), pts[2])
                j2 = direct_winding(_arc(poly, sc, qc), pts[2])
            if not (h or j2):
                continue
            for (lo, hi), pocket in slots.items():
                if rc is None:
                    if _loc(pocket, pts[2]) != 1:
                        continue
                elif not 0 < (rc-lo) % n < (hi-lo) % n:
                    continue
                if not x % 1 or not y % 1:
                    raise Irregular("transformed contact at a vertex")
                row = dict(vertex=label, gap=[lo, hi], pair=[h, j2],
                           sign=orient if k == 2 else -orient, times=times)
                if rc is None:
                    clips = _axis(poly, v, w)
                    if not 0 < clips[0][0] < 1 < clips[1][0]:
                        raise ArithmeticError("missing near or far end")
                    for _, m in clips:
                        if not 0 < (m-lo) % n < (hi-lo) % n:
                            raise ArithmeticError("clipping point off the open gap")
                        if (_defect(poly, m, clock, sc, None), _defect(poly, m, sc, qc, None)) != (h, j2):
                            raise ArithmeticError("clipped pole changed the defects")
                    row["line"] = clips
                yield row
                break


def _slice(data, details=False):
    poly, _, direction = _polygon(data, None)
    poly = [tuple(map(F, p)) for p in poly]
    if direction != "ccw":
        raise ValueError("use a positive traversal")
    if isinstance(data.get("clock"), bool) or not isinstance(data.get("clock"), (int, str)):
        raise ValueError("supply a rational clock as an integer or a fraction string")
    clock = F(data["clock"])
    if not 0 <= clock < len(poly)-1:
        raise ValueError("clock outside one lap")
    slots = dict(_pockets(poly, clock))
    rows = list(_rows(poly, clock, slots))
    degrees = Counter()
    for r in rows:
        degrees[tuple(r["gap"]), tuple(r["pair"]), r["vertex"]] += r["sign"]
    table = []
    for gap, pair in sorted({(g, b) for g, b, _ in degrees}):
        counts = [degrees[gap, pair, k] for k in "sqr"]
        if len(set(counts)) != 1:
            raise ArithmeticError("inconsistent vertex degrees")
        table.append(dict(gap=gap, pair=pair, degrees=counts))
    result = dict(status="Proof draft", clock=clock, eligible_gaps=sorted(slots),
                  vertices="sqr", counts=table, contacts=len(rows))
    if details:
        result["details"] = rows
    return result


def _square_sign(poly, clocks):
    """Derivative of (s,q,r) in moving V clock and physical w, up to positive row factors."""
    def edge(t):
        i = int(t)
        return sub(poly[i+1], poly[i])

    dv, ds, dq, dr = map(edge, clocks)
    cols = []
    zero = (0, 0)
    for a, b in [(dv, zero), (zero, (1, 0)), (zero, (0, 1))]:
        s, q, r = _corners(a, b)
        cols.append((cross(ds, s), cross(dq, q), -cross(dr, r)))
    a, b, c = cols
    det = sum(a[i]*cross((b[i-2], b[i-1]), (c[i-2], c[i-1])) for i in range(3))
    if not det:
        raise Irregular("singular inscribed square")
    return 1 if det > 0 else -1


def _direct(data, poly, start, end, slots):
    from search import search

    found = search(data)
    if not found["finite_list_complete"]:
        raise Irregular("family of inscribed squares")
    for row in found["squares"]:
        t = [i+F(u) for i, u in zip(row["segments"], row["parameters"])]
        ordered = [t[i] for i in (0, 3, 1, 2)]  # X,W,Y,Z
        for k in range(4):
            clocks = ordered[k:]+ordered[:k]
            v, s, q, r = clocks
            if not start < v < end:
                continue
            if any(not u % 1 for u in clocks):
                raise Irregular("square at an edge endpoint")
            pair = _defect(poly, r, v, s, None), _defect(poly, r, s, q, None)
            if not any(pair):
                continue
            for lo, hi in slots:
                n = len(poly)-1
                if 0 < (r-lo) % n < (hi-lo) % n:
                    yield dict(gap=(lo, hi), pair=pair, times=clocks,
                               sign=_square_sign(poly, clocks), side_squared=row["side_squared"])


def _compare(data, poly, left, right, details):
    start, end = left["clock"], right["clock"]
    if end <= start:
        raise ValueError("use two increasing clocks within one lap")
    slots = {g for g in left["eligible_gaps"] if (g[0]-start) % (len(poly)-1) > end-start}
    change = Counter()
    for table, sign in [(left, -1), (right, 1)]:
        for item in table["counts"]:
            if item["gap"] in slots:
                change[item["gap"], item["pair"]] += sign*item["degrees"][0]
    hits = sorted(_direct(data, poly, start, end, slots), key=lambda row: row["times"])
    direct = Counter()
    for row in hits:
        direct[row["gap"], row["pair"]] += row["sign"]
    if direct != change:
        raise ArithmeticError("degree jump differs from signed square count")
    report = dict(status="Proof draft", endpoints=[left, right], common_gaps=sorted(slots),
                  selected_squares=len(hits),
                  comparison=[dict(gap=g, pair=b, change=change[g,b], direct=direct[g,b])
                              for g, b in sorted(change.keys() | direct.keys())])
    if details:
        report["squares"] = hits
    return report


def check(data, details=False):
    left = _slice(data, details)
    if "end" not in data:
        return left
    right = _slice(dict(data, clock=data["end"]), details)
    poly, _, _ = _polygon(data, None)
    return _compare(data, [tuple(map(F, p)) for p in poly], left, right, details)



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text()), args.details)
    except (Irregular, ValueError, ArithmeticError, OSError) as err:
        print(f"pocket: {err}", file=sys.stderr)
        return 1
    print(json.dumps(result, default=str, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
