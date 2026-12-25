#!/usr/bin/env python3
"""Proof draft A72 / L95. Three gap tests in each strict diagonal component."""
import argparse
from collections import defaultdict
from fractions import Fraction as F
from itertools import pairwise, product
import json
import sys

from components import _polygon, _turn
from endpoint import cross, intersects, point, sub
from itinerary import _at, _crossings, Irregular
from observer import _inside, _twice
from strip import _triangles
from supportarc import _hull


def _mean(vertices):
    return tuple(sum(z)/len(vertices) for z in zip(*vertices))


def _join(a, b, t):
    return tuple(x+t*(y-x) for x,y in zip(a,b))


def _clip(vertices, evaluate):
    values = [evaluate(p) for p in vertices]
    kept = [p for p,v in zip(vertices,values) if v >= 0]
    for i,v in enumerate(values):
        w = values[i-1]
        if v*w < 0:
            kept.append(_join(vertices[i],vertices[i-1],v/(v-w)))
    return _hull(kept)


def _clip_to(vertices, hull, transform):
    for a,b in pairwise(hull+hull[:1]):
        vertices = _clip(vertices, lambda p: _turn(a,b,transform(p)))
        if not vertices:
            break
    return vertices


def _right(poly, pair, sign):
    u,q = (_at(poly,t) for t in pair)
    return tuple(x/2 for x in _twice(u,q,sign))


def _strict(poly, pair):
    return all(_inside(poly,_right(poly,pair,sign)) for sign in (1,-1))


def _pieces(poly):
    triangles = [[poly[i] for i in tri] for tri in _triangles(poly[:-1])]
    for i,j in product(range(len(poly)-1), repeat=2):
        square = [(F(i+x),F(j+y)) for x,y in ((0,0),(1,0),(1,1),(0,1))]
        pieces = {tuple(square)}
        for sign in (1,-1):
            pieces = {tuple(cut) for piece in pieces for tri in triangles
                      if len(cut := _clip_to(piece,tri,lambda p: _right(poly,p,sign))) >= 3}
        for v in sorted(pieces):
            if _strict(poly,_mean(v)):
                yield (i,j), v


def _components(poly):
    """Glue convex time polygons on the torus, only through strict points."""
    n = len(poly)-1
    by_cell = defaultdict(list)
    graph = []
    for cell, vertices in _pieces(poly):
        index = len(graph)
        graph.append([])
        for shift in product((-1,0,1),repeat=2):
            key = tuple((u+v) % n for u,v in zip(cell,shift))
            dx,dy = (u+v-w for u,v,w in zip(cell,shift,key))
            for other, hull in by_cell[key]:
                joint = _clip_to(vertices,hull,lambda p: (p[0]-dx,p[1]-dy))
                if joint and _strict(poly,_mean(joint)):
                    graph[other].append(index)
                    graph[index].append(other)
        by_cell[cell].append((index,vertices))
    labels, rows = {}, []
    for i in range(len(graph)):
        if i in labels:
            continue
        group = len(rows)
        queue = [i]
        labels[i] = group
        for j in queue:
            for k in graph[j]:
                if k not in labels:
                    labels[k] = group
                    queue.append(k)
        rows.append(dict(component=group, cells=len(queue)))
    lookup = {cell:[(labels[i],v) for i,v in parts] for cell,parts in by_cell.items()}
    for parts in lookup.values():
        for label,vertices in parts:
            flip = _locate(lookup,_mean(vertices)[::-1])
            if rows[label].setdefault("swap",flip) != flip:
                raise ArithmeticError("inconsistent transpose")
    return lookup, rows


def _locate(lookup, pair):
    labels = {j for j,v in lookup.get(tuple(map(int,pair)),[])
              if all(_turn(a,b,pair) >= 0 for a,b in pairwise(v+v[:1]))}
    if len(labels) != 1:
        raise ArithmeticError("ambiguous strict component at regular hit")
    return labels.pop()


def _diagonal(poly,h):
    n = len(poly)-1
    knots = sorted({F(i) for i in range(n+1)} | {(i-h) % n for i in range(n)})
    for lo,hi in pairwise(knots):
        a,b = (_right(poly,(s,s+h),1) for s in (lo,hi))
        for i,(u,v) in enumerate(pairwise(poly)):
            if not intersects(a,b,u,v):
                continue
            e,d = sub(v,u),sub(b,a)
            det = cross(e,d)
            if not det:
                raise Irregular("diagonal overlap or stationary hit")
            r,t = cross(e,sub(u,a))/det, cross(d,sub(u,a))/det
            if not (0 < r < 1 and 0 < t < 1):
                raise Irregular("diagonal hit at vertex or breakpoint")
            yield lo+(hi-lo)*r, i+t, 1 if det > 0 else -1


def _hits(poly,h,key,lookup):
    n = len(poly)-1
    if key == "y":
        hits = _diagonal(poly,h)
    else:
        hits = _crossings(poly,h,2 if key == "x" else 3)
    for s,t,entry in hits:
        b = (s+h) % n
        u,p,q = {"x": (s,b,t), "z": (t,s,b), "y": (s,t,b)}[key]
        if _right(poly,(u,q),1) != _at(poly,p):
            raise ArithmeticError("contact equation failed")
        other = _right(poly,(u,q),-1)
        if any(intersects(a,b,other,other) for a,b in pairwise(poly)):
            raise Irregular("square at the prescribed gap")
        if _inside(poly,other):
            label = _locate(lookup,(u,q))
            order = "UPQ" if (p-u) % n < (q-u) % n else "UQP"
            yield dict(gap=key, times=[u,p,q], order=order, entry=entry, component=label)


def check(data):
    path, _, orientation = _polygon(data, None)
    if orientation != "ccw":
        raise ValueError("use a counterclockwise polygon")
    gap = point([data.get("gap","1/2"),0])[0]
    if not 0 < gap < 1:
        raise ValueError("gap must be strictly between zero and one")
    poly = [(F(x),F(y)) for x,y in path]
    h = (len(poly)-1)*gap
    lookup, rows = _components(poly)
    fixed = [r["component"] for r in rows if r["swap"] == r["component"]]
    report = dict(status="Proof draft", test="A72", lemma="L95", gap=gap,
                  components=rows, fixed=fixed)
    try:
        hits = [v for key in "xzy" for v in _hits(poly,h,key,lookup)]
        opposite = list(_hits(poly,len(poly)-1-h,"y",lookup))
    except Irregular as e:
        return dict(report, regular=False, reason=str(e))
    failed = []
    for row in rows:
        i = row["component"]
        selected = [v for v in hits if v["component"] == i]
        for order in ("UPQ","UQP"):
            sums = {key:sum(v["entry"] for v in selected
                            if v["gap"] == key and v["order"] == order) for key in "xzy"}
            if sum(sums.values()):
                failed.append([i,order])
            row[order] = sums
        row.update({k:row["UPQ"][k]+row["UQP"][k] for k in "xzy"})
        if row["y"] + sum(v["entry"] for v in opposite if v["component"] == row["swap"]):
            raise ArithmeticError("complementary diagonal counts disagree")
    w = sum(row["x"] for row in rows)
    if w != -sum(row["z"] for row in rows):
        raise ArithmeticError("side winding disagreement")
    return dict(report, regular=True, hits=hits, winding=w, unbalanced=failed,
                complementary_diagonal_hits=opposite)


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
