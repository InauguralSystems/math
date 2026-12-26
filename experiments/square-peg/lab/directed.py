#!/usr/bin/env python3
"""List the real directed square actions on a rational polygon (L307–309).

Use python3 -B directed.py examples/squarephase.json or pass - for stdin.
Both readings use positive boundary orientation, even on clockwise inputs.
A candidate satisfies the numerical bounds on the selected action. Multiple
candidates do not identify which one the selector uses.
"""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from directional import det, hull, sub
from endpoint import dot
from squarephase import check as phases


def _width_squared(points, scale):
    # Between consecutive edge normals the width is a positive sinusoid,
    # hence concave. Its minimum is attained at a hull edge normal.
    boundary = hull(points)
    values = []
    for a, b in pairwise(boundary):
        v = sub(b, a)
        height = max(det(v, sub(p, a)) for p in boundary)
        values.append(F(height**2, dot(v, v)*scale**2))
    return min(values)


def _readings(row, signed_area, period, width2, family):
    area = abs(signed_area)
    sign = 1 if signed_area > 0 else -1
    times = row["times"]
    arcs = []
    turns = 0
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
        wrap = sign*(times[j]-times[i]) < 0
        turns += wrap
        arcs.append(row["primitive"][j]-row["primitive"][i]+area*wrap)
    if sum(arcs) != area*turns or turns not in (1, 2, 3):
        raise ArithmeticError("invalid forward arc partition")
    if sum((sign*(b-a)) % period for a, b in pairwise(times+times[:1])) != period*turns:
        raise ArithmeticError("inconsistent clock lifts")
    readings = [area-arcs[i]-arcs[i+2] for i in (0, 1)]
    # The independent shoelace calculation in squarephase uses input order.
    # Changing a clockwise forward arc to a positive one adds one full area.
    caps = [h+(area if sign < 0 else 0) for h in row["closed_areas"]]
    for i, value in enumerate(readings):
        if value != area-caps[i]-caps[i+2]-row["side_squared"]/2:
            raise ArithmeticError("arc and cap actions differ")
    if sum(readings) != (2-turns)*area:
        raise ArithmeticError("opposite actions disagree with clock order")
    return dict(family=family, sample_times=times, sample_side_squared=row["side_squared"],
                forward_turns=turns, actions=readings,
                candidates=[a for a in readings if 0 < a < area and (area-a)**2 <= 2*width2*a])


def check(data):
    closed, scale, _ = _polygon(data, None)
    width2 = _width_squared(closed, scale)
    solved = phases(data, details=True)
    area = solved["area"]
    lower = min(area**2/(8*width2), area/2)
    rows = [_readings(row, solved["oriented_area"], len(closed)-1, width2, False)
            for row in solved["rows"]]
    rows.extend(_readings(item["sample"], solved["oriented_area"], len(closed)-1, width2, True)
                for item in solved["families"])
    candidates = sorted({c for row in rows for c in row["candidates"]})
    return dict(area=area, min_width_squared=width2, l307_lower=lower,
                l307_candidates=sorted({a for row in rows for a in row["actions"] if lower <= a < area}),
                candidates=candidates, rows=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        data = json.loads(raw, parse_float=F)
        print(json.dumps(check(data), default=str, indent=2))
    except (OSError, ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
