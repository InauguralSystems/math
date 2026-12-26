#!/usr/bin/env python3
"""Exact primitive phases for components of inscribed squares, regardless of clock order."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path

from bridge import _arc
from components import _polygon, components
from endpoint import cross, dot, sub
from itinerary import _at


def _prefix(poly):
    """Integrate (x dy - y dx)/2 along the edges of a closed polygon."""
    values = [F(0)]
    for a, b in pairwise(poly):
        values.append(values[-1]+cross(a, b)/2)
    return values


def _phase(values, period):
    a, b, c, d = values
    return (b-a+d-c) % period


def _gap(value, period):
    return min(value % period, (-value) % period)


def _record(poly, primitive, times, details):
    # The component solver already supplies geometric counterclockwise order.
    # Start at the lexicographically least point for reproducible output.
    points = [_at(poly, t) for t in times]
    start = points.index(min(points))
    times = times[start:]+times[:start]
    points = points[start:]+points[:start]
    edges = [sub(b, a) for a, b in pairwise(points+points[:1])]
    side2 = dot(edges[0], edges[0])
    if not side2 or any((-a[1], a[0]) != b for a, b in pairwise(edges+edges[:1])):
        raise ArithmeticError("expected a counterclockwise square")
    order = "".join(letter for t, letter in sorted(((t-times[0]) % (len(poly)-1), letter)
                                                   for t, letter in zip(times, "ABCD")))
    area = abs(primitive[-1])
    values = [primitive[int(t)]+cross(poly[int(t)], z)/2 for t, z in zip(times, points)]
    phase = _phase(values, area)
    gap = _gap(phase, area)

    # Check every starting corner. Reflection reverses geometric order
    # and negates each primitive when the input clock is retained.
    reflected = [-values[i] for i in (0, 3, 2, 1)]
    for sequence in (values, reflected):
        for i in range(4):
            if _gap(_phase(sequence[i:]+sequence[:i], area), area) != gap:
                raise ArithmeticError("phase gap changed under relabeling or reflection")

    # Independent shoelace computation on each forward arc closed by its chord.
    closed = []
    for i in range(4):
        j = (i+1) % 4
        arc = _arc(poly, times[i], times[j])
        h = _prefix(arc+arc[:1])[-1]
        expected = values[j]-values[i]-cross(points[i], points[j])/2
        if h != expected+primitive[-1]*int(times[j] < times[i]):
            raise ArithmeticError("primitive and closed arc area disagree")
        closed.append(h)

    gaps = [_gap(h, area) for h in closed]
    maxima = []
    for i, expected in enumerate((phase, (-phase) % area)):
        if (closed[i]+closed[i+2]+side2/2) % area != expected:
            raise ArithmeticError("opposite chord identity failed")
        total = gaps[i]+gaps[i+2]
        maximum = max(gaps[i], gaps[i+2])
        if not gap <= total + _gap(side2/2, area) <= 2*maximum + side2/2:
            raise ArithmeticError("opposite chord bound failed")
        maxima.append(maximum)
    result = dict(side_squared=side2, clock_order=order, phase=phase, gap=gap,
                  gap_fraction=gap/area, max_chord_gaps=maxima,
                  pair_bounds=[2*m+side2/2 for m in maxima])
    if details:
        result.update(times=times, points=points, primitive=values,
                      closed_areas=closed, chord_gaps=gaps)
    return result


def check(data, details=False):
    raw, scale, _ = _polygon(data, None)
    poly = [tuple(F(x, scale) for x in z) for z in raw]
    primitive = _prefix(poly)
    solved = components(data)
    rows = []
    families = []
    for orbit in solved["R_orbits"]:
        record = solved["components"][orbit[0]]
        if record["isolated"] and len(orbit) != 4:
            raise ArithmeticError("isolated square has fewer than four cyclic labels")
        times = [F(t) for t in record["sample"]["times"]]
        sample = _record(poly, primitive, times, details)
        if record["isolated"]:
            rows.append(sample)
        else:
            # L209 §7. Only gap and gap_fraction are asserted across the orbit.
            families.append(dict(gap=sample["gap"], gap_fraction=sample["gap_fraction"],
                                 sample=sample, component_ids=orbit))
    rows.sort(key=lambda r: (r["side_squared"], r["gap"], r["clock_order"], r["phase"]))
    return dict(status="Proof draft", oriented_area=primitive[-1], area=abs(primitive[-1]),
                isolated=len(rows), nonisolated_components=len(families), families=families, rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true", help="include clocks, points and signed areas")
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(), parse_float=F)
        print(json.dumps(check(data, args.details), default=str, indent=2))
    except (ArithmeticError, ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
