#!/usr/bin/env python3
"""Proof draft A85 / L108. Exact opposite-face sweeps on a Jordan polygon."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

import components
from endpoint import cross, dot, sub
from sectors import _separation
from split import _cuts, _mix, _plus, _rot, _side
from supportarc import _hull


def _events(hull):
    """One event per unoriented normal. A pair of parallel faces has two orders."""
    m = len(hull)
    done = set()
    for i, (a, b) in enumerate(zip(hull, hull[1:] + hull[:1])):
        if i in done:
            continue
        heights = [cross(sub(b, a), sub(z, a)) for z in hull]
        top = max(heights)
        far = [j for j, h in enumerate(heights) if h == top]
        if len(far) == 1:
            yield [[(i, far[0])]]
        else:
            j = next(k for k in far if (k+1) % m in far)
            done.add(j)
            yield [[(i, j), (j, (i+1) % m)], [(j, i), (i, (j+1) % m)]]


def _gaps(poly, start, end):
    """Split at all contacts with the support line, including a collinear run."""
    n = len(poly)-1
    direction = sub(poly[end], poly[start])
    marks = [k for k in range(start, start + (end-start) % n + 1)
             if not cross(direction, sub(poly[k % n], poly[start]))]
    return [(s, t) for s, t in pairwise(marks) if t > s+1]


def _intervals(poly, start, end, pivot, sign):
    """Traverse a whole face arc, including supported portions for square checks."""
    n = len(poly)-1
    b = poly[pivot]

    def corners(p):
        offset = _rot(sub(p, b), sign)
        u, v = _plus(b, offset), _plus(p, offset)
        return (u, v) if sign == 1 else (v, u)  # D,C in the directed side convention

    runs, pending = [], None
    for k in range(start, start + (end-start) % n):
        left, right = poly[k % n], poly[(k+1) % n]
        (d, c), (e, g) = corners(left), corners(right)
        cuts = sorted({F(0), F(1), *_cuts(d, e, poly), *_cuts(c, g, poly)})

        def status(t):
            return _side(poly, _mix(d, e, t)), _side(poly, _mix(c, g, t))

        at = {t: status(t) for t in cuts}
        for t in cuts:
            if at[t] == (0, 0):
                p = _mix(left, right, t)
                a, z = (b, p) if sign == 1 else (p, b)
                delta = sub(a, z)
                return dict(sign=sign, time=k+t, side_squared=dot(delta, delta),
                            square=[a, z, _mix(c, g, t), _mix(d, e, t)])

        for s, t in pairwise(cuts):
            if status((s+t)/2) != (1, 1):
                continue
            if pending is None:
                pending = k+s, "DC"[at[s].index(0)]
            if 0 in at[t]:
                first, initial = pending
                final = "DC"[at[t].index(0)]
                weight = int(initial == "C") - int(final == "C")
                runs.append(dict(interval=[first, k+t], contacts=initial+final,
                                 weight=weight))
                pending = None
    if pending is not None:
        raise ArithmeticError("a strict interval reached a support endpoint")
    return dict(sign=sign, runs=runs, weight=sum(run["weight"] for run in runs))


def _move(poly, indices, face, anchor):
    n = len(poly)-1
    start, end, pivot = indices[face], indices[(face+1) % len(indices)], indices[anchor]
    d = sub(poly[start], poly[end])
    b = poly[pivot]
    # x,y,h,width have all been multiplied by the face length.
    xy = [(dot(d, sub(z, b)), cross(d, sub(z, b))) for z in poly[:-1]]
    h = xy[start][1]
    width = max(x for x, y in xy)-min(x for x, y in xy)
    if h <= 0 or min(y for x, y in xy) < 0 or max(y for x, y in xy) != h:
        raise ArithmeticError("invalid opposite supporting lines")
    gap_data = []
    for s, t in _gaps(poly, start, end):
        depth = h-min(xy[k % n][1] for k in range(s, t+1))
        gap_data.append(dict(interval=[s, t], relative_depth=depth/h))
    parts = []
    for sign in (1, -1):
        slope = min((y/(-sign*x) for x, y in xy if -sign*x > 0), default=None)
        cutoff = 1-min(h, width)/((1+slope)*h) if slope is not None else F(1)
        part = _intervals(poly, start, end, pivot, sign)
        part.update(slope=slope, required_relative_depth_above=cutoff)
        for run in part.get("runs", []):
            a, b_time = run["interval"]
            idx = next((j for j, g in enumerate(gap_data)
                        if g["interval"][0] <= a < b_time <= g["interval"][1]), None)
            if idx is None or gap_data[idx]["relative_depth"] <= cutoff:
                raise ArithmeticError("strict interval violates the gap or depth condition")
            run["gap"] = idx
        parts.append(part)
    return dict(face=[start, end], pivot=pivot, transverse_ratio=width/h, gaps=gap_data,
                parts=parts)


def _edges(face, n):
    a, b = face
    return [(a+k) % n for k in range((b-a) % n)]


def _face_distance(poly, ordered):
    """Disjoint polygonal arcs attain their distance at a vertex and a segment."""
    n = len(poly)-1
    times = [_edges(face, n) for face in ordered]
    best = None
    for j in (0, 1):
        for i in times[j]+[ordered[j][1]]:
            for k in times[1-j]:
                edge, delta = sub(poly[k+1], poly[k]), sub(poly[i], poly[k])
                t = max(F(0), min(F(1), dot(delta, edge)/dot(edge, edge)))
                d = sub(poly[i], _mix(poly[k], poly[k+1], t))
                pair = [k+t, i] if j else [i, k+t]
                option = dot(d, d), [u % n for u in pair]
                if best is None or option < best:
                    best = option
    return best


def _witness(path, scale, bound, ordered=None):
    stats = dict(interval_rejected=0, linear_systems=0, infeasible=0,
                 collapsed_only=0, positive_cells=0)
    for indices, vertices, _ in components._cells(path, stats):
        if ordered and any(i not in _edges(face, len(path)-1)
                           for i, face in zip(indices, ordered)):
            continue
        for times in vertices:
            sample = components._sample(path, scale, times)
            if F(sample["side_squared"]) >= bound:
                return sample
    return None


def check(data, *, witness=False):
    path, scale, orientation = components._polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    poly = [(F(x, scale), F(y, scale)) for x, y in path]
    n = len(path)-1
    hull = _hull(poly[:-1])
    indices = [poly.index(z) for z in hull]
    events, local = [], []
    gap = F(n, 4)
    for orders in _events(hull):
        variants = []
        primary = indices[orders[0][0][0]]
        for order in orders:
            moves = [_move(poly, indices, i, j) for i, j in order]
            for move in moves:
                for v in move["face"]:
                    k = abs(v-move["pivot"])
                    gap = min(gap, k, n-k)
                for part in move["parts"]:
                    if "square" in part:
                        return dict(status="Proof draft", test="A85", lemma="L108",
                                    reason="square_on_sweep", face=move["face"],
                                    pivot=move["pivot"], **part)
            weights = [0, 0]
            for move in moves:
                # Slot zero puts the primary face in the first clock.
                for part in move["parts"]:
                    first = (move["face"][0] == primary) == (part["sign"] == -1)
                    weights[0 if first else 1] += part["weight"]
            variants.append(dict(half_weights=weights, moves=moves))
        if len(variants) == 2:
            faces = [m["face"] for m in variants[0]["moves"]]
            for j in (0, 1):
                weights = [v["half_weights"][j] for v in variants]
                if weights[0] != weights[1]:
                    ordered = faces if not j else faces[::-1]
                    distance, times = _face_distance(poly, ordered)
                    local.append(dict(ordered_faces=ordered, weights=weights,
                                      distance_squared=distance, minimizing_times=times))
        events.append(variants)

    # The two antipodal pauses have independent choices, even at the same face pair.
    minimum = sum(min(r["half_weights"][j] for r in event)
                  for event in events for j in (0, 1))
    maximum = sum(max(r["half_weights"][j] for r in event)
                  for event in events for j in (0, 1))
    reason = ("different_windings" if minimum != maximum else
              "even_winding" if minimum % 2 == 0 else "inconclusive")
    result = dict(status="Proof draft", test="A85", lemma="L108", reason=reason,
                  min_winding=minimum, max_winding=maximum, events=events,
                  hull_vertices=indices, eta_laps=F(gap, n))
    if reason != "inconclusive":
        distance2, times = _separation(path, scale, gap)
        result.update(minimizing_times=times, side_lower_bound_squared=distance2/2)
        ordered = None
        if local:
            result["local_tests"] = local
            strongest = max(local, key=lambda r: r["distance_squared"])
            ordered = strongest["ordered_faces"]
            result["local_lower_bound_squared"] = strongest["distance_squared"]
        if witness:
            bound = result.get("local_lower_bound_squared", distance2/2)
            result["witness"] = _witness(path, scale, bound, ordered)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for standard input")
    parser.add_argument("--witness", action="store_true",
                        help="also find an exact square meeting a proved size bound")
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
