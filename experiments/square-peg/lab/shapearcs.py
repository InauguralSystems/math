#!/usr/bin/env python3
"""Proof draft A103 / L126. Exact shape tests on polygonal parallelogram slices."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
import json
import sys

from components import _polygon
from halfturn import _cells, _roots, _sign, _tests, _value
from search import _number, _point


def _polys(poly, scale, edges, lo, hi):
    """dot, squared-length difference, signed area, first squared length."""
    def at(t):
        dot, diff, area = _tests(poly, scale, edges, t)
        n = len(poly)-1
        a, b = (_point(poly, k % n, time-k, scale)
                for k, time in zip(edges[:2], t))
        return dot, diff, area, sum((x-y)**2 for x, y in zip(a, b))

    mid = [(x+y)/2 for x, y in zip(lo, hi)]
    for x, y, z in zip(at(lo), at(mid), at(hi)):
        a = 2*(x+z-2*y)
        yield x, z-x-a, a


def _add(p, q, m=1):
    return tuple(x+m*y for x, y in zip(p, q))


def _targets(dot, diff, area, length, ratios, cotangents):
    """Each equation has a key for each accepted (dot sign, diff sign)."""
    yield dot, {(0, 1): "i_to_0", (0, -1): "i_to_infinity", (0, 0): "square"}
    yield diff, {(1, 0): "acute_unit_arc", (-1, 0): "obtuse_unit_arc"}
    for sign, name in ((1, "i_to_1"), (-1, "i_to_minus_1")):
        yield _add(_add(area, length, -1), dot, sign), {(sign, 1): name}
    for r in ratios:
        side = (r < 1)-(r > 1)
        yield _add(diff, length, r*r-1), {
            (s, side): f"ratio_{r}_{kind}"
            for s, kind in ((1, "acute"), (-1, "obtuse"), (0, "right"))}
    for k in cotangents:
        angle = (k > 0)-(k < 0)
        yield _add(dot, area, -k), {
            (angle, s): f"cot_{k}_{kind}"
            for s, kind in ((1, "shorter"), (-1, "longer"), (0, "equal"))}


def _at_sign(p, root):
    return _sign(*_value(p, root), root[2])


def _right_sign(p, root):
    """First nonzero coefficient in the translated quadratic."""
    _, b, a = p
    return (_at_sign(p, root) or _at_sign((b, 2*a, 0), root)
            or _sign(a, 0, 0))


def _samples(eq, controls):
    """On an identity, visit every attained vector of control signs."""
    if any(eq):
        yield from _roots(eq)
        return
    roots = {(F(0), 0, 0), (F(1), 0, 0)}
    for p in controls:
        if any(p):
            roots.update(_roots(p))
    for root in sorted(roots):
        yield root
        h, s, r = root
        if _sign(1-h, -s, r) <= 0:
            continue
        # Every open sign interval starts at one of these roots. No comparisons
        # between two different quadratic fields are needed.
        expected = [_right_sign(p, root) for p in controls]
        step = F(1, 2)
        while True:
            trial = (h+step, s, r)
            if (_sign(1-trial[0], -s, r) >= 0
                    and [_at_sign(p, trial) for p in controls] == expected):
                yield trial
                break
            step /= 2


def _witnesses(poly, scale, edges, times, ratios, cotangents):
    lo, hi = times[0], times[-1]
    dot, diff, area, length = _polys(poly, scale, edges, lo, hi)
    for eq, keys in _targets(dot, diff, area, length, ratios, cotangents):
        for root in _samples(eq, (dot, diff, area)):
            if _at_sign(area, root) <= 0:
                continue
            key = keys.get((_at_sign(dot, root), _at_sign(diff, root)))
            if key is None:
                continue
            if _at_sign(eq, root) or _at_sign(length, root) <= 0:
                raise ArithmeticError("invalid shape witness")
            h, s, r = root
            clocks = [[x+(y-x)*h, (y-x)*s] for x, y in zip(lo, hi)]
            yield key, dict(edges=edges, times=clocks, radicand=r,
                            dot=_value(dot, root), area=_value(area, root),
                            first_squared=_value(length, root),
                            squared_length_difference=_value(diff, root))


def check(data):
    poly, scale, orientation = _polygon(data, None)
    if orientation == "cw":
        poly.reverse()
    n = len(poly)-1
    u = _number(data.get("u", "1/2"))
    if not 0 < u < 1:
        raise ValueError("u must lie strictly between 0 and 1")

    def choices(key):
        items = data.get(key, [])
        if not isinstance(items, list):
            raise ValueError(f"{key} must be a list of rational numbers")
        return sorted(set(map(_number, items)))

    ratios, cotangents = choices("ratios"), choices("cotangents")
    if any(r <= 0 for r in ratios):
        raise ValueError("ratios must be positive")
    graph, samples = defaultdict(set), defaultdict(dict)
    cells, skipped = 0, []
    for edges, times in _cells(poly, u):
        cells += 1
        keys = [tuple(t % n for t in row) for row in times]
        start = keys[0]
        for v in keys:
            graph[start].add(v)
            graph[v].add(start)
        if len(times) > 2:
            skipped.append(start)
            continue
        for name, witness in _witnesses(poly, scale, edges, times, ratios, cotangents):
            samples[start].setdefault(name, witness)

    seen, parts = set(), []
    for start in sorted(graph):
        if start in seen:
            continue
        stack, vertices, witnesses = [start], set(), {}
        while stack:
            v = stack.pop()
            if v in seen:
                continue
            seen.add(v)
            vertices.add(v)
            stack.extend(sorted(graph[v]-seen))
            for key, witness in samples.get(v, {}).items():
                witnesses.setdefault(key, witness)
        invariant = (all(v[1:]+v[:1] in vertices for v in vertices)
                     if u == F(1, 2) else None)
        missing = sum(v in vertices for v in skipped)
        parts.append(dict(vertices=len(vertices), cyclic_invariant=invariant,
                          unsupported_cells=missing, witness_search_complete=not missing,
                          witnesses=witnesses))
    return dict(status="Proof draft", test="A103", lemma="L126",
                orientation=orientation, period=n, u=u, ratios=ratios,
                cotangents=cotangents, cells=cells, unsupported_cells=len(skipped),
                witness_search_complete=not skipped, components=parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon with optional u, ratios and cotangents in JSON, or -")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as src:
                data = json.load(src, parse_float=F)
        print(json.dumps(check(data), default=str, indent=2))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
