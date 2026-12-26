#!/usr/bin/env python3
"""Proof draft A161. Check the full trace between two circular cutoffs."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from math import ceil, floor
from pathlib import Path
import sys

from archull import _samples
from components import _polygon
from endpoint import dot, point, sub
from itinerary import _at
from midarc import _nearest
from sight import _loc, _step


def _margins():
    """Normalize the A161 estimates by powers of s and then bound s by 1."""
    k = F(1, 256)
    o = (1+F(257, 255))/2
    pe = 1-2*F("4.1")*k
    st = (F("3.1")*k+(2+k)*F("2.1")+k/2+1)/(F(".96")-k)
    err = F("9.1")*k
    gap = 2*err*(1+F("2.1")+F("8.6"))
    tilt = (2*err+k)*F("3.1")+k
    if not (o < F("1.05") and pe > F(".96") and st < F("5.5") and
            gap < F(".84") and 2*err < F(".5") and tilt < F(".24")):
        raise ArithmeticError("cone estimate lost its strict margin")
    return dict(center=o, transverse=pe, scaled_shear=st, separation=gap, determinant=tilt)


def _norm(z):
    return dot(z, z)


def _match(z, u, limit):
    v = dot(z, u)
    return v > 0 and v*v >= limit*_norm(z)


def _miss(a, b, rays, low, high, limit):
    """Return a rational witness of failure on this segment or None."""
    w = sub(b, a)
    q = (_norm(w), 2*dot(a, w), _norm(a))
    events = [(q[0], q[1], q[2]-d) for d in (low, high)]
    for u in rays:
        j, k = dot(w, u), dot(a, u)
        events.append((0, j, k))
        events.append(tuple(t-limit*y for t, y in zip((j*j, 2*j*k, k*k), q)))
    for t in _samples(events):
        z = _step(a, w, t)
        if low < _norm(z) < high and not any(_match(z, u, limit) for u in rays):
            return t
    return None


def check(data, details=False):
    raw, scale, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [tuple(F(x, scale) for x in v) for v in raw]
    o = point(data.get("center"))
    if _loc(poly, o) != 1:
        raise ValueError("center must lie inside")
    r2, times = _nearest(poly, o)
    if len(times) < 2:
        raise ValueError("at least two contacts required")
    n = len(poly)-1
    x = point((data.get("clock"), 0))[0] % n
    if x in times:
        raise ValueError("mark an open arc between contacts")
    a = max(t if t < x else t-n for t in times)
    b = min(t if t > x else t+n for t in times)
    origin = _at(poly, x)
    trace = [sub(z, origin) for z in poly]
    arc = [_at(trace, a)]+[trace[j % n] for j in range(floor(a)+1, ceil(b))]+[_at(trace, b)]
    d2 = max(_norm(sub(v, w)) for v, w in combinations(arc, 2))
    if not isinstance(data.get("rays"), list) or len(data["rays"]) != 2:
        raise ValueError("give exactly two rays")
    rays = list(map(point, data["rays"]))
    if rays[0] == rays[1] or any(_norm(u) != 1 for u in rays):
        raise ValueError("use distinct unit directions")
    s2 = _norm(sub(*rays))/4
    low, high = r2*s2/512**2, F("2.1")**2*d2/s2
    limit = (1-(s2/256)**2/2)**2
    ok = any(all(_norm(z) <= low or _match(z, u, limit)
                 for z, u in zip((arc[0], arc[-1]), pair)) for pair in (rays, rays[::-1]))
    failed = []
    for j, (v, w) in enumerate(pairwise(trace)):
        t = _miss(v, w, rays, low, high, limit)
        if t is not None:
            failed.append(j+t)
    result = dict(status="Proof draft", interval=[a, b], opposite_endpoints=ok,
                  criterion_met=ok and not failed, failed_clocks=failed,
                  inner_squared=low, outer_squared=high, margins=_margins())
    if details:
        result.update(center=o, marked=origin, radius_squared=r2,
                      diameter_squared=d2, tolerance=s2/256, contacts=times)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, OSError) as exc:
        print(f"coneband: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
