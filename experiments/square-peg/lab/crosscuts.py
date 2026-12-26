#!/usr/bin/env python3
"""A30 / L53. Status: Proof draft. Compute boundary increments by interior crosscuts."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from endpoint import cross, direct_winding, intersects, point
from slices import cells
from variation import integral, restrict, validate


def path(raw):
    if not isinstance(raw, list):
        raise ValueError("expected an ordered array of points")
    return [point(p) for p in raw]


def simple_loop(vertices):
    """Check a polygon with implicit closure, including both closing corners."""
    if len(vertices) < 3:
        raise ValueError("a simple loop needs at least three vertices")
    validate(vertices)
    validate([vertices[-2], vertices[-1], vertices[0]])
    validate([vertices[-1], vertices[0], vertices[1]])
    if any(intersects(vertices[-1], vertices[0], a, b) for a, b in pairwise(vertices[1:-1])):
        raise ValueError("closing edge meets a nonadjacent edge")


def shoelace(vertices):
    return sum(cross(a, b) for a, b in pairwise(vertices + vertices[:1])) / 2


def winding_area(vertices):
    """Integrate the signed lengths of the vertical sections of a simple loop."""
    area = F(0)
    for left, right, hits in cells(vertices + vertices[:1]):
        heights = sorted(h[2] for h in hits)
        for lo, hi in zip(heights[::2], heights[1::2], strict=True):
            z = ((left+right)/2, (lo+hi)/2)
            area += (right-left)*(hi-lo)*direct_winding(vertices, z)
    return area


def line_integral(arc):
    return sum(integral(a, b) for a, b in pairwise(arc))


def evaluate(polygon, arc, other, beta, full_area):
    validate(beta)
    if beta[0] != arc[0] or beta[-1] != arc[-1]:
        raise ValueError("crosscut must run from the selected start to the selected end")
    # Simplicity of both loops excludes contact with either boundary arc away
    # from the endpoints. One point then distinguishes interior from exterior.
    first = arc + beta[-2:0:-1]
    second = other + beta[1:-1]
    simple_loop(first)
    simple_loop(second)
    sample = tuple((x+y)/2 for x, y in zip(beta[0], beta[1]))
    if not direct_winding(polygon, sample):
        raise ValueError("crosscut lies outside the polygon")

    area, rest = winding_area(first), winding_area(second)
    along = line_integral(beta)
    increment = along-area
    checks = dict(shoelace=(area == shoelace(first) and rest == shoelace(second)),
                  orientation=(area*full_area > 0 and rest*full_area > 0),
                  partition=(area+rest == full_area),
                  increment=(increment == line_integral(arc)),
                  complement=(-along-rest == line_integral(other)))
    return dict(crosscut_integral=along, signed_area=area, complementary_area=rest,
                increment=increment, checks=checks)


def check(data):
    if not isinstance(data, dict):
        raise ValueError("expected a polygon, interval and crosscuts")
    polygon = path(data.get("polygon"))
    if polygon and polygon[0] == polygon[-1]:
        polygon.pop()
    simple_loop(polygon)
    n = len(polygon)
    s, t = point(data.get("interval"))
    if not (0 <= s < n and s < t < s+n):
        raise ValueError("interval must satisfy 0 <= start < n and start < end < start+n")
    ring = polygon + polygon + polygon[:1]
    arc = [p for _, p in restrict(ring, [s, t])]
    other = [p for _, p in restrict(ring, [t, s+n])]
    cuts = data.get("crosscuts")
    if not isinstance(cuts, list) or not cuts:
        raise ValueError("expected a nonempty array of crosscuts")
    full_area = shoelace(polygon)
    rows = []
    for i, raw in enumerate(cuts):
        try:
            rows.append(evaluate(polygon, arc, other, path(raw), full_area))
        except ValueError as exc:
            raise ValueError(f"crosscut {i}: {exc}") from exc
    agree = all(r["increment"] == rows[0]["increment"] for r in rows)
    return dict(test="A30", lemma="L53", status="Proof draft", interval=[s, t],
                start=arc[0], end=arc[-1], polygon_signed_area=full_area,
                direct_increment=line_integral(arc), crosscuts=rows, same_increment=agree,
                verified=agree and all(all(r["checks"].values()) for r in rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON path or - for standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
        report = check(json.loads(raw, parse_float=F))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
