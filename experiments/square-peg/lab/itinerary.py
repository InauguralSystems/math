#!/usr/bin/env python3
"""Proof draft A68 / L91. Read both observer cycles along a moving side."""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise
import json
import sys

import observer
from circuit import _cells
from components import _polygon, _turn
from endpoint import cross, intersects, point, sub


class Irregular(Exception):
    """The requested side loop needs a perturbation."""


def _closure(cell, p):
    if len(cell) == 2:
        return intersects(*cell, p, p)
    return all(_turn(a, b, p) >= 0 for a, b in pairwise(cell+cell[:1]))


def _component(ids, cells, n, s, t, p):
    i, j = n+int(s), n+int(t)
    candidates = {ids[i,j,k] for k, region in enumerate(cells)
                  if (i,j,k) in ids and _closure(region, p)}
    if len(candidates) != 1:
        raise ArithmeticError("inconsistent incidence at a regular contact")
    return candidates.pop()


def _at(poly, time):
    time %= len(poly)-1
    i = int(time)
    return tuple(a+(time-i)*(b-a) for a,b in zip(poly[i], poly[i+1]))


def _corners(poly, s, gap):
    a, b = _at(poly, s), _at(poly, s+gap)
    x, y = sub(b, a)
    return a, b, (b[0]-y, b[1]+x), (a[0]-y, a[1]+x)


def _crossings(poly, gap, index):
    n = len(poly)-1
    knots = sorted({F(i) for i in range(n+1)} | {(i-gap) % n for i in range(n)})
    for low, high in pairwise(knots):
        a, b = (_corners(poly, x, gap)[index] for x in (low, high))
        for j, (u, v) in enumerate(pairwise(poly)):
            if not intersects(a, b, u, v):
                continue
            delta, edge = sub(b, a), sub(v, u)
            det = cross(edge, delta)
            if not det:
                raise Irregular("overlap or stationary contact")
            r = cross(edge, sub(u, a))/det
            t = cross(delta, sub(u, a))/det
            if not (0 < r < 1 and 0 < t < 1):
                raise Irregular("contact at a vertex or a moving-side breakpoint")
            yield low+r*(high-low), j+t, 1 if det > 0 else -1


def _read(poly, gap, index, sign, cells, graphs, reference):
    n = len(poly)-1
    hits = []
    totals = Counter()
    inside = Counter()
    for s, t, entry in sorted(_crossings(poly, gap, index)):
        a, b, c, d = _corners(poly, s, gap)
        u, p, q, other = (s,b,c,d) if index == 2 else ((s+gap) % n,a,d,c)
        if q != _at(poly, t) or observer._twice(_at(poly, u), q, sign) != tuple(2*x for x in p):
            raise ArithmeticError("contact equation failed")
        if any(intersects(x, y, other, other) for x, y in pairwise(poly)):
            raise Irregular("square on this side loop")
        j = _component(graphs[sign], cells, n, u, t, p)
        totals[j] += entry
        k = None
        if observer._inside(poly, other):
            k = _component(graphs[-sign], cells, n, u, t, other)
            inside[j] += entry
        hits.append(dict(times=[s,t], component=j, entry=entry,
                         on_forward_arc=(t-s) % n < gap, opposite_component=k))
    cycle = observer._cycle(hits)
    rows = []
    for row in reference["components"]:
        j, degree = row["component"], row["degree"]
        if totals[j] != degree:
            raise ArithmeticError("boundary and observer degrees disagree")
        rows.append(dict(component=j, degree=degree, inside=inside[j],
                         outside=totals[j]-inside[j]))
    if cycle != reference["cycle"]:
        raise ArithmeticError("boundary and observer cycles disagree")
    return dict(sign=sign, crossings=hits, cycle=cycle, components=rows,
                inside_total=sum(inside.values()))


def _word(c, d):
    """Cancel inverse decorated letters, including at the cyclic join."""
    sequence = sorted((h["times"][0], corner, h) for corner, row in (("C", c), ("D", d))
                      for h in row["crossings"])
    stack = []
    for _, corner, h in sequence:
        key = corner, h["component"], h["opposite_component"], h["on_forward_arc"]
        if stack and stack[-1] == (key, -h["entry"]):
            stack.pop()
        else:
            stack.append((key, h["entry"]))
    while len(stack) > 1 and stack[0] == (stack[-1][0], -stack[-1][1]):
        stack = stack[1:-1]
    return [[*key, entry] for key, entry in stack]


def check(data):
    poly, _, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use counterclockwise vertex order")
    gap = point([data.get("gap"), 0])[0]
    if not 0 < gap < 1:
        raise ValueError("gap must be strictly between zero and one")
    result = dict(status="Proof draft", test="A68", lemma="L91", gap=gap)
    cells = _cells(poly)[True]
    graphs, references = {}, {}
    for sign in (1, -1):
        graph = observer._graph(poly, cells, sign)
        graphs[sign] = observer._components(graph, poly, cells, sign)[0]
        references[sign] = observer.check(dict(data, sign=sign))
    h = gap*(len(poly)-1)
    try:
        c = _read(poly, h, 2, 1, cells, graphs, references[1])
        d = _read(poly, h, 3, -1, cells, graphs, references[-1])
    except Irregular as exc:
        return dict(result, regular=False, reason=str(exc))
    if c["inside_total"] != -d["inside_total"]:
        raise ArithmeticError("winding disagreement")
    word = _word(c, d)
    if len(word) < 4*abs(c["inside_total"]):
        raise ArithmeticError("winding lower bound failed")
    return dict(result, regular=True, C=c, D=d, winding=c["inside_total"], word=word)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON path or - for standard input")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, default=str, indent=2))


if __name__ == "__main__":
    main()
