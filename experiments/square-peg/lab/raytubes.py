"""Compute L291's squared Euclidean tolerance and squared square-side bound.

Use the reference polygon alone. A Jordan replacement must respect
the marks and each edge tube, with no restriction on backtracking.
See notes/raytubes.md for the proof and hypotheses.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

from chordwidth import _dist2
from components import _polygon
from directional import det, sub


def _angle_factor(u, v):
    dot = u[0]*v[0] + u[1]*v[1]
    if dot <= 0:
        return Fraction(1, 2)
    cross2 = det(u, v)**2
    return Fraction(cross2, 4*(cross2+dot**2))


def bounds(data):
    """Return all L291 data in the original units, including the local bounds."""
    closed, scale, _ = _polygon(data, None)
    points = closed[:-1]
    n = len(points)
    feature2 = min(_dist2(p, a, b)
                   for i, p in enumerate(points)
                   for j, (a, b) in enumerate(zip(points, closed[1:]))
                   if i not in (j, (j+1) % n)) / scale**2
    radius2 = feature2/16
    corners = []
    for j, p in enumerate(points):
        a, b = points[j-1], closed[j+1]
        h2 = min(_dist2(a, p, b), _dist2(b, a, p)) / scale**2
        q2 = _angle_factor(sub(a, p), sub(b, p))
        local2 = h2*q2/12
        radius2 = min(radius2, local2)
        corners.append(dict(index=j, h_squared=h2, q_squared=q2,
                            local_radius_squared=local2))
    return dict(feature_squared=feature2, tube_radius_squared=radius2,
                side_squared_at_least=feature2/(72 if n == 3 else 8),
                corners=corners)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="reference polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        print(json.dumps(bounds(json.loads(raw, parse_float=Fraction)), default=str))
    except (OSError, ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
