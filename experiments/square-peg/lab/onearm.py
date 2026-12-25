#!/usr/bin/env python3
"""Proof draft A91 / L114. Test every marked vertex for excluded incident chords."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from components import _polygon
from faces import _witness
from farthest import _square, _time
from sectors import _endpoint
from split import _cuts, _mix, _plus, _rot, _side
from endpoint import sub


def _check_mark(poly, i):
    p = poly[i]
    n = len(poly)-1
    quarter, blockers, square = None, [], None

    for sign in (1, -1):
        def targets(q):
            shift = _rot(sub(q, p), sign)
            return _plus(p, shift), _plus(q, shift)

        blocker = None
        for j, (a, b) in enumerate(pairwise(poly)):
            u, v = targets(a)
            w, z = targets(b)
            # Both end points of an overlap are included. Check all cuts, even
            # isolated simultaneous hits, and one point per remaining interval.
            cuts = sorted({F(0), F(1), *_cuts(u, w, poly), *_cuts(v, z, poly)})
            for t in cuts + [(s+t)/2 for s, t in pairwise(cuts)]:
                time = (j+t) % n
                if time == i:
                    continue
                x, y = _mix(u, w, t), _mix(v, z, t)
                sx = _side(poly, x)
                if sx < 0:
                    continue
                if sign == 1 and sx == 0 and quarter is None:
                    quarter = dict(q_time=time, q=_mix(a, b, t), rotated_time=_time(poly, x),
                                   rotated=x)
                sy = _side(poly, y)
                if sy < 0:
                    continue
                if sx == sy == 0 and square is None:
                    square = _square(poly, i, time, sign)
                if blocker is None:
                    blocker = dict(sign=sign, q_time=time, q=_mix(a, b, t), u=x, v=y,
                                   u_location="inside" if sx else "boundary",
                                   v_location="inside" if sy else "boundary")
        if blocker is not None:
            blockers.append(blocker)
    if quarter is None and blockers:
        raise ArithmeticError("quarter-turn and incident-chord tests disagree")
    return dict(vertex=i, right_sector=_endpoint(poly, 1, range(n), i),
                quarter_turn_clear=quarter is None, quarter_turn_blocker=quarter,
                all_incident_excluded=not blockers, incident_blockers=blockers,
                square_at_vertex=square)


def check(data, *, witness=False):
    path, scale, orientation = _polygon(data, None)
    poly = [(F(x, scale), F(y, scale)) for x, y in path]
    rows = [_check_mark(poly, i) for i in range(len(poly)-1)]
    quarter = [r["vertex"] for r in rows if r["quarter_turn_clear"]]
    passing = [r["vertex"] for r in rows if r["all_incident_excluded"]]
    result = dict(status="Proof draft", test="A91", lemma="L114",
                  polygon_orientation=orientation, quarter_turn_marks=quarter,
                  passing_marks=passing, passes=len(passing) >= 2, vertices=rows)
    if witness:
        result["witness"] = _witness(path, scale, F(0))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true",
                        help="independently seek an exact square on the polygon")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data, witness=args.witness)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
