#!/usr/bin/env python3
"""A20 / L43. Status: Proof draft. Check the critical 2-variation area estimate."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from endpoint import cross, dot, intersects, point, sub


def validate(arc):
    if len(arc) < 2 or arc[0] == arc[-1]:
        raise ValueError("expected an open arc with at least two distinct endpoints")
    edges = list(pairwise(arc))
    for i, (a, b) in enumerate(edges):
        if a == b:
            raise ValueError(f"zero-length edge {i}")
        if i:
            u, v = sub(arc[i-1], a), sub(b, a)
            if not cross(u, v) and dot(u, v) > 0:
                raise ValueError("adjacent edges overlap")
        for j in range(i-1):
            if intersects(a, b, *edges[j]):
                raise ValueError(f"edges {j} and {i} intersect")


def lerp(a, b, t):
    return tuple(x + t*(y-x) for x, y in zip(a, b))


def restrict(arc, interval):
    """Parameter i + t denotes fraction t along edge i."""
    s, t = point(interval)
    if not 0 <= s < t <= len(arc)-1:
        raise ValueError("interval must satisfy 0 <= s < t <= number of edges")

    def at(u):
        i = min(int(u), len(arc)-2)
        return lerp(arc[i], arc[i+1], u-i)

    times = [s] + [F(i) for i in range(1, len(arc)-1) if s < i < t] + [t]
    return [(u, at(u)) for u in times]


def max_squared_variation(values):
    """Return max sum of squared increments and one maximizing index list."""
    if not values:
        raise ValueError("empty coordinate list")
    best, previous = [F(0)], [None]
    for j in range(1, len(values)):
        score, i = max((best[i] + (values[j]-values[i])**2, i) for i in range(j))
        best.append(score)
        previous.append(i)
    path = [len(values)-1]
    while path[-1]:
        path.append(previous[path[-1]])
    return best[-1], path[::-1]


def variation(knots, axis):
    value, indices = max_squared_variation([p[axis] for _, p in knots])
    return {"squared": value, "partition": [knots[i][0] for i in indices]}


def integral(a, b):
    return (a[1]+b[1]) * (b[0]-a[0]) / 2


def excursions(knots):
    """Split at every contact with the full chord line, even a tangent vertex."""
    origin = knots[0][1]
    chord = sub(knots[-1][1], origin)
    piece = [knots[0]]
    for (s, a), (t, b) in pairwise(knots):
        u, v = cross(chord, sub(a, origin)), cross(chord, sub(b, origin))
        if u*v < 0:
            f = u / (u-v)
            hit = (s + f*(t-s), lerp(a, b, f))
            yield piece + [hit]
            piece = [hit]
        piece.append((t, b))
        if not v:
            if u:  # Off-line segment ending at a contact, not a line segment.
                yield piece
            piece = [(t, b)]


def excursion_data(piece):
    coords = [p for _, p in piece]
    x, y = zip(*coords)
    dx, dy = max(x)-min(x), max(y)-min(y)
    # Standard shoelace area, with positive sign for counterclockwise closure.
    area = sum(cross(a, b) for a, b in pairwise(coords + coords[:1])) / 2
    return {"interval": [piece[0][0], piece[-1][0]], "start": coords[0],
            "end": coords[-1], "signed_area": area, "osc_x": dx, "osc_y": dy,
            "box_area": dx*dy}


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("arc"), (list, tuple)):
        raise ValueError("expected a JSON object with arc vertices")
    if point((data.get("p", 2), data.get("q", 2))) != (2, 2):
        raise ValueError("this check supports only p = q = 2")
    arc = [point(v) for v in data["arc"]]
    validate(arc)
    knots = restrict(arc, data.get("interval", [0, len(arc)-1]))
    vx, vy = variation(knots, 0), variation(knots, 1)
    pieces = [excursion_data(piece) for piece in excursions(knots)]
    path = sum(integral(a, b) for (_, a), (_, b) in pairwise(knots))
    chord = integral(knots[0][1], knots[-1][1])
    signed = sum((e["signed_area"] for e in pieces), F(0))
    absolute = sum((abs(e["signed_area"]) for e in pieces), F(0))
    boxes = sum((e["box_area"] for e in pieces), F(0))
    sx = sum((e["osc_x"]**2 for e in pieces), F(0))
    sy = sum((e["osc_y"]**2 for e in pieces), F(0))
    bound2 = vx["squared"] * vy["squared"]
    checks = {
        "signed_identity": path - chord == -signed,
        "triangle": abs(path - chord) <= absolute,
        "each_box": all(abs(e["signed_area"]) <= e["box_area"] for e in pieces),
        "cauchy_schwarz": boxes**2 <= sx*sy,
        "oscillations": sx <= vx["squared"] and sy <= vy["squared"],
        "proof_bound": (path - chord)**2 <= bound2,
    }
    return {"test": "A20", "lemma": "L43", "status": "Proof draft",
            "interval": [knots[0][0], knots[-1][0]], "p": 2, "q": 2,
            "variation_x": vx, "variation_y": vy, "excursions": pieces,
            "path_integral": path, "chord_integral": chord, "error": path-chord,
            "signed_area_sum": signed, "absolute_area_sum": absolute,
            "box_area_sum": boxes, "osc_x_squared_sum": sx, "osc_y_squared_sum": sy,
            "proof_bound_squared": bound2, "checks": checks, "verified": all(checks.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON input path or - for standard input")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        report = check(data)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2, default=str))
    return 0 if report["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
