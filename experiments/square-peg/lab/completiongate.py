#!/usr/bin/env python3
"""Intersect rational segments with the missing fourth corners of a polygon or arc."""
import argparse
from fractions import Fraction as F
from itertools import combinations_with_replacement
import json
from pathlib import Path

from components import _polygon
from endpoint import cross, dot, point, sub
import search
from variation import validate


def _vertex(paths, indices, ts, scale):
    a, b, c, d = (search._point(path, i, t, scale)
                  for path, i, t in zip(paths, indices, ts))
    u = sub(b, a)
    if sub(c, b) != (-u[1], u[0]) or sub(c, d) != u:
        raise ArithmeticError("square equations failed")
    return dict(t=ts[3], A=a, B=b, C=c, D=d, side_squared=dot(u, u),
                clocks=[i+t for i, t in zip(indices[:3], ts[:3])])


def _positive(vertices):
    """Project the part of this affine cell where B-A is nonzero.

    A fixed-t slice is the convex hull of its vertices, each a cell vertex
    or a point on a cell edge. If B-A is nonzero anywhere on the slice it
    is nonzero at such a vertex. Testing all pairs covers every edge, and
    extra chords stay in the cell. Repeated vertices cover singleton cells.
    """
    for p, q in combinations_with_replacement(vertices, 2):
        a, b = p["t"], q["t"]
        left, right = bool(p["side_squared"]), bool(q["side_squared"])
        if not left and not right:
            continue
        if a == b:
            yield a, b, True, True, p if left else q
            continue
        u, v = sub(p["B"], p["A"]), sub(q["B"], q["A"])
        if not cross(u, v) and dot(u, v) < 0:
            # Opposite side vectors cancel at a single interior parameter.
            i = 0 if u[0] else 1
            cut = a + (b-a)*u[i]/(u[i]-v[i])
            yield a, cut, True, False, p
            yield cut, b, False, True, q
        else:
            yield a, b, left, right, p if left else q


def _merge(parts):
    """Union of intervals with endpoint flags and one sample per component."""
    result = []
    for a, b, left, right, sample in sorted(parts, key=lambda p: (p[0], not p[2])):
        if result:
            last = result[-1]
            end = last["interval"][1]
            if a < end or (a == end and (left or last["closed"][1])):
                if b > end:
                    last["interval"][1] = b
                    last["closed"][1] = right
                elif b == end:
                    last["closed"][1] |= right
                continue
        result.append(dict(interval=[a, b], closed=[left, right], witness=sample))
    return result


def _probe(trace, segment):
    if not isinstance(segment, list) or len(segment) != 2:
        raise ValueError("a segment needs two endpoints")
    segment = list(map(point, segment))
    if segment[0] == segment[1]:
        raise ValueError("segment endpoints must be distinct")
    names, scale, scaled = search._paths(dict(Q=trace, T=trace, P1=trace, P2=segment))
    paths = [scaled[n] for n in names]
    # X,W,Y,Z in search.py are A,B,C,D in positive geometric order.
    groups = [search._segments(path, label) for path, label in zip(paths, "XWYZ")]
    full, collapsed, positive = [], [], []
    for combo in search._candidates(groups, {"interval_rejected": 0}):
        rows = [[s[2][i] for s in combo] + [-sum(s[1][i] for s in combo)]
                for i in range(4)]
        reduced, pivots = search._reduce(rows)
        if reduced is None:
            continue
        corners = sorted(set(search._cube_vertices(reduced, len(pivots))), key=lambda x: (x[3], x))
        if not corners:
            continue
        # The cell is convex and compact, so its full projection is closed.
        part = (corners[0][3], corners[-1][3], True, True, None)
        full.append(part)
        indices = [s[0] for s in combo]
        if len(set(indices[:3])) == 1:
            # Three points on one line force collapse. Conversely every
            # point of the trace occurs with all three edge indices equal.
            collapsed.append(part)
        else:
            positive.extend(_positive([_vertex(paths, indices, t, scale) for t in corners]))

    def intervals(parts):
        return [p["interval"] for p in _merge(parts)]

    return dict(segment=segment, disjoint_from_trace=not collapsed,
                including_collapsed=intervals(full), on_trace=intervals(collapsed),
                nondegenerate=_merge(positive))


def check(data):
    if not isinstance(data, dict) or len({"path", "polygon", "xy"} & data.keys()) != 1:
        raise ValueError("give one open path or Jordan polygon")
    if "path" in data:
        if not isinstance(data["path"], list):
            raise ValueError("path must be a list of points")
        trace = list(map(point, data["path"]))
        validate(trace)
    else:
        raw, scale, _ = _polygon(data, None)
        trace = [tuple(F(x, scale) for x in p) for p in raw]
    segments = data.get("segments")
    if not isinstance(segments, list) or not segments:
        raise ValueError("give a nonempty list of segments")
    return dict(status="Experimental", segments=[_probe(trace, s) for s in segments],
                scope="Parameters t run from 0 to 1 on each supplied segment. "
                      "On-trace points admit collapsed triples and may also have positive squares.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text(), parse_float=F)),
                         default=str, indent=2))
    except (ValueError, OSError, ArithmeticError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
