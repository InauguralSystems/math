#!/usr/bin/env python3
"""Exact necessary angle and orientation tests of L247 on polygonal squares."""
import argparse
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path

from components import _polygon
from endpoint import cross, sub
from squarephase import check as squares


# Represent a lifted angle by floor(angle / (pi/2)) and the tangent of
# the residual in [0, pi/2). These pairs compare in lexicographic order.
def _angle(vector):
    x, y = vector
    for q in range(4):
        if x > 0 and y >= 0:
            return q, F(y, x)
        x, y = y, -x
    raise ValueError("a direction needs a nonzero vector")


def _add(a, b):
    n, u = a
    m, v = b
    x, y = 1-u*v, u+v
    return (n+m, F(y, x)) if x > 0 else (n+m+1, F(-x, y))


def _negative(a):
    n, u = a
    return (-n-1, F(1, u)) if u else (-n, F(0))


def _directions(poly):
    vectors = [sub(b, a) for a, b in pairwise(poly)]
    angles = [_angle(vectors[0])]
    for vector in vectors[1:]+vectors[:1]:
        q, u = _angle(vector)
        p, t = angles[-1]
        q += 4*((p+2-q)//4)
        if (q, u) > (p+2, t):
            q -= 4
        if (q, u) == (p+2, t):
            raise ValueError("opposite incident rays of traversal")
        angles.append((q, u))
    q, u = angles[0]
    if angles.pop() != (q+4, u):
        raise ValueError("expected a positive traversal")
    return vectors, angles


def _interval(time, vectors, angles):
    j = int(time)
    if time != j:
        return angles[j], angles[j], (vectors[j],)
    # At the first clock the incoming angle belongs to the previous lap.
    n, u = angles[j-1]
    before = n-4*int(j == 0), u
    after = angles[j]
    return min(before, after), max(before, after), (vectors[j-1], vectors[j])


def _determinant(x, y, z, w):
    """Sign of det Im(V* R U), clearing positive lengths and denominators."""
    def tilt(v, sign):
        a, b = v
        return a-sign*b, b+sign*a

    return (cross(w, tilt(x, -1))*cross(y, tilt(z, -1))
            - cross(w, tilt(z, 1))*cross(y, tilt(x, 1)))


def _label(row, area, directions, start):
    # Counterclockwise geometric order is X,Y,Z,W. The clockwise rotation
    # about the midpoint takes (X,Z) to (W,Y).
    indices = [(start+j) % 4 for j in range(4)]
    x, y, z, w = [row["primitive"][i] for i in indices]
    b = (w+y-x-z)/area
    phase = (-b) % 1
    k = int(b+phase)
    intervals = [_interval(row["times"][i], *directions) for i in indices]
    low = high = (1-4*k, F(0))  # T + pi/2 - 2*k*pi
    for j, (a, h, _) in enumerate(intervals):
        if j % 2 == 0:
            a, h = _negative(h), _negative(a)
        low, high = _add(low, a), _add(high, h)
    dets = [_determinant(*v) for v in product(*(d for _, _, d in intervals))]
    vertex = any(a != h for a, h, _ in intervals)
    angle_ok = low <= (2, 0) and high >= (-2, 0)
    sign_ok = min(dets) <= 0
    transverse = not vertex and 0 not in dets
    if transverse:
        angle_ok = low < (2, 0) and high > (-2, 0)
    possible = bool(phase and angle_ok and sign_ok)
    return dict(input_diagonal=[indices[0], indices[2]], c_over_pi=phase, k=k,
                corrected_turn_range=[low, high], angle_ok=angle_ok, sign_ok=sign_ok,
                transverse_on_edges=transverse, passes=possible,
                passes_as_reference=possible and phase <= F(1, 2))


def check(data):
    path, scale, orientation = _polygon(data, None)
    if orientation == "cw":
        path.reverse()
    poly = [tuple(F(x, scale) for x in p) for p in path]
    directions = _directions(poly)
    solved = squares({"polygon": [[str(x), str(y)] for x, y in poly]}, details=True)

    def record(row):
        labels = [_label(row, solved["area"], directions, j) for j in (0, 1)]
        return dict(points=row["points"], side_squared=row["side_squared"],
                    gap_fraction=row["gap_fraction"], labels=labels,
                    passes=any(d["passes"] for d in labels),
                    passes_as_reference=any(d["passes_as_reference"] for d in labels))

    rows = [record(row) for row in solved["rows"]]
    samples = [record(f["sample"]) for f in solved["families"]]
    return dict(area=solved["area"], isolated=len(rows),
                isolated_positive_phase=sum(r["gap_fraction"] > 0 for r in rows),
                isolated_pass=sum(r["passes"] for r in rows),
                isolated_reference_pass=sum(r["passes_as_reference"] for r in rows),
                isolated_squares=rows, family_samples_only=samples)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    try:
        result = check(json.loads(args.input.read_text(), parse_float=F))
        if args.summary:
            result.pop("isolated_squares")
            result["untested_families"] = len(result.pop("family_samples_only"))
        print(json.dumps(result, default=str, indent=2))
    except (ArithmeticError, ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
