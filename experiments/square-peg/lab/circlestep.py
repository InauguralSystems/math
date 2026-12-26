#!/usr/bin/env python3
"""A171. Equal circle steps on the six moves between three extreme points."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path

from endpoint import sub
from fourgood import _corrections
from itinerary import Irregular, _at
from rhombfan import _piece_hits
from rootcuts import X
from route import _input, _steps
from supportarc import _hull


def check(data, details=False):
    poly, marks = _input(data)
    n = len(poly)-1
    extreme = set(_hull(poly[:-1]))
    if any(poly[i] not in extreme for i in marks):
        raise ValueError("all three support points must be extreme")

    # The region from short gaps up to this staircase contains precisely
    # the labelings with at most one mark in the open forward span.
    prediction = 0
    for orb in _corrections(data, poly):
        for v, label in zip(orb["times"], orb["labels"]):
            if sum((i-v) % n < label["gap"] for i in marks) <= 1:
                prediction += label["sign"]

    # X = tan((theta-pi/2)/2). Targets have equal outward offsets.
    circle = (1+X*X, (-2*X, X*X-1), (2*X, X*X-1))
    rectangle = (1-X, (0, -1), (0, -1))
    rows = []
    for name, factors in [("circle", circle), ("rectangle", rectangle)]:
        hits = []
        for j, a, b, da, db in _steps(n, marks):
            v, r = _at(poly, a), _at(poly, b)
            piece = a, b, v, r, sub(_at(poly, a+da), v), sub(_at(poly, b+db), r)
            for h in _piece_hits(poly, [piece], factors, strict=True,
                                 fixed_vertex=0 if not da else 3):
                hits.append(dict(h, move=j, anchor=(a if not da else b) % n))
        degree = sum(h["sign"] for h in hits)
        if degree != prediction:
            raise ArithmeticError(f"{name} degree {degree} differs from {prediction}")
        row = dict(path=name, degree=degree, count=len(hits))
        if details:
            row["hits"] = hits
        rows.append(row)
    return dict(status="Proof draft", supports=marks, predicted=prediction, paths=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ArithmeticError, ValueError, OSError, Irregular) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
