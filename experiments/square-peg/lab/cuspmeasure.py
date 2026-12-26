#!/usr/bin/env python3
"""Proof draft A165. Exact pullback areas and first moments for one graph bank."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from components import _turn
from cuspray import _banks
from prism import _clip_to
from supportarc import _hull


def _integrate(poly, value):
    """Integrate an affine function on a convex counterclockwise polygon."""
    if len(poly) < 3:
        return F(0)
    a = poly[0]
    return sum(_turn(a, b, c)*(value(a)+value(b)+value(c))/6
               for b, c in pairwise(poly[1:]))


def _patches(poly, caps, project):
    for cap in caps:
        p = _clip_to(poly, cap, project)
        if len(p) >= 3:
            yield p


def _measure(data, details):
    rows = _banks(data)
    caps = [_hull([(x, f), (z, g), (z, d), (x, b)])
            for (x, f, b), (z, g, d) in pairwise(rows)]
    # Either target in the cap bounds both |x-X| and |f(x)-f(X)|.
    span = max(r[2] for r in rows)-min(r[1] for r in rows)
    right = rows[-1][0]
    knots = [(-2*span, F(0))]+[r[:2] for r in rows]+[(right+2*span, rows[-1][1])]
    pieces = [(x, z, (g-f)/(z-x), f) for (x, f), (z, g) in pairwise(knots)]
    if any(abs(p[2]) > 1 for p in pieces):
        raise ValueError("lower bank must be 1-Lipschitz")
    area = sum(_integrate(p, lambda _: 1) for p in caps)
    moment = sum(_integrate(p, lambda t: t[0]) for p in caps)
    masses, moments, negative = [[F(0), F(0)] for _ in range(3)]
    overlap = shift = F(0)
    patches = []
    for i, (a, b, u, f) in enumerate(pieces):
        for j, (c, d, v, g) in enumerate(pieces[:i+1]):
            J = 1-u+v+u*v
            patches.append(dict(x=i, X=j, jacobian=J))
            if not J:
                continue
            cell = [(a, c), (b, c), (b, d)]
            if j < i:
                cell.append((a, d))

            def maps(p):
                x, z = p
                y, w = f+u*(x-a), g+v*(z-c)
                return (x+w-y, y+x-z), (z+w-y, w+x-z)

            for k in (0, 1):
                for patch in _patches(cell, caps, lambda p: maps(p)[k]):
                    mass = J*_integrate(patch, lambda _: 1)
                    masses[k] += mass
                    moments[k] += J*_integrate(patch, lambda p: maps(p)[k][0])
                    if J < 0:
                        negative[k] -= mass
                    if k == 0:
                        shift += J*_integrate(patch, lambda p: p[0]-p[1])
                        for common in _patches(patch, caps, lambda p: maps(p)[1]):
                            overlap += J*_integrate(common, lambda _: 1)
    if masses != [area, area] or moments != [moment, moment]:
        raise ArithmeticError("signed pullback mismatch")
    minimum = min(p["jacobian"] for p in patches)
    if minimum >= 0 and not (0 <= overlap < area and shift > 0):
        raise ArithmeticError("strict cap loss failed")
    row = dict(min_J=minimum, singular=sum(not p["jacobian"] for p in patches),
               area=area, moment=moment, signed_common=overlap, signed_shift=shift,
               negative_mass=negative)
    if details:
        row.update(patches=patches, masses=masses, moments=moments)
    return row


def check(data, details=False):
    cases = data.get("cases")
    if not isinstance(cases, list) or not cases or not all(isinstance(c, dict) for c in cases):
        raise ValueError("supply graph cases")
    return dict(status="Proof draft", rows=[_measure(c, details) for c in cases])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, OSError) as exc:
        print(f"cuspmeasure: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
