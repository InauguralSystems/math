#!/usr/bin/env python3
"""Proof draft A53 / L76. Check ordered endpoint sweeps on a Jordan polygon."""
import argparse
from fractions import Fraction as F
from itertools import combinations
import json
import sys

import components
import sectors
from endpoint import cross, dot, sub


def endpoint(path, scale, indices, p):
    """Indices are in positive traversal order, even for a final endpoint p."""
    rays = [sub(path[i], path[p]) for i in indices]
    visible = [j for j, i in enumerate(indices) if i != p]
    # The least angle of any feasible closed semicircle can start at a ray.
    first = next((j for j in visible if all(cross(rays[j], v) >= 0 for v in rays)), None)
    result = dict(endpoint=p, semicircle_start=None, passes=False)
    if first is None:
        return result
    result["semicircle_start"] = indices[first]

    # Each vertex together with its incident radial edges. A zero neighbor
    # is the anchor itself, so its radial segment includes all small radii.
    ranges = {}
    for j in visible:
        norms = [dot(v, v) for v in rays[max(0, j-1):j+2] if not cross(rays[j], v)]
        ranges[j] = min(norms), max(norms)

    equal = None
    for i, j in combinations(visible, 2):
        u, v = rays[i], rays[j]
        d, c = dot(u, v), cross(u, v)
        # Antipodal rays have zero determinant. A rise of pi starts on
        # the lower boundary of the chosen semicircle, a fall on the upper.
        if d < 0 and (c > 0 or (c == 0 and dot(rays[first], u) > 0)):
            return dict(result, excessive_rise=[indices[i], indices[j]])
        if d == 0 and c > 0 and equal is None:
            radius2 = min(ranges[i][1], ranges[j][1])
            if max(ranges[i][0], ranges[j][0]) <= radius2:
                equal = dict(ray_vertices=[indices[i], indices[j]],
                             radius_squared=str(F(radius2, scale**2)))
    return dict(result, passes=True, equal_radius_right_angle=equal)


def sweeps(data, *, witness=False):
    # A52 validates the polygon and the cover, and gives a direct comparison.
    old = sectors.sectors(data)
    path, scale, orientation = components._polygon(data, None)
    n = len(path)-1
    tests = []
    for a, b in data["intervals"]:
        indices = [(a+k) % n for k in range((b-a) % n+1)]
        if orientation == "cw":
            indices.reverse()
        for p in (a, b):
            tests.append(dict(interval=[a, b], **endpoint(path, scale, indices, p)))
    passes = not old["uncovered_vertices"] and all(t["passes"] for t in tests)
    out = {k: old[k] for k in ("polygon_orientation", "period", "marks", "tau_laps",
                                "uncovered_vertices")}
    out.update(status="Proof draft", test="A53", lemma="L76", a52_passes=old["passes"],
               endpoint_tests=tests, passes=passes)
    if not passes:
        return out

    strict = all(t["equal_radius_right_angle"] is None for t in tests)
    out["strict_at_equal_radii"] = strict
    bound = F(0)
    if strict or old["passes"]:
        gap = n*F(old["tau_laps"])
        d2, times = sectors._separation(path, scale, gap)
        bound = d2/2
        out.update(bound_source="A53" if strict else "A52",
                   cutoff_edge_time=str(gap), separation_squared=str(d2),
                   minimizing_times=list(map(str, times)), side_lower_bound_squared=str(bound))
    if witness:
        out["square"] = sectors._square(path, scale, orientation, bound)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true", help="seek an ordered square on success")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as source:
                data = json.load(source, parse_float=F)
        result = sweeps(data, witness=args.witness)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
    return int(not result["passes"])


if __name__ == "__main__":
    sys.exit(main())
