#!/usr/bin/env python3
"""Proof draft A15. Check the endpoint winding formula on an open polygonal arc."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys


def point(value):
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        raise ValueError("expected a point [x, y]")
    if any(isinstance(x, bool) or not isinstance(x, (int, float, str, F)) for x in value):
        raise ValueError("expected rational coordinates")
    try:
        return tuple(F(str(x)) if isinstance(x, float) else F(x) for x in value)
    except (ZeroDivisionError, ValueError) as error:
        raise ValueError(f"invalid rational point {value!r}") from error


def sub(p, q):
    return p[0] - q[0], p[1] - q[1]


def dot(u, v):
    return u[0]*v[0] + u[1]*v[1]


def cross(u, v):
    return u[0]*v[1] - u[1]*v[0]


def intersects(a, b, c, d):
    if any(max(min(i, j), min(k, l)) > min(max(i, j), max(k, l))
           for i, j, k, l in zip(a, b, c, d)):
        return False
    u, v = sub(b, a), sub(d, c)
    return (cross(u, sub(c, a))*cross(u, sub(d, a)) <= 0 and
            cross(v, sub(a, c))*cross(v, sub(b, c)) <= 0)


def validate(arc, z):
    if arc[0] == arc[-1]:
        raise ValueError("the arc must be open")
    if not cross(sub(arc[-1], arc[0]), sub(z, arc[0])):
        raise ValueError("z lies on the chord line")
    edges = list(pairwise(arc))
    for i, (a, b) in enumerate(edges):
        if a == b:
            raise ValueError("zero-length edge")
        if intersects(a, b, z, z):
            raise ValueError("z lies on the arc")
        if i:
            u, v = sub(arc[i-1], a), sub(b, a)
            if not cross(u, v) and dot(u, v) > 0:
                raise ValueError("adjacent edges overlap")
        for j in range(i-1):
            if intersects(a, b, *edges[j]):
                raise ValueError(f"edges {j} and {i} intersect")


def first_hit(arc, z):
    """Return the nearest forward intersection, splitting the arc at the hit."""
    chord = sub(arc[-1], arc[0])
    normal = -chord[1], chord[0]
    if dot(normal, sub(z, arc[0])) < 0:
        normal = chord[1], -chord[0]
    best = None
    for i, (c, d) in enumerate(pairwise(arc)):
        edge = sub(d, c)
        offset = dot(sub(c, z), chord)
        slope = dot(edge, chord)
        if slope:
            params = (-offset / slope,)
        elif offset:
            continue
        else:
            # z is off the trace, so a collinear edge is entirely on one side.
            params = (F(0), F(1))
        for t in params:
            if 0 <= t <= 1:
                p = tuple(x + t*dx for x, dx in zip(c, edge))
                distance = dot(sub(p, z), normal)
                if distance > 0 and (best is None or distance < best[0]):
                    best = distance, i, t, p
    if best is None:
        return None
    _, i, t, p = best
    before = arc[:i+1] if t else arc[:i]
    after = arc[i+1:] if t < 1 else arc[i+2:]
    return p, before, after, i, t


def direct_winding(arc, z):
    """Crossings of the downward ray on the arc and its straight return."""
    total = 0
    for a, b in pairwise(arc + [arc[0]]):
        u, v = sub(a, z), sub(b, z)
        if u[0] <= 0 < v[0] and cross(u, v) > 0:
            total += 1
        elif v[0] <= 0 < u[0] and cross(u, v) < 0:
            total -= 1
    return total


def wraps(directions):
    """Whole-turn corrections relative to arguments in [0, 2*pi)."""
    total = 0
    for u, v in pairwise(directions):
        det = cross(u, v)
        if not det and dot(u, v) <= 0:
            raise ValueError("direction segment meets zero")
        if u[1] < 0 <= v[1] and det > 0:
            total += 1
        elif v[1] < 0 <= u[1] and det < 0:
            total -= 1
    return total


def half_turn(back, left, right):
    """Compare the two CCW arguments measured from the direction p to z."""
    # Neither incident direction points back to z. The opposite ray has
    # argument pi and belongs to the first half, including its right endpoint.
    h, k = cross(back, left) < 0, cross(back, right) < 0
    earlier = h < k if h != k else cross(left, right) > 0
    return 1 if earlier else -1


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("arc"), (tuple, list)):
        raise ValueError("expected an object with arc and z")
    arc = [point(v) for v in data["arc"]]
    if len(arc) < 2:
        raise ValueError("expected at least two arc vertices")
    z = point(data.get("z"))
    validate(arc, z)
    hit = first_hit(arc, z)
    info = sigma = corrections = None
    endpoint = 0
    if hit is not None:
        p, before, after, i, t = hit
        a, b = arc[0], arc[-1]
        sigma = half_turn(sub(z, p), sub(before[-1], p), sub(after[0], p))
        # Follow alpha(0,v) -> alpha(0,1) -> alpha(v,1). The return
        # chord ends at a-p, antipodal to the first direction p-a.
        end = sub(a, p)
        mid = (-sigma*end[1], sigma*end[0])
        corrections = {
            "from_a": wraps(sub(q, a) for q in [p] + after),
            "to_b": wraps(sub(b, q) for q in before + [p]),
            "chord": wraps([sub(b, p), end]),
            "half_turn": wraps([end, mid, sub(p, a)]),
        }
        endpoint = sum(corrections.values())
        info = {"point": list(map(str, p)), "edge": i, "parameter": str(t),
                "vertex": t in (0, 1)}
    direct = direct_winding(arc, z)
    return {"test": "A15", "first_hit": info, "sigma": sigma,
            "turn_corrections": corrections, "endpoint_winding": endpoint,
            "direct_winding": direct, "matches": endpoint == direct}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="input JSON file or - for standard input")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    return 0 if result["matches"] else 1


if __name__ == "__main__":
    sys.exit(main())
