#!/usr/bin/env python3
"""Proof draft A58 / L81. Three preferred boundary arcs of a lifted Jordan disk."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

from crosscuts import path
from directional import hull
from endpoint import cross, direct_winding, dot, sub
from fiber import check as fiber_check, difference, _intersections, _prefixes
from suffix import _at, _corners, _hits
from variation import lerp, restrict


STATES = {(0, 1, 0): "I", (-1, 1, 0): "X", (0, 0, 0): "Y", (0, 1, -1): "Z"}


def _square(ring, n, gap, row):
    """Search the whole contact graph against a full lap, including x and z."""
    graph = [(s*n, t*n) for s, t in row["time_pairs"]]
    for left, right in pairwise(graph if len(graph) > 1 else graph*2):
        xs = [left[0], right[0]]
        targets = [_corners(ring, gap, s)[2] for s in xs]
        for (a, c), _ in _hits(ring, xs, targets, xs, [s+n for s in xs]):
            b = left[1] if xs[0] == xs[1] else lerp(left, right, (a-xs[0])/(xs[1]-xs[0]))[1]
            d = a+gap
            arc = "x" if c < b else "y" if c < d else "z"
            return dict(arc=arc, times=dict(zip("abcd", (t/n for t in (a, b, c, d)))),
                        vertices=dict(zip("abcd", _corners(ring, gap, a))))
    return None


def _norm(v):
    return max(map(abs, v))


def _clearance(corner, polygon, scale):
    """Positive rational bound on distance from corner to nonincident edges."""
    radius = scale
    for p, q in pairwise(polygon+[polygon[0]]):
        v = sub(q, p)
        t = min(F(1), max(F(0), F(dot(sub(corner, p), v), dot(v, v))))
        delta = sub(lerp(p, q, t), corner)
        squared = dot(delta, delta)
        if squared:  # Zero precisely for the edge(s) through this puncture.
            radius = min(radius, squared*scale/(scale*scale+squared))
    return radius


def _detour(previous, corner, following, clearance):
    """Turn clockwise inside the local sector from incoming to outgoing ray."""
    u, v = sub(previous, corner), sub(following, corner)
    if not cross(u, v) and dot(u, v) >= 0:
        raise ArithmeticError("coincident or missing incident ray")
    radius = F(min(_norm(u), _norm(v), clearance), 8)
    u = tuple(radius*x/_norm(u) for x in u)
    v = tuple(radius*x/_norm(v) for x in v)
    rays = [u]
    for _ in range(4):
        if cross(u, v) <= 0 and dot(u, v) >= 0:
            rays.append(v)
            break
        u = u[1], -u[0]
        rays.append(u)
    else:
        raise ArithmeticError("failed to close a clockwise turn")
    return [tuple(x+y for x, y in zip(corner, direction)) for direction in rays]


def _words(ring, n, sample, b, d, anchor, times):
    """Compare all hits on one detoured path with the identity hit on y."""
    visits = sorted(set(times) | {anchor})
    if len(visits) == 1:
        return {anchor: ""}
    lo, hi = visits[0], visits[-1]
    knots = {t for t, _ in restrict(ring, [lo, hi])}
    knots.update(visits)
    knots.update(t for t in (b, d) if lo < t < hi)
    knots = sorted(knots)
    trace, index = [], {}
    for i, t in enumerate(knots):
        if t in (b, d):
            corner = _at(ring, t)
            radius = _clearance(corner, ring[:n], _norm(sub(sample["d"], sample["a"])))
            trace.extend(_detour(_at(ring, knots[i-1]), corner, _at(ring, knots[i+1]), radius))
        else:
            index[t] = F(len(trace))
            trace.append(_at(ring, t))
    cuts = _prefixes(trace, 1, sample, [dict(time_interval=[index[t], index[t]]) for t in visits])
    prefixes = dict(zip(visits, cuts, strict=True))
    return {t: difference(prefixes[anchor], prefix) for t, prefix in prefixes.items()}


def _probe_hits(ring, n, times, sample):
    for arc, (lo, hi) in zip("xyz", pairwise(times), strict=True):
        knots = restrict(ring, [lo, hi])
        for key in "abd":
            direction = sub(sample["c"], sample[key])
            for a, b, delta, params in _intersections(ring, knots, sample["c"], direction):
                yield dict(arc=arc, probe=key.upper(), crossing=delta, t_endpoints=params,
                           time_interval=[a/n, b/n])


def _counts(hits):
    counts = {}
    for probe in "ABD":
        classes = {}
        for hit in hits:
            if hit["probe"] != probe:
                continue
            key = hit["arc"], hit["word"]
            classes[key] = classes.get(key, 0)+hit["crossing"]
        counts[probe] = {k: v for k, v in classes.items() if v}
    if counts["A"] != counts["B"] or counts["B"] != counts["D"]:
        raise ArithmeticError("signed lift counts differ across probes")
    if any(abs(s) > 1 for s in counts["A"].values()):
        raise ArithmeticError("a proper line has crossing sum of magnitude above one")
    return {arc: counts["A"].get((arc, ""), 0) for arc in "xyz"}


def _radial_pairs(ring, n, b, d, hits, state):
    """Check strict radial nesting and suffix winding for preferred side hits."""
    suffix = [p for _, p in restrict(ring, [b, d])]
    pairs = {}
    for probe in "ABD":
        selected = [h for h in hits if h["probe"] == probe and not h["word"]]
        far = max((max(h["t_endpoints"]) for h in selected if h["arc"] == "y"), default=None)
        for hit in selected:
            if hit["arc"] == "y":
                continue
            if far is None or max(hit["t_endpoints"]) >= far:
                raise ArithmeticError("a preferred side hit has no farther preferred suffix hit")
            point = _at(ring, n*hit["time_interval"][0])
            if direct_winding(suffix, point) != 1:
                raise ArithmeticError("suffix winding about preferred side hit is not one")
            if hit["arc"].upper() == state:
                pairs[probe] = dict(near_t=hit["t_endpoints"][0], far_t=far)
    if state in ("X", "Z") and len(pairs) != 3:
        raise ArithmeticError("missing a double passage on a probe")
    return pairs


def _passages(ring, n, b, d, sample, hits, state):
    """Exhibit actual time intervals in the far quadrant, including both ends."""
    if state == "Y":
        return {}
    boundary = hull([p for _, p in restrict(ring, [b, d])])
    c = sample["c"]
    axes = [sub(c, sample[key]) for key in "bd"]
    intervals = {}
    for arc in ("y" if state == "I" else "y"+state.lower()):
        sides = [h for h in hits if h["arc"] == arc and h["probe"] in ("B", "D")]
        for first, last in pairwise(sides):
            if first["probe"] == last["probe"] or first["word"] or last["word"]:
                continue
            lo, hi = first["time_interval"][1], last["time_interval"][0]
            mid = sub(_at(ring, n*(lo+hi)/2), c)
            if not all(dot(axis, mid) > 0 for axis in axes):
                continue
            # No other side hit between these two. Every interior point
            # lies in the open quadrant, disjoint from all three cuts.
            points = [p for _, p in restrict(ring, [n*lo, n*hi])]
            if arc != "y" and any(cross(sub(v, u), sub(p, u)) <= 0
                                  for p in points for u, v in pairwise(boundary)):
                raise ArithmeticError("side passage is not strictly inside the suffix hull")
            intervals[arc] = dict(time_interval=[lo, hi], points=points,
                                  probes=[first["probe"], last["probe"]])
            break
        else:
            raise ArithmeticError("missing a preferred quadrant passage")
    return intervals


def _component(ring, n, h, row):
    result = {k: row[k] for k in ("index", "time_pairs", "sample", "signed_degree")}
    s, t = row["time_pairs"][0]
    result["sample_gaps"] = dict(x=t-s, y=s+h-t, z=1-h)
    witness = _square(ring, n, n*h, row)
    if witness:
        return dict(result, status="square_at_gap", square=witness, state=None)
    a, b, d = n*s, n*t, n*(s+h)
    anchor = next(hit["time_interval"][0] for hit in row["hits"]
                  if hit["probe"] == "A" and not hit["word"])
    sample = row["sample"]
    hits = sorted(_probe_hits(ring, n, [a, b, d, a+n], sample),
                  key=lambda hit: hit["time_interval"])
    words = _words(ring, n, sample, b, d, n*anchor, [n*hit["time_interval"][0] for hit in hits])
    for hit in hits:
        hit["word"] = words[n*hit["time_interval"][0]]
    y_words = {hit["time_interval"][0]: hit["word"] for hit in hits if hit["arc"] == "y"}
    if y_words != {hit["time_interval"][0]: hit["word"] for hit in row["hits"]
                   if hit["zone"] == "outward"}:
        raise ArithmeticError("suffix words disagree with A56")
    counts = _counts(hits)
    state = STATES.get(tuple(counts[k] for k in "xyz"))
    if not state or counts["y"] != row["canonical_outward"]:
        raise ArithmeticError("preferred crossing counts fail the four-state test")
    inside = bool(direct_winding(ring[:n], sample["c"]))
    if state == "I" and not inside:
        raise ArithmeticError("the lifted disk projects outside the polygon")
    pairs = _radial_pairs(ring, n, b, d, hits, state)
    passages = _passages(ring, n, b, d, sample, hits, state)
    return dict(result, status="computed", anchor_time=anchor, hits=hits, counts=counts,
                state=state, c_inside=inside, radial_pairs=pairs, passages=passages)


def check(data):
    base = fiber_check(data)
    polygon = path(data["polygon"])
    if polygon[0] == polygon[-1]:
        polygon.pop()
    n = len(polygon)
    ring = polygon*3+polygon[:1]
    rows = [_component(ring, n, base["gap"], row) for row in base["contacts"]]
    blocked = any(row["state"] is None for row in rows)
    degrees = None
    if not blocked:
        degrees = {}
        for state in "IXYZ":
            selected = [r for r in rows if r["state"] == state]
            total = sum(r["signed_degree"] for r in selected)
            degrees[state] = dict(components=len(selected), signed_degree=total, parity=total % 2)
        if sum(r["signed_degree"] for r in rows):
            raise ArithmeticError("nonzero total degree of marked contacts")
    return dict(test="A58", lemma="L81", proof="Proof draft", gap=base["gap"],
                z_gap=1-base["gap"],
                status="square_at_gap" if blocked else "computed",
                contacts=rows, unmarked_indices=[r["index"] for r in base["unmarked_contacts"]],
                states=degrees)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for standard input")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
        out = json.dumps(result, indent=2, default=str)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(out)
    return 0 if result["status"] == "computed" else 1


if __name__ == "__main__":
    sys.exit(main())
