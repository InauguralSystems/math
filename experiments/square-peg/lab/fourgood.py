#!/usr/bin/env python3
"""Proof draft A152. Four good poles on parallelograms and the square correction."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import sys

from clocktrap import _pairs, _pieces
from components import _polygon
from endpoint import cross, dot, sub
from itinerary import Irregular
from search import search
from sidefan import check as shifted
from sight import _add, _rot, _step

GOOD = ((0, 0), (0, 0))


def _all_good(poly, times):
    v, s, q, r = times
    return (_pairs(poly, v, s, q, r) == GOOD and
            _pairs(poly, q, r, v, s) == GOOD)


def _sign(edges, clocks):
    """Two target inward velocities in independent V and R clocks."""
    v, s, q, r = [edges[int(x)] for x in clocks]
    iv, ir = _rot(v), _rot(r)
    ds = _add(v, iv), sub((0, 0), ir)
    dq = iv, sub(r, ir)
    det = cross(tuple(cross(s, z) for z in ds), tuple(cross(q, z) for z in dq))
    if not det:
        raise Irregular("singular square")
    return 1 if det > 0 else -1


def _corrections(data, poly):
    found = search(data)
    if not found["finite_list_complete"]:
        raise Irregular("nonisolated square family")
    edges = [sub(b, a) for a, b in pairwise(poly)]
    n = len(edges)
    orbits = []
    for sq in found["squares"]:
        values = [j+F(t) for j, t in zip(sq["segments"], sq["parameters"])]
        times = [values[k] for k in (0, 3, 1, 2)]
        if not all(t % 1 for t in times):
            raise Irregular("square at a vertex")
        if not _all_good(poly, times):
            continue
        if times != sorted(times, key=lambda t: (t-times[0]) % n):
            raise ArithmeticError("all-good square outside positive cyclic order")
        labels = []
        for i in range(4):
            clocks = times[i:]+times[:i]
            labels.append(dict(gap=(clocks[3]-clocks[0]) % n, sign=_sign(edges, clocks)))
        if any(a["sign"] == b["sign"] for a, b in pairwise(labels)):
            raise ArithmeticError("square signs failed to alternate")
        orbits.append(dict(times=times, area=F(sq["side_squared"]), labels=labels))
    return orbits


def _half_bound(poly):
    values = []
    for _, _, p, r, dp, dr in _pieces(poly, F(len(poly)-1, 2)):
        w, dw = sub(r, p), sub(dr, dp)
        t = max(0, min(1, -dot(w, dw)/dot(dw, dw))) if any(dw) else 0
        chord = _step(w, dw, t)
        values.append(dot(chord, chord))
    return min(values)


def _areas(data, poly, orbits):
    bound = _half_bound(poly)
    half = F(len(poly)-1, 2)
    raw = data.get("areas")
    if not isinstance(raw, list) or not raw:
        raise ValueError("supply nonempty areas")
    results = []
    for entry in raw:
        if type(entry) not in (int, str):
            raise ValueError("use integer or rational areas")
        try:
            area = F(entry)
        except (ValueError, ZeroDivisionError) as exc:
            raise ValueError("invalid area") from exc
        if not 0 < area < bound:
            raise ValueError("area must be below the half-lap bound and positive")
        small, large, spread = [], 0, 0
        for orbit in orbits:
            if orbit["area"] == area:
                raise Irregular("all-good square at the prescribed area")
            if orbit["area"] > area:
                large += 1
                continue
            labels = [a for a in orbit["labels"] if a["gap"] < half]
            if len(labels) > 1:
                raise ArithmeticError("multiple short spans of one orbit")
            if labels:
                small.append(labels[0]["sign"])
            else:
                spread += 1
        if (sum(small)+large+spread) % 2 != 1:
            raise ArithmeticError("orbit parity failed")
        results.append(dict(area=area, predicted_degree=sum(small),
                            short_spans=len(small), larger_orbits=large, spread_orbits=spread))
    return bound, results


def check(data, details=False):
    out = shifted(data, True)
    raw, scale, _ = _polygon(data, None)
    poly = [tuple(F(x, scale) for x in p) for p in raw]
    orbits = _corrections(data, poly)
    rows = []
    for row in out["readings"]:
        gap = row["gap"]
        selected = [a for orbit in orbits for a in orbit["labels"] if a["gap"] < gap]
        correction = sum(a["sign"] for a in selected)
        probes = []
        for probe in row["probes"]:
            signs = []
            for hit in probe["hits"]:
                if _all_good(poly, hit["clocks"]):
                    if hit["order"] != "VSQR":
                        raise ArithmeticError("all-good contact outside positive cyclic order")
                    signs.append(hit["sign"])
            y = -sum(signs)
            if y != correction:
                raise ArithmeticError(f"four-pole comparison failed at gap {gap}")
            item = dict(direction=probe["direction"], all_good=len(signs),
                        other=probe["contacts"]-len(signs), Y=y, remainder=row["side"]-y)
            if details:
                item["signs"] = signs
            probes.append(item)
        rows.append(dict(gap=gap, side=row["side"], labels=len(selected),
                         square_degree=correction, probes=probes))
    bound, areas = _areas(data, poly, orbits)
    result = dict(status="Proof draft", all_good_orbits=len(orbits), readings=rows,
                  half_bound=bound, areas=areas)
    if details:
        result["orbits"] = orbits
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (Irregular, ValueError, ArithmeticError, OSError) as exc:
        print(f"fourgood: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
