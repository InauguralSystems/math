#!/usr/bin/env python3
"""Proof draft A137. Exact projection and corner tests for hull joins."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from archull import _targets
from components import _polygon
from endpoint import cross, dot, sub
from sight import _step
from supportarc import _hull


def _positive(left, right):
    """A rational witness for simultaneous strict positivity on an edge."""
    lo, hi = F(0), F(1)
    for a, b in zip(left, right, strict=True):
        if a <= 0 and b <= 0:
            return None
        if a <= 0:
            lo = max(lo, -a/(b-a))
        if b <= 0:
            hi = min(hi, a/(a-b))
    return (lo+hi)/2 if lo < hi else None


def _leg(incoming, end):
    """Check (3) from the shared mark backwards, keeping the suffix maximum."""
    origin = incoming[-1]
    u, v = sub(origin, incoming[0]), sub(end, origin)

    def x(p):
        return dot(u, sub(origin, p))

    def values(p, maximum):
        b, c = _targets(p, end)
        return dot(v, sub(p, end)), cross(u, sub(c, origin)), maximum-x(b)

    furthest = x(origin)
    crossed = False
    needs_max = None
    for j in range(len(incoming)-2, -1, -1):
        p, q = incoming[j:j+2]
        # M_X = max(x(X), furthest). Each comparison gives affine data.
        left, right = values(p, furthest), values(q, furthest)
        crossed |= max(left[0], right[0]) > 0
        t = _positive(left[:2], right[:2])
        if t is not None:
            needs_max = dict(point=_step(p, sub(q, p), t), edge=j, parameter=t)
            for low, high in [(left, right), (values(p, x(p)), values(q, x(q)))]:
                t = _positive(low, high)
                if t is not None:
                    z = _step(p, sub(q, p), t)
                    return "unresolved", dict(point=z, edge=j, parameter=t)
        furthest = max(furthest, x(p))
    if needs_max is not None:
        return "suffix bound", needs_max
    return ("second support" if crossed else "first support"), None


def _join(arc, other, mark):
    u, v = sub(arc[-1], arc[0]), sub(other[-1], other[0])
    if cross(u, v) <= dot(u, v):
        return dict(mark=mark, rule="small turn", passes=True)
    if len(arc) == len(other) == 2:
        return dict(mark=mark, rule="triangle", passes=True)
    left, a = _leg(arc, other[-1])

    def flip(z):
        return z[0], -z[1]

    right, b = _leg([flip(p) for p in reversed(other)], flip(arc[0]))
    if b:
        b["point"] = flip(b["point"])
        b["edge"] = len(other)-2-b["edge"]
        b["parameter"] = 1-b["parameter"]
    return dict(mark=mark, rule="two supports", incoming=left, outgoing=right,
                incoming_example=a, outgoing_example=b,
                passes="unresolved" not in (left, right))


def check(data, details=False):
    closed, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a positive traversal")
    p = [tuple(F(t, scale) for t in z) for z in closed[:-1]]
    hull = _hull(p)
    sides = list(pairwise(hull+hull[:1]))
    marks = [i for i, z in enumerate(p)
             if any(cross(sub(b, a), sub(z, a)) == 0 for a, b in sides)]
    arcs = [(p+p)[a:b+1] for a, b in pairwise(marks+[marks[0]+len(p)])]
    out = dict(status="Proof draft", marks=marks, gaps=sum(len(a) > 2 for a in arcs),
               certifies_cyclic_square=False)
    for start, arc in zip(marks, arcs):
        u = sub(arc[-1], arc[0])
        for j, z in enumerate(arc):
            proj = dot(u, sub(z, arc[0]))/dot(u, u)
            if not 0 <= proj <= 1:
                out["slab_failure"] = dict(start=start, vertex=(start+j) % len(p),
                                           projection=proj)
                return out
    rows = [_join(arcs[i-1], arcs[i], m) for i, m in enumerate(marks)]
    out["unresolved"] = [r["mark"] for r in rows if not r["passes"]]
    out["certifies_cyclic_square"] = not out["unresolved"]
    if details:
        out["joins"] = rows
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
        print(f"slabglue: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
