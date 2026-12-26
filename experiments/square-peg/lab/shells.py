#!/usr/bin/env python3
"""Proof draft A59 / L82. Exact outer-annulus tests on marked polygonal windows."""
import argparse
from fractions import Fraction as F
import json
import sys

import components
import search
from sectors import _separation, _square, dot, sub


def _shell(distance2, radius2):
    """Test distance² >= (3 - 2 sqrt(2)) radius² for positive radius²."""
    diff = 3*radius2-distance2
    return diff <= 0 or diff*diff <= 8*radius2*radius2


def _wrong_side(a, b, opposite, radius2):
    """Does some retained point of [a,b] have strictly positive dot product?"""
    x, y = dot(a, opposite), dot(b, opposite)
    if max(x, y) <= 0:
        return False
    if min(x, y) <= 0:
        # Clip to the closure of the positive half of the segment. Its new
        # endpoint has rational squared radius, so cannot hit the inner circle.
        cut = tuple(F(x*q-y*p, x-y) for p, q in zip(a, b))
        if x <= 0:
            a = cut
        else:
            b = cut
    return _shell(max(dot(a, a), dot(b, b)), radius2)


def _branch(points, indices, opposite, radius2):
    """Read the branch away from the split, irrespective of input orientation."""
    inward, ignored, wrong = [], [], []
    for i, j in zip(indices, indices[1:]):
        a, b = points[i], points[j]
        if dot(a, sub(b, a)) < 0:
            # Squared radius on this edge is convex. It can decrease only
            # on its initial part, and that part may be wholly in the core.
            if _shell(dot(a, a), radius2):
                inward.append([i, j])
            else:
                ignored.append([i, j])
        if _wrong_side(a, b, points[opposite], radius2):
            wrong.append([i, j])
    return dict(hit=indices[-1], opposite_hit=opposite,
                shell_decreases=inward, core_decreases=ignored,
                dot_violations=wrong, passes=not (inward or wrong))


def _window(poly, raw):
    n = len(poly)
    indices = raw.get("indices") if isinstance(raw, dict) else raw
    if (not isinstance(indices, list) or len(indices) != 3
            or any(type(i) is not int or not 0 <= i < n for i in indices)):
        raise ValueError(f"each window needs three indices in 0..{n-1}")
    a, m, b = indices
    if not 0 < (m-a) % n < (b-a) % n:
        raise ValueError("the split must lie strictly between the hits in traversal order")
    if isinstance(raw, dict) and "center" in raw:
        center = raw["center"]
        if not isinstance(center, list) or len(center) != 2:
            raise ValueError("center must be a rational pair")
        center = tuple(map(search._number, center))
    else:
        center = poly[m]

    arc = [(a+k) % n for k in range((b-a) % n+1)]
    points = {i: sub(poly[i], center) for i in arc}
    norms = {i: dot(p, p) for i, p in points.items()}
    radius2 = norms[a]
    hits = (radius2 > 0 and norms[b] == radius2
            and all(norms[i] < radius2 for i in arc[1:-1]))
    split = radius2 > 0 and not _shell(norms[m], radius2)
    result = dict(indices=indices, center=list(map(str, center)),
                  radius_squared=str(radius2), first_hits=hits,
                  split_inside_core=split, passes=False)
    if hits and split:
        k = (m-a) % n
        branches = [_branch(points, arc[k::-1], b, radius2),
                    _branch(points, arc[k:], a, radius2)]
        result.update(branches=branches, passes=all(x["passes"] for x in branches))
    return result, arc[1:-1]


def shells(data, *, witness=False):
    """Check every window and require their interiors to cover the polygon."""
    path, scale, orientation = components._polygon(data, None)
    poly = [tuple(F(x, scale) for x in p) for p in path[:-1]]
    windows = data.get("windows")
    if not isinstance(windows, list) or not windows:
        raise ValueError("windows must be a nonempty list")
    reports, covered = [], set()
    for raw in windows:
        row, interior = _window(poly, raw)
        reports.append(row)
        if row["passes"]:
            covered.update(interior)
    missing = sorted(set(range(len(poly)))-covered)
    passes = not missing and all(row["passes"] for row in reports)
    out = dict(status="Proof draft", test="A59", lemma="L82",
               polygon_orientation=orientation, period=len(poly), windows=reports,
               uncovered_vertices=missing, passes=passes)
    if passes:
        n = len(poly)
        marks = sorted({i for row in reports for i in row["indices"][::2]})
        gap = min(b-a for a, b in zip(marks, marks[1:]+[marks[0]+n]))
        d2, times = _separation(path, scale, gap)
        out.update(marks=marks, tau_laps=str(F(gap, n)), cutoff_edge_time=str(gap),
                   separation_squared=str(d2), minimizing_times=list(map(str, times)),
                   side_lower_bound_squared=str(d2/2))
        if witness:
            out["square"] = _square(path, scale, orientation, d2/2)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true",
                        help="seek an exact ordered square on success")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as source:
                data = json.load(source, parse_float=F)
        result = shells(data, witness=args.witness)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    return int(not result["passes"])


if __name__ == "__main__":
    sys.exit(main())
