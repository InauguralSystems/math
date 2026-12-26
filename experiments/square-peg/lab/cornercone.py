#!/usr/bin/env python3
"""Proof draft A141. Exact aperture bound for two ordered direction intervals."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from endpoint import cross, dot


def _ray(z):
    if not isinstance(z, list) or len(z) != 2 or any(type(t) not in (int, str) for t in z):
        raise ValueError("use two integers or rational strings per ray")
    try:
        x, y = map(F, z)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError("invalid rational coordinate") from exc
    if y < 0 or not (x or y):
        raise ValueError("use nonzero rays in the closed upper half-plane")
    return x, y


def _order(a, b):
    """Sign of the difference arg(b)-arg(a) on [0,pi]."""
    z = cross(a, b)
    if not z and dot(a, b) < 0:
        z = a[0]
    return (z > 0)-(z < 0)


def _sign(x):
    return (x > 0)-(x < 0)


def _compare(x, y, r):
    """Sign of x+y sqrt(r), with r positive."""
    if x*y >= 0:
        return _sign(x+y)
    return _sign(x)*_sign(x*x-y*y*r)


def _case(rays, details):
    if not isinstance(rays, list) or len(rays) != 4:
        raise ValueError("supply four bounding rays for each corner")
    a, b, c, d = map(_ray, rays)
    if _order(a, b) < 0 or _order(c, d) < 0:
        raise ValueError("bounds within each arm must be ordered")
    if _order(b, c) <= 0:
        return dict(passes=False, reason="intervals are not strictly separated")
    if not _order(a, b) or not _order(c, d):
        return dict(passes=True, reason="one arm has zero angular width", drop_vs_two=-1)
    # Both widths are positive and their sum is below pi.
    left, right = dot(a, b)/cross(a, b), dot(c, d)/cross(c, d)
    m = max(left, right)
    p = dot(b, c)/cross(b, c)
    # Divide (cot(g/2)-1)^2 - 2 cot(m) by two before isolating the radical.
    x, y, r = (p-1)*p+1-m, p-1, 1+p*p
    sign = _compare(x, y, r)
    out = dict(passes=sign < 0, drop_vs_two=sign)
    if details:
        out.update(cot_gap=p, cot_smaller_width=m,
                   sign_of=dict(constant=x, multiplier=y, radicand=r))
    return out


def check(data, details=False):
    corners = data.get("corners") if isinstance(data, dict) else None
    if not isinstance(corners, list) or not corners:
        raise ValueError("give a nonempty corners list")
    table = [_case(row, details) for row in corners]
    return dict(status="Proof draft", corners=table,
                all_supplied_bounds_pass=all(row["passes"] for row in table))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, OSError) as exc:
        print(f"cornercone: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
