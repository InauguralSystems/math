#!/usr/bin/env python3
"""Proof draft A109 / L132. Disk coverage and two turns seen from each support."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import sys

from components import _polygon, _turn
from endpoint import cross, dot, sub
from localize import _pockets
from onegap import _diameter2
from supportarc import _hull


def _large(d2, total2):
    """Test total2 < C^2*d2 by the unique polynomial root between 2 and 9/4."""
    if total2 <= 2*d2:
        return True
    if 4*total2 >= 9*d2:
        return False
    z = F(total2, d2)
    value = 0
    for coeff in (256, -2560, 8640, -11200, 4504, -900, 81):
        value = value*z+coeff
    return value < 0


def _breaks(lines):
    """Interior breakpoints of a lower envelope of affine functions on [0,1]."""
    stack = []
    for slope, intercept in sorted(set(lines), key=lambda line: (-line[0], line[1])):
        if stack and slope == stack[-1][0]:
            continue
        while stack:
            a, b, start = stack[-1]
            cut = F(intercept-b, a-slope)
            if start is None or cut > start:
                break
            stack.pop()
        stack.append((slope, intercept, cut if stack else None))
    return [t for _, _, t in stack[1:] if 0 < t < 1]


def _miss(poly, indices):
    """Return an uncovered point off the closed gap, if any, in edge units."""
    n = len(poly)-1
    pairs = [(poly[j], poly[k]) for j, k in combinations(indices, 2)]
    for step in range(n+1-len(indices)):
        i = (indices[-1]+step) % n
        base = poly[i]
        d = sub(poly[i+1], base)
        lines = []
        for p, q in pairs:
            u, v = sub(p, base), sub(q, base)
            lines.append((-dot(d, u)-dot(d, v), dot(u, v)))
        if step and min(b for _, b in lines) >= 0:
            return F(i)
        for t in _breaks(lines):
            if dot(d, d)*t*t + min(a*t+b for a, b in lines) >= 0:
                return i+t
    return None


def _turns(poly, indices, v, sign):
    """Seek three ordered vertices, the two outer directions beyond a right angle."""
    rays = [sub(poly[i], poly[v]) for i in indices]
    for j in range(1, len(indices)-1):
        def beyond(k):
            return dot(rays[j], rays[k]) < 0 and sign*cross(rays[j], rays[k]) > 0

        before = next((k for k in range(j) if beyond(k)), None)
        if before is None:
            continue
        after = next((k for k in range(j+1, len(indices)) if beyond(k)), None)
        if after is not None:
            return [indices[before], indices[j], indices[after]]
    return None


def check(data):
    poly, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("supply a counterclockwise polygon")
    n = len(poly)-1
    hull = _hull(poly[:-1])
    supports = [i for i in range(n)
                if any(_turn(a, b, poly[i]) == 0 for a, b in pairwise(hull+hull[:1]))]
    total2 = _diameter2(poly[:-1])
    gaps = []
    for a, b in _pockets(poly):
        indices = [(a+j) % n for j in range((b-a) % n+1)]
        d2 = _diameter2([poly[i] for i in indices])
        large = _large(d2, total2)
        miss = _miss(poly, indices)
        turns = []
        for sign in (1, -1):
            tests = [dict(vertex=v, triple=_turns(poly, indices, v, sign))
                     for v in supports if v not in (a, b)]
            turns.append(dict(sign=sign, tests=tests, passes=all(t["triple"] for t in tests)))
        signs = [t["sign"] for t in turns if t["passes"]]
        gaps.append(dict(arc=[a, b], diameter_squared=F(d2, scale**2), large=large,
                         uncovered_time=miss, turns=turns, signs=signs,
                         passes=large and miss is None and bool(signs)))
    return dict(status="Proof draft", test="A109", lemma="L132",
                diameter_squared=F(total2, scale**2), support_vertices=supports, gaps=gaps,
                candidates=[r["arc"] for r in gaps if r["passes"]],
                scope="Necessary conditions for nonzero K under square exclusion. No contact degree computed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf8")
        report = check(json.loads(raw, parse_float=F))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, default=str, indent=2))


if __name__ == "__main__":
    main()
