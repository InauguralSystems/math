#!/usr/bin/env python3
"""Proof draft A67 / L90. Component degrees of right vertices over the interior."""
import argparse
from fractions import Fraction as F
from itertools import count, pairwise, product
import json
from math import lcm
import sys

from circuit import _cells, _incidence, _feasible, _circuits, _weights
from components import _polygon, _turn
from endpoint import cross, direct_winding, dot, intersects, point, sub


def _twice(u, q, sign):
    a, b = sub(u, q)
    return u[0]+q[0]-sign*b, u[1]+q[1]+sign*a


def _graph(poly, cells, sign):
    """Relative-open products of two boundary cells and one interior cell."""
    n = len(poly)-1
    boundary = [(p,) for p in poly[:-1]] + list(pairwise(poly))
    up = [[i, n+i, n+(i-1) % n] for i in range(n)] + [[i+n] for i in range(n)]
    inside = _incidence(cells)
    graph = {}
    for i, j in product(range(2*n), repeat=2):
        values = [_twice(u, q, sign) for u, q in product(boundary[i], boundary[j])]
        for k, region in enumerate(cells):
            if _feasible((x-2*a, y-2*b) for x, y in values for a, b in region):
                graph[i, j, k] = []
    for key, neighbors in graph.items():
        i, j, k = key
        for other in product(up[i], up[j], inside[k]):
            if other != key and other in graph:
                shift = -int(i == 0 and other[0] == 2*n-1)
                neighbors.append((other, shift))
                graph[other].append((key, -shift))
    return graph


def _components(graph, poly, cells, sign):
    ids, rows = {}, []
    for root in graph:
        if root in ids:
            continue
        index = len(rows)
        nodes = [root]
        ids[root] = index
        for a in nodes:
            for b, _ in graph[a]:
                if b not in ids:
                    ids[b] = index
                    nodes.append(b)
        _, winding, _ = _circuits({k: graph[k] for k in nodes})
        sample = next(a for a in nodes if min(a[:2]) >= len(poly)-1)
        rows.append(dict(component=index, cells=len(nodes), winding_gcd=winding,
                         k=_sample_angle(poly, cells, sample, sign)))
    return ids, rows


def _inside(poly, o):
    return (not any(intersects(a, b, o, o) for a, b in pairwise(poly))
            and bool(direct_winding(poly[:-1], o)))


def _regular(poly, sign, cells, center, skip=None):
    """Avoid seams and all images of vertex-edge products."""
    lines = []
    for u, (a, b), s in product(poly[:-1], pairwise(poly), (sign, -sign)):
        lines.append((_twice(u, a, s), _twice(u, b, s)))
    for k in count():
        t = F(0) if not k else F(1, 2**k)
        x, y = o = center[0]+t, center[1]+t*t
        if o == skip or any(a == x for a, _ in poly):
            continue
        if any(intersects(a, b, (2*x, 2*y), (2*x, 2*y)) for a, b in lines):
            continue
        for i, cell in enumerate(cells):
            if len(cell) > 2 and all(_turn(a, b, o) > 0
                                     for a, b in pairwise(cell+cell[:1])):
                return o, i


def _angle(poly, s, t, o):
    n = len(poly)-1

    def at(r):
        i = int(r)
        return tuple(x+(r-i)*(y-x) for x, y in zip(poly[i], poly[i+1]))

    end = int(t) + n*int(t < s)
    arc = [at(s)]+[poly[m % n] for m in range(int(s)+1, end+1)]+[at(t)]
    return direct_winding(arc, o)


def _sample_angle(poly, cells, key, sign):
    """Obtain the angular sheet even when both observers miss the component."""
    n = len(poly)-1
    i, j, k = key
    vertices = list(product((i-n, i-n+1), (j-n, j-n+1), cells[k]))
    weights = _weights([sub(_twice(poly[a], poly[b], sign), (2*x, 2*y))
                        for a, b, (x, y) in vertices])
    s, t, x, y = (sum(w*z for w, z in zip(weights, column))
                  for column in zip(*((a, b, *p) for a, b, p in vertices)))
    if not _inside(poly, (x, y)):
        raise ArithmeticError("invalid component sample")
    return _angle(poly, s, t, (x, y))


def _roots(poly, sign, o, cell, ids):
    n = len(poly)-1
    for i, j in product(range(n), repeat=2):
        a, b = poly[i], poly[j]
        v = _twice(a, b, sign)
        d = sub(_twice(poly[i+1], b, sign), v)
        e = sub(_twice(a, poly[j+1], sign), v)
        det = cross(d, e)
        if not det:
            continue  # rank-one images are covered by edge images
        w = sub((2*o[0], 2*o[1]), v)
        s, t = F(cross(w, e), det), F(cross(d, w), det)
        if not (0 < s < 1 and 0 < t < 1):
            continue
        u = tuple(x+s*(y-x) for x, y in zip(a, poly[i+1]))
        q = tuple(x+t*(y-x) for x, y in zip(b, poly[j+1]))
        dx, dy = sub(u, o)
        if (sub(q, o) != (sign*dy, -sign*dx) or
                det != -2*sign*dot(sub(poly[i+1], a), sub(poly[j+1], b))):
            raise ArithmeticError("quarter-turn check failed")
        yield dict(component=ids[n+i, n+j, cell], times=[i+s, j+t],
                   sign=1 if det > 0 else -1, k=_angle(poly, i+s, j+t, o))


def _cycle(roots):
    """Cancel reverse crossings in the graph of complementary regions."""
    stack = []
    for hit in sorted(roots, key=lambda r: r["times"][0]):
        j = hit["component"]
        if stack and stack[-1] == j:
            stack.pop()
        else:
            stack.append(j)
    while len(stack) > 1 and stack[0] == stack[-1]:
        stack = stack[1:-1]
    if stack:
        i = stack.index(min(stack))
        stack = stack[i:] + stack[:i]
    return stack


def check(data):
    poly, scale, orientation = _polygon(data, None)
    sign = data.get("sign", 1)
    if type(sign) is not int or sign not in (-1, 1):
        raise ValueError("sign must be 1 or -1")
    cells = _cells(poly)[True]
    factor = lcm(*(u.denominator for region in cells for p in region for u in p))
    poly = [(x*factor, y*factor) for x, y in poly]
    scale *= factor
    cells = [tuple((int(x*factor), int(y*factor)) for x, y in h) for h in cells]
    trapezoid = next(c for c in cells if len(c) > 2)
    center = tuple(F(sum(xs), len(xs)) for xs in zip(*trapezoid))
    if "observer" in data:
        center = tuple(x*scale for x in point(data["observer"]))
        if not _inside(poly, center):
            raise ValueError("observer must be strictly inside")
    ids, rows = _components(_graph(poly, cells, sign), poly, cells, sign)
    o, k = _regular(poly, sign, cells, center)
    other, h = _regular(poly, sign, cells, o, skip=o)
    roots = list(_roots(poly, sign, o, k, ids))
    control = list(_roots(poly, sign, other, h, ids))
    balance = {}
    for row in rows:
        j = row["component"]
        hits = [r for r in roots if r["component"] == j]
        extra = [r for r in control if r["component"] == j]
        degree = sum(r["sign"] for r in hits)
        labels = {r["k"] for r in hits+extra}
        if abs(degree) > 1 or degree != sum(r["sign"] for r in extra) or labels - {row["k"]}:
            raise ArithmeticError("inconsistent component degree or angle")
        angle = row["k"]
        balance[angle] = balance.get(angle, 0) + degree
        row.update(degree=degree, hits=len(hits), control_hits=len(extra))
    charged = [row["component"] for row in rows if row["degree"]]
    if any(balance.values()) or (charged and any(row["winding_gcd"] for row in rows)):
        raise ArithmeticError("component balance failed")
    cycle = _cycle(roots)
    if (_cycle(control) != cycle or sorted(cycle) != charged or
            any(rows[i]["degree"] == rows[j]["degree"] for i, j in pairwise(cycle+cycle[:1]))):
        raise ArithmeticError("inconsistent cycle of complementary regions")
    return dict(status="Proof draft", test="A67", lemma="L90", sign=sign,
                orientation=orientation, observer=[x/scale for x in o],
                adjusted=o != center, control_observer=[x/scale for x in other],
                roots=roots, control_roots=control, components=rows,
                charged_components=charged, cycle=cycle, certified=not charged)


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
