#!/usr/bin/env python3
"""Proof draft A47 (L70). Exact first spiral attachment to a polygonal arc."""
import argparse
from fractions import Fraction as F
from itertools import pairwise, product
import json
from math import ceil, isqrt, lcm
import sys

from annuli import radii2
from directional import distance2, hull
from endpoint import point, sub
from search import _cube_vertices, _number, _reduce, search
from variation import lerp, validate


def contribution(j, p):
    """Contributions of A,B,C to J*A - (I+J)*B + C."""
    x, y = p
    return ((-y, x), (y-x, -x-y), (x, y))[j]


def completion_hull(triple, scale):
    """The full image of one edge box, in coordinates relative to the tip."""
    terms = [[contribution(j, p) for p in edge] for j, edge in enumerate(triple)]
    # Fix a dummy fourth parameter at zero to reuse the exact square solver.
    rows = [[b[k]-a[k] for a, b in terms] + [0, -sum(a[k] for a, b in terms)]
            for k in range(2)]
    rows.append([0, 0, 0, 1, 0])
    reduced, pivots = _reduce(rows)
    if reduced is None:
        return []
    completions = []
    for ts in _cube_vertices(reduced, len(pivots)):
        A, B, C = [lerp(*edge, t) for edge, t in zip(triple, ts[:3])]
        completions.append(tuple((a-b+c)/scale for a, b, c in zip(A, B, C)))
    return hull(completions) if completions else []


def nearest_completion(local):
    """K0 includes the start of the final edge, even for a single-edge arc."""
    scale = lcm(*(x.denominator for p in local for x in p))
    edges = list(pairwise([tuple(int(x*scale) for x in p) for p in local]))
    if len(edges) == 1:
        edges.insert(0, (edges[0][0], edges[0][0]))
    terminal = len(edges)-1
    best, active = None, 0
    for indices in product(range(len(edges)), repeat=3):
        if min(indices) == terminal:
            continue
        poly = completion_hull([edges[i] for i in indices], scale)
        if poly:
            active += 1
            dist = distance2(poly)
            if best is None or dist < best[0]:
                best = dist, indices, poly
    if best is None:
        raise ArithmeticError("collapsed triples must include the prior arc")
    return dict(distance_squared=best[0], active_boxes=active,
                closest_edges=list(best[1]), hull_relative_to_tip=best[2])


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("arc"), (list, tuple)):
        raise ValueError("expected an object with arc and target_over_pi")
    arc = [point(p) for p in data["arc"]]
    validate(arc)
    target = _number(data.get("target_over_pi"))
    if target <= 0:
        raise ValueError("target_over_pi must be positive")
    result = dict(test="A47", lemma="L70", proof="Proof draft",
                  tip=arc[-1], target_over_pi=target)
    report = search(dict(Q=arc, T=arc, P=arc))
    if report["squares"]:
        return dict(result, status="contains_square", witness=report["squares"][0])
    local = [sub(p, arc[-1]) for p in arc]
    d2 = radii2(local[:-1])[0]
    completions = nearest_completion(local)
    limit = min(d2/25, completions["distance_squared"])
    if not limit > 0:
        raise ArithmeticError("zero separation on a simple square-free arc")
    # For limit = n/d, floor(sqrt(n*d))/d is a positive rational <= sqrt(limit).
    eta = F(isqrt(limit.numerator*limit.denominator), 2*limit.denominator)
    scale = eta/4
    turns = ceil(target/(scale*scale))
    return dict(result, status="certified", prior_distance_squared=d2,
                completions=completions, radius_squared_strict_limit=limit, eta=eta,
                spiral=dict(M=10, k=1, scale=scale, turns=turns,
                            area_over_pi_strictly_greater_than=turns*scale*scale))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON input or - for standard input")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(out, indent=2, default=str))
    return 0 if out["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
