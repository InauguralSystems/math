#!/usr/bin/env python3
"""Proof draft A119 / L142. Signed square counts in a polygonal annulus."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import sys

from bridge import _defect
from components import _polygon
from endpoint import cross, dot, intersects, point, sub
from itinerary import Irregular, _at
import phasevolume
from prism import _join
from sight import _loc
from twogreen import UNIT, _complete


def _clip(cell, f):
    """Closed half-plane cut. Retain isolated points for the regularity check."""
    out = []
    if cell:
        y = f(cell[-1])
        for k, p in enumerate(cell):
            x = f(p)
            if x*y < 0:
                out.append(_join(cell[k-1], p, y/(y-x)))
            if x >= 0:
                out.append(p)
            y = x
    return list(dict.fromkeys(out))


def _band(cell, idx, t):
    """Cut by the local time limits for triangle idx at level z[0]."""
    if idx % 2:
        return _clip(_clip(cell, lambda z: t(z)-z[0]), lambda z: 1-t(z))
    return _clip(_clip(cell, t), lambda z: z[0]-t(z))


def _annulus(data):
    polys = []
    for key in ("inner", "outer"):
        raw, scale, ori = _polygon(dict(polygon=data.get(key)), None)
        if ori != "ccw":
            raise ValueError("both polygons must be counterclockwise")
        polys.append([tuple(F(x, scale) for x in p) for p in raw])
    p, u = polys
    if len(p) != len(u):
        raise ValueError("polygon sizes differ")
    if any(intersects(*s, *t) for s, t in product(pairwise(p), pairwise(u))) or _loc(u, p[0]) != 1:
        raise ValueError("the outer polygon must strictly enclose the inner one")
    triangles = []
    for i, (a, b) in enumerate(pairwise(p)):
        c, d = u[i:i+2]
        for height, edge in ((sub(c, a), sub(d, c)), (sub(d, b), sub(b, a))):
            if cross(height, edge) <= 0:
                raise ValueError(f"nonpositive triangle on edge {i}")
            triangles.append((a, height, edge))
    return triangles


def _eval(tri, a, t):
    return tuple(x+a*b+t*c for x, b, c in zip(*tri))


def _targets(tris, cell, vertex):
    """For each moving edge, clip to its contact segment and return the gradient."""
    for ix, (origin, height, edge) in enumerate(tris):
        def offset(z):
            return sub(vertex(z), _eval((origin, height, edge), z[0], 0))

        def f(z):
            return cross(edge, offset(z))

        cut = _clip(_clip(cell, f), lambda z: -f(z))
        if not cut:
            continue
        # Along a level the local time runs parallel to edge.
        def time(z, edge=edge, vertex=vertex, tri=tris[ix]):
            return dot(edge, sub(vertex(z), _eval(tri, z[0], 0)))/dot(edge, edge)

        line = _band(cut, ix, time)
        if line:
            c = f((0, 0))
            yield ix, time, line, (f((1, 0))-c, f((0, 1))-c)


def _describe(tris, keys, times, level, det):
    if not det or not 0 < level < 1 or any(t in (0, level, 1) for t in times):
        raise Irregular("singular square or contact on a triangle boundary")
    poly = [_eval(tri, level, level if k % 2 else 0) for k, tri in enumerate(tris)]
    poly.append(poly[0])
    params = [k+((t-level)/(1-level) if k % 2 else t/level) for k, t in zip(keys, times)]
    clocks = [(k//2+t)/(len(tris)//2) for k, t in zip(keys, times)]
    r, x, y, h = (_at(poly, t) for t in params)
    if _complete(r, x, "side") != (y, h):
        raise ArithmeticError("invalid level square")
    defects = []
    for k in range(4):
        p, b, c, d = params[k:]+params[:k]
        defects.append((_defect(poly, p, b, d, None), _defect(poly, p, b, c, None)))
    (a, b), (u, v) = defects[:2]
    order = "".join("RXYH"[k] for k in sorted(range(4), key=lambda j: (clocks[j]-clocks[0]) % 1))
    return dict(level=level, times=clocks, sign=1 if det > 0 else -1, labels=(b+u, a-b, v),
                order=order, defects=defects, corners=[r, x, y, h])


def _squares(tris, gap):
    n = len(tris)//2
    for i, tri in enumerate(tris):
        def r(z):
            return z[1]
        base = _band(UNIT, i, r)
        shift = i//2+n*gap
        for j in range(2*int(shift), 2*int(shift)+4):
            def x(z):
                return z[1]+shift-j//2
            cell = _band(base, j, x)
            if not cell:
                continue
            other = j % len(tris)

            def pair(z):
                return _complete(_eval(tri, z[0], r(z)), _eval(tris[other], z[0], x(z)), "side")

            for k, y, line, dy in _targets(tris, cell, lambda z: pair(z)[0]):
                for l, h, root, dh in _targets(tris, line, lambda z: pair(z)[1]):
                    z = root[0]
                    yield _describe(tris, (i, other, k, l), [t(z) for t in (r, x, y, h)],
                                    z[0], cross(dy, dh))


def check(data, details=False):
    if not isinstance(data, dict):
        raise ValueError("expected inner, outer and gap")
    tris = _annulus(data)
    gap = point([data.get("gap"), 0])[0]
    if not 0 < gap < 1:
        raise ValueError("gap must be strictly between zero and one")
    out = dict(status="Proof draft", test="A119", lemma="L142", gap=gap)
    tables = []
    for key in ("inner", "outer"):
        side = phasevolume.check(dict(polygon=data[key], gap=gap))
        if not side["regular"]:
            return dict(out, regular=False, reason=f"{key} endpoint: {side['reason']}")
        tables.append(Counter({row["labels"]: row["Y"] for row in side["degrees"]}))
    try:
        hits = sorted(_squares(tris, gap), key=lambda row: row["level"])
    except Irregular as err:
        return dict(out, regular=False, reason=str(err))
    degrees = Counter()
    for row in hits:
        degrees[row["labels"]] += row["sign"]
    start, end = tables
    table = []
    for label in sorted(start.keys() | end.keys() | degrees.keys()):
        if start[label]-end[label] != degrees[label]:
            raise ArithmeticError("level and endpoint counts disagree")
        table.append(dict(labels=label, inner=start[label], outer=end[label], squares=degrees[label]))
    out.update(regular=True, degrees=table, count=len(hits), total=sum(degrees.values()),
               comparison=True, scope="Prescribed gap in this annulus only.")
    if details:
        out["hits"] = hits
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="inner, outer and gap in JSON, or - for stdin")
    parser.add_argument("--details", action="store_true", help="include the labelled level squares")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        out = check(json.loads(raw, parse_float=F), args.details)
    except (ValueError, OSError) as err:
        parser.error(str(err))
    print(json.dumps(out, indent=2, default=str))


if __name__ == "__main__":
    main()
