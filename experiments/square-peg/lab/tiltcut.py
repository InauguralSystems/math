#!/usr/bin/env python3
"""Proof draft A144. Construct opposite projection cuts for folded polygonal arms."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import sys

from cornercone import _ray
from endpoint import cross, dot, sub, validate, wraps


def _input(data):
    if not isinstance(data, dict):
        raise ValueError("supply two arms and a list of rays")
    arms = []
    for name in ("incoming", "outgoing"):
        raw = data.get(name)
        if not isinstance(raw, list) or len(raw) < 2:
            raise ValueError("each arm must reach the inner and outer circles")
        arm = [(F(0), F(0))]+list(map(_ray, raw))
        if any(z[1] == 0 for z in arm[1:]):
            raise ValueError("keep nonzero points in the open upper half-plane")
        arms.append(arm)
    x, y = arms
    validate(x[::-1]+y[1:], (0, -1))
    outer = dot(x[-1], x[-1])
    inner = outer/9
    indices = []
    for arm in arms:
        radii = [dot(z, z) for z in arm]
        if radii[-1] != outer or max(radii[:-1]) >= outer:
            raise ValueError("end both arms at their first hits of the common outer circle")
        i = next(i for i, r in enumerate(radii) if r >= inner)
        if radii[i] != inner:
            raise ValueError("include a vertex at the first hit of one third the outer radius")
        indices.append(i)
    if cross(y[-1], x[-1]) <= 0:
        raise ValueError("the outgoing endpoint must have smaller argument")
    rays = data.get("rays")
    if not isinstance(rays, list) or not rays:
        raise ValueError("supply a nonempty list of heading rays")
    return arms, indices, list(map(_ray, rays))


def _stop(arm, heights, m):
    """A prefix ending at the first hit, or at the outer radial stop."""
    if max(heights) <= 0:
        return arm, F(len(arm)-1)
    j = next(j for j, h in enumerate(heights) if h >= m)
    t = (m-heights[j-1])/(heights[j]-heights[j-1])
    return arm[:j]+[tuple(a+t*(b-a) for a, b in zip(arm[j-1], arm[j]))], j-1+t


def _cut(arms, indices, ray, sign, details):
    heights = [[sign*cross(ray, z) for z in arm] for arm in arms]
    near = max(max(h[:i+1]) for h, i in zip(heights, indices))
    if near <= 0:
        raise ValueError("ray must be strictly inside the joint inner angular spread")
    m = min([near]+[max(h) for h in heights if max(h) > 0])/2
    prefixes, clocks = zip(*(_stop(a, h, m) for a, h in zip(arms, heights)))
    legs = []
    for i, arc in enumerate(prefixes):
        values = [sign*cross(ray, z) for z in arc]
        other = prefixes[1-i]
        if values[-1] == m:
            assert max(values[:-1]) < m
            assert max(sign*cross(ray, z) for z in other) <= m
            leg = dict(type="first projection", signed_height=sign*m)
        else:
            # Compare the radii to 1+sqrt(2) without evaluating a radical.
            a = dot(arc[-1], arc[-1])
            b = max(dot(z, z) for z in other)
            assert a > b and (a+b)**2 > 8*a*b and max(values) == 0
            leg = dict(type="excluded by radius", larger_squared=a, prefix_squared=b)
        if details:
            leg.update(stop=arc[-1], clock=clocks[i])
        legs.append(leg)
    # Follow the actual polygonal path of T=i(V-R) along both legs.
    x, y = prefixes
    path = [sub(x[-1], r) for r in y]+[sub(v, y[-1]) for v in x[-2::-1]]
    turns = wraps([(-b, a) for a, b in path])
    # beta(b,0) is in (pi/2,3pi/2), beta(0,c) in (3pi/2,5pi/2).
    assert turns == int(y[-1][0] <= 0)
    result = dict(beta_minus_pi_vs_ray="greater" if sign > 0 else "less", legs=legs)
    if details:
        result["positive_axis_wraps"] = turns
    return result


def check(data, details=False):
    arms, indices, rays = _input(data)
    return dict(status="Proof draft", cuts=[
        dict(ray=e, positive=_cut(arms, indices, e, 1, details),
             negative=_cut(arms, indices, e, -1, details)) for e in rays])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, OSError) as exc:
        print(f"tiltcut: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
