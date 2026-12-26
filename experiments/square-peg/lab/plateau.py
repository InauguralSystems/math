#!/usr/bin/env python3
"""Proof draft A45 (L68). Exact square criterion for a winding plateau."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from annuli import angle_diff, det, direction_cmp, norm2, radii2, span, twelfths
from endpoint import point, sub
from search import search


def net_turns(path):
    """Sign and floor of twelve times the absolute net lift, avoiding zero."""
    wraps = 0
    for p, q in pairwise(path):
        sign = direction_cmp(p, q)
        if sign * det(p, q) > 0:  # The shorter turn crosses the positive ray.
            wraps += sign
    start, end = (0, path[0]), (wraps, path[-1])
    sign = (wraps > 0) - (wraps < 0) if wraps else direction_cmp(path[-1], path[0])
    angle = angle_diff(end, start) if sign >= 0 else angle_diff(start, end)
    return sign, twelfths(angle)


def check(data, *, witness=False):
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    path, marks, N = data.get("path"), data.get("marks"), data.get("N")
    if not isinstance(path, (list, tuple)) or len(path) < 4:
        raise ValueError("expected a path with at least four vertices")
    if (not isinstance(marks, (list, tuple)) or len(marks) != 2
            or any(type(i) is not int for i in marks)
            or not 0 < marks[0] < marks[1] < len(path)-1):
        raise ValueError("marks must be two increasing interior vertex indices")
    if type(N) is not int or N < 0:
        raise ValueError("N must be a nonnegative integer")
    center = point(data.get("center", [0, 0]))
    vertices = list(map(point, path))
    local = [sub(p, center) for p in vertices]
    i, j = marks
    m2, M2 = radii2(local)
    a, b = radii2(local[i:j+1])
    first, last = norm2(local[0]), norm2(local[-1])
    low, high = 2*a-b, 2*b-a
    direction = ("outward" if first < low and last > high else
                 "inward" if last < low and first > high else None)
    sign = net = initial = final = None
    if m2 > 0:
        sign, net = net_turns(local)
        initial = twelfths(span(local[:i+1]))
        final = twelfths(span(local[j:]))
    # Equality to N+1/6 turns is impossible for a pair of rational rays.
    conditions = dict(
        band=m2 > 0 and 4*M2 <= 5*m2,
        endpoints=direction is not None,
        initial_angle=initial is not None and initial < 12*N+2,
        final_angle=final is not None and final < 12*N+2,
        net_angle=net is not None and net >= 48*N+21,
    )
    failed = [key for key, ok in conditions.items() if not ok]
    bound = None if failed else 99*m2/50
    out = dict(test="A45", lemma="L68", proof="Proof draft", N=N,
               status="inconclusive" if failed else "certified", failed=failed,
               squared_range=[m2, M2], middle_squared_range=[a, b],
               endpoint_squared_radii=[first, last], strict_thresholds=[low, high],
               radial_order=direction, net_sign=sign,
               floor_twelfths=dict(initial_span=initial, final_span=final, abs_net=net),
               side_squared_lower_bound=bound)
    if witness:
        # No automatic closing edge. All four corners can lie anywhere.
        report = search(dict(Q=vertices, T=vertices, P=vertices))
        square = max(report["squares"], key=lambda s: F(s["side_squared"]), default=None)
        out["witness"] = None
        if square:
            out["witness"] = dict(square, meets_bound=(
                F(square["side_squared"]) >= bound if bound is not None else None))
        if bound is not None and (not square or
                report["finite_list_complete"] and not out["witness"]["meets_bound"]):
            raise ArithmeticError("polygonal search disagrees with the plateau test")
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON input or - for standard input")
    parser.add_argument("--witness", action="store_true", help="also run exact square search")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data, witness=args.witness)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(out, indent=2, default=str))
    return 0 if out["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
