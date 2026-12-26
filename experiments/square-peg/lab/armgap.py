#!/usr/bin/env python3
"""Proof draft A145. Rational lower bounds on the opposite-arm separation integral."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from math import isqrt
from pathlib import Path
import sys

from cornercone import _ray
from endpoint import cross, dot, sub, validate


def _portions(arm, threshold):
    """Union of closed pieces outside the open coordinate square."""
    for a, b in pairwise(arm):
        for j in (0, 1):
            for sign in (1, -1):
                x, y = sign*a[j], sign*b[j]
                if max(x, y) < threshold:
                    continue
                if min(x, y) >= threshold:
                    yield a, b
                    break
                t = (threshold-x)/(y-x)
                p = tuple(u+t*(v-u) for u, v in zip(a, b))
                yield (a, p) if x > y else (p, b)


def _point_segment(p, a, b):
    v, w = sub(b, a), sub(p, a)
    t = min(1, max(0, dot(w, v)/dot(v, v))) if a != b else 0
    e = tuple(x-t*y for x, y in zip(w, v))
    return dot(e, e)


def _distance_sq(a, b, c, d):
    # The segments come from disjoint parts of the validated arms.
    return min(_point_segment(a, c, d), _point_segment(b, c, d),
               _point_segment(c, a, b), _point_segment(d, a, b))


def _bound(arms, radius):
    x, y = arms
    squared = min(_distance_sq(a, b, c, d)
                  for first, second in ((x, y), (y, x))
                  for a, b in _portions(first, 7*radius/10)
                  for c, d in pairwise(second))
    # Round down to a rational multiple of the scale.
    units = 10**9
    z = squared*(units/radius)**2
    return squared, radius*isqrt(z.numerator//z.denominator)/units


def _input(data):
    if not isinstance(data, dict):
        raise ValueError("supply incoming and outgoing arms and decreasing radii")
    arms = []
    for name in ("incoming", "outgoing"):
        raw = data.get(name)
        if not isinstance(raw, list) or not raw:
            raise ValueError("each arm needs at least one nonzero point")
        arm = [(F(0), F(0))]+list(map(_ray, raw))
        if any(p[1] == 0 for p in arm[1:]):
            raise ValueError("keep the arms in the open upper half-plane")
        arms.append(arm)
    arc = arms[0][::-1]+arms[1][1:]
    z = (0, -1)
    if not cross(sub(arc[-1], arc[0]), sub(z, arc[0])):
        z = (1, -1)
    validate(arc, z)
    raw = data.get("radii")
    if not isinstance(raw, list) or len(raw) < 2 or any(type(z) not in (int, str) for z in raw):
        raise ValueError("give two or more radii as integers or rational strings")
    try:
        radii = list(map(F, raw))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid radius") from exc
    if any(a <= b or b <= 0 for a, b in pairwise(radii)):
        raise ValueError("radii must decrease strictly and stay positive")
    if any(max(dot(p, p) for p in arm) < radii[0]**2 for arm in arms):
        raise ValueError("both arms must reach the largest radius")
    return arms, radii


def check(data, details=False):
    arms, radii = _input(data)
    total = F(0)
    rows = []
    for hi, lo in pairwise(radii):
        squared, lower = _bound(arms, lo)
        contribution = lower*(1/lo-1/hi)
        total += contribution
        if details:
            rows.append(dict(hi=hi, lo=lo, relaxed_squared=squared,
                             distance_lower=lower, integral_lower=contribution))
    result = dict(status="Proof draft", integral_lower=total, half_lower=total/2)
    if details:
        result["bands"] = rows
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, OSError) as exc:
        print(f"armgap: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
