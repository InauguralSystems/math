#!/usr/bin/env python3
"""Proof draft A50 / L73. Certify one polygonal replacement preserving all squares."""
import argparse
from fractions import Fraction as F
import json
from math import isqrt
import sys

from annuli import radii2
from attachment import nearest_completion
from crosscuts import path, simple_loop
from endpoint import cross, dot, point, sub
from interleaved import check as check_arms
from search import _number, search
from variation import lerp


def _read(data):
    if not isinstance(data, dict) or data.keys() - {"status", "polygon", "p", "target_over_pi"}:
        raise ValueError("expected polygon, p, target_over_pi and optional status")
    if data.get("status", "Proof draft") != "Proof draft":
        raise ValueError("the optional status must be 'Proof draft'")
    polygon = path(data.get("polygon"))
    if polygon and polygon[0] == polygon[-1]:
        polygon.pop()
    simple_loop(polygon)
    p = point(data.get("p"))
    target = _number(data.get("target_over_pi"))
    if target <= 0:
        raise ValueError("target_over_pi must be positive")
    for i, a in enumerate(polygon):
        v = sub(polygon[(i+1) % len(polygon)], a)
        u = sub(p, a)
        if not cross(u, v) and 0 < dot(u, v) < dot(v, v):
            return polygon, i, dot(u, v)/dot(v, v), p, target
    raise ValueError("p must be in the relative interior of an edge")


def _separation(polygon, edge, p):
    # Make the selected edge the last full edge, as expected by A47.
    start = edge+1
    order = polygon[start:] + polygon[:start]
    local = [sub(x, p) for x in order]
    d2 = radii2(local)[0]
    result = nearest_completion(local+local[:1])
    result["closest_edges"] = [(i+start) % len(polygon) for i in result["closest_edges"]]
    result["hull_relative_to_p"] = result.pop("hull_relative_to_tip")
    if not 0 <= result["distance_squared"] <= d2:
        raise ArithmeticError("the completion set must include all other edges")
    return d2, result


def _slot(a, b, t, eta, target):
    dx, dy = sub(b, a)
    # Rational endpoints, even when the edge has irrational Euclidean length.
    h = eta/(2*(abs(dx)+abs(dy)))
    report = check_arms(dict(modules=[dict(center=0, scale=eta/4, target_over_pi=target)]))
    if report["status"] != "certified":
        raise ArithmeticError("A49 arm or area test failed")
    arm = report["modules"][0]
    radius2 = h*h*(dx*dx+dy*dy)
    if not (0 < t-h < t+h < 1 and arm["disk_radius_upper"]**2 < radius2 < eta**2):
        raise ArithmeticError("invalid slot or insufficient room for the two arms")
    return dict(cuts=[lerp(a, b, t-h), lerp(a, b, t+h)], half_length_squared=radius2,
                scale=arm["scale"], turns=arm["turns"], disk_radius_upper=arm["disk_radius_upper"],
                V_area_magnitude_over_pi_exceeds=arm["area_magnitude_over_pi_lower"])


def check(data, *, inventory=False):
    polygon, edge, t, p, target = _read(data)
    d2, completions = _separation(polygon, edge, p)
    limit = min(d2/25, completions["distance_squared"])
    out = dict(proof="Proof draft", test="A50", lemma="L73", p=p, edge=edge,
               edge_parameter=t, target_over_pi=target, other_edges_distance_squared=d2,
               completions=completions, radius_squared_strict_limit=limit)
    if inventory:
        report = search(dict(polygon=polygon))
        out["inventory"] = dict(finite_list_complete=report["finite_list_complete"],
                                squares=report["squares"])
    if not limit:
        # A continuous family may pass through p without any inventory sample at p.
        ring = polygon+polygon[:1]
        fixed = search(dict(Q=[p, p], T=ring, P=ring))
        if not fixed["squares"]:
            raise ArithmeticError("the completion at p must give a nondegenerate square")
        return dict(out, status="square_vertex", witness=fixed["squares"][0])

    eta = F(isqrt(limit.numerator*limit.denominator), 2*limit.denominator)
    if inventory:
        for square in report["squares"]:
            for vertex in square["vertices"].values():
                v = sub(point(vertex), p)
                if dot(v, v) < limit:
                    raise ArithmeticError("old square violates the certified clearance")
    a, b = polygon[edge], polygon[(edge+1) % len(polygon)]
    return dict(out, status="certified", eta=eta, slot=_slot(a, b, t, eta, target))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for standard input")
    parser.add_argument("--inventory", action="store_true",
                        help="also search for all original squares, sampling continuous families")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data, inventory=args.inventory)
        result = json.dumps(out, indent=2, default=str)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(result)
    return 0 if out["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
