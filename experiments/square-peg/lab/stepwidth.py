#!/usr/bin/env python3
"""Exact signed equal-step counts on cuts by the projected width of a polygon arc."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path

from bridge import _arc
from components import _polygon
from endpoint import cross, dot, point, sub
from fourgood import _corrections
from itinerary import Irregular, _at
from observerbase import _good
from rhombfan import _piece_hits
from rootcuts import X


def _input(data):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a positive polygon")
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    normal = point(data.get("normal"))
    if not any(normal):
        raise ValueError("use a nonzero normal")
    heights = [dot(normal, p) for p in poly[:-1]]
    if len(set(heights)) != len(heights):
        raise ValueError("vertex heights must be distinct")
    differences = {abs(a-b) for a, b in combinations(heights, 2)}
    values = data.get("widths")
    if not isinstance(values, list) or not values or any(type(x) not in (str, int) for x in values):
        raise ValueError("use a nonempty list of integer or rational string widths")
    try:
        widths = sorted(set(map(F, values)))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid rational width") from exc
    if not 0 < widths[0] <= widths[-1] < max(differences):
        raise ValueError("width must lie strictly between zero and the full range")
    if differences.intersection(widths):
        raise Irregular("cut equals a vertex height difference")
    return poly, normal, heights, differences, widths


def _squares(data, poly, normal):
    """Measure the whole forward span for each all-good labeling of a square."""
    for orbit in _corrections(data, poly):
        for v, label in zip(orbit["times"], orbit["labels"]):
            arc = _arc(poly, v, v+label["gap"])
            values = [dot(normal, p) for p in arc]
            side = cross(normal, sub(arc[-1], arc[0]))
            yield dict(width=max(values)-min(values), sign=label["sign"],
                       side=(side > 0)-(side < 0), start=v, gap=label["gap"])


def _faces(poly, heights, width):
    """Anchor one endpoint, clipping the free clock to the allowed height band."""
    n = len(heights)
    h = heights*2
    for i in range(n):
        # The open span contains vertices i+1,...,l in the unwrapped lift.
        # An empty list forces both extremes to be endpoints. A full one
        # forces the width to be the global range.
        for l in range(i+1, i+n):
            inner = range(i+1, l+1)
            bottom, top = min(inner, key=h.__getitem__), max(inner, key=h.__getitem__)
            if h[top]-h[bottom] > width:
                break
            for high, vertex in ((True, bottom), (False, top)):
                bound = h[vertex] + (width if high else -width)
                lo, hi = sorted((h[vertex], bound))
                for anchor, free in ((i, l), (l, i)):
                    rate = h[anchor+1]-h[anchor]
                    u = (bound-h[anchor])/rate
                    if not 0 < u < 1:
                        continue
                    # Variables (p, -delta, r=p+g), output width_cut - range.
                    # _piece_hits returns minus the two-output degree in
                    # (increasing free clock, -delta). Expansion in the last
                    # row gives -sigma*sign(rate) for V and +sigma*sign(rate)
                    # for R, where sigma=+1 at a maximum and -1 at a minimum.
                    orientation = (1 if high else -1)*(1 if rate > 0 else -1)
                    if anchor == i:
                        orientation = -orientation
                    drift = h[free+1]-h[free]
                    a, b = sorted(((lo-h[free])/drift, (hi-h[free])/drift))
                    a, b = max(F(0), a), min(F(1), b)
                    if a >= b:
                        # A singleton could only put the free vertex at the
                        # opposite extremum, which would require both ends.
                        continue
                    fixed = _at(poly, anchor+u)
                    start = _at(poly, free+a)
                    velocity = sub(_at(poly, free+b), start)
                    zero = (F(0), F(0))
                    if anchor == i:
                        piece = (i, l, fixed, start, zero, velocity)
                    else:
                        piece = (i, l, start, fixed, velocity, zero)
                    meta = dict(anchor="V" if anchor == i else "R", clock=(anchor+u) % n,
                                extreme="max" if high else "min", opposite=vertex % n,
                                side=-1 if high else 1)
                    yield piece, orientation, meta


def _hits(poly, normal, heights, width):
    # X = tan((pi/2-delta)/2) increases as delta decreases from pi/2 to zero.
    factors = 1+X*X, (-2*X, X*X-1), (2*X, X*X-1)
    for piece, orientation, meta in _faces(poly, heights, width):
        def select(path, ids, pts, scale, sign):
            if not _good(path, ids, pts, scale, sign):
                return False
            side = sign(cross(normal, sub(pts[3], pts[0])))*sign(scale)
            if side != meta["side"]:
                raise ArithmeticError("wrong side of the projection at a supporting end")
            return True

        # A clipped endpoint can be a tie between V and R at the same
        # extremum. Reject such hits instead of counting the adjacent faces.
        for hit in _piece_hits(poly, [piece], factors, strict=True, select=select):
            yield dict(hit, **meta, sign=orientation*hit["sign"])


def check(data, details=False):
    poly, normal, heights, differences, widths = _input(data)
    labels = list(_squares(data, poly, normal))
    if any(h["width"] in widths for h in labels):
        raise Irregular("selected square on a width cut")
    rows = []
    for width in widths:
        below = [h for h in labels if h["width"] < width]
        predicted = sum(h["sign"] for h in below)
        hits = list(_hits(poly, normal, heights, width))
        positive = sum(h["sign"] for h in hits if h["side"] > 0)
        negative = sum(h["sign"] for h in hits if h["side"] < 0)
        if positive+negative != predicted:
            raise ArithmeticError(f"degree mismatch at {width}: {positive+negative} vs {predicted}")
        row = dict(width=width, degree=positive+negative, predicted=predicted,
                   positive=positive, negative=negative, contacts=len(hits), labels=len(below))
        if details:
            row.update(hits=hits, square_labels=below)
        rows.append(row)

    changes = []
    for left, right in pairwise(rows):
        a, b = left["width"], right["width"]
        if any(a < d < b for d in differences):
            continue  # An interior pair may determine the range within this band.
        band = [h for h in labels if a < h["width"] < b]
        if any(not h["side"] for h in band):
            raise ArithmeticError("zero transverse component inside a regular band")
        row = dict(lower=a, upper=b, labels=len(band))
        for name, side in (("positive", 1), ("negative", -1)):
            change = right[name]-left[name]
            expected = sum(h["sign"] for h in band if h["side"] == side)
            if change != expected:
                raise ArithmeticError(f"{name} change mismatch in ({a}, {b})")
            row[name] = change
        changes.append(row)
    return dict(status="Proof draft", normal=normal, rows=rows, changes=changes)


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
