#!/usr/bin/env python3
"""Proof draft A71 / L94. Side degrees and directed balance of strict diagonals."""
import argparse
from fractions import Fraction as F
from itertools import count, pairwise, product
from math import lcm
import json
import sys

import observer
from circuit import _cells, _feasible, _incidence, _weights
from components import _polygon, _turn
from endpoint import cross, direct_winding, dot, intersects, point, sub
from itinerary import _at as _position
from supportarc import _at, _lines, _solve


def _mean(cell):
    return tuple(F(sum(xs), len(cell)) for xs in zip(*cell))


def _side(u, d, sign):
    x, y = sub(u, d)
    return u[0]-sign*y, u[1]+sign*x


def _regular(poly, cells, center):
    """One observer regular for the diagonal and both side maps."""
    lines = []
    for v, (a,b), sign in product(poly[:-1], pairwise(poly), (1,-1)):
        lines.append((observer._twice(v,a,sign), observer._twice(v,b,sign)))
        for u, w in (((v,a),(v,b)), ((a,v),(b,v))):
            lines.append(tuple(tuple(2*x for x in _side(*pair, sign)) for pair in (u,w)))
    for k in count():
        t = F(0) if not k else F(1, 2**k)
        x, y = o = center[0]+t, center[1]+t*t
        z = 2*x, 2*y
        if any(a == x for a,_ in poly) or any(intersects(a,b,z,z) for a,b in lines):
            continue
        for h, cell in enumerate(cells):
            if len(cell) > 2 and all(_turn(a,b,o) > 0 for a,b in pairwise(cell+cell[:1])):
                return o, h


def _side_components(poly, cells, sign):
    """A67's open product cells, with the side projection replacing the diagonal."""
    n = len(poly)-1
    boundary = [(v,) for v in poly[:-1]] + list(pairwise(poly))
    up = [[i,n+i,n+(i-1)%n] for i in range(n)] + [[n+i] for i in range(n)]
    inside = _incidence(cells)
    graph = {}
    for i,j in product(range(2*n), repeat=2):
        image = [_side(u,d,sign) for u,d in product(boundary[i],boundary[j])]
        for k, cell in enumerate(cells):
            if _feasible(sub(z,p) for z in image for p in cell):
                graph[i,j,k] = []
    for key in graph:
        i,j,k = key
        for other in product(up[i], up[j], inside[k]):
            if other != key and other in graph:
                graph[key].append(other)
                graph[other].append(key)
    ids, rows = {}, []
    for root in graph:
        if root in ids:
            continue
        index = len(rows)
        ids[root] = index
        queue = [root]
        for v in queue:
            for w in graph[v]:
                if w not in ids:
                    ids[w] = index
                    queue.append(w)
        i,j,k = next(v for v in queue if min(v[:2]) >= n)
        vertices = list(product((i-n,i-n+1), (j-n,j-n+1), cells[k]))
        ws = _weights([sub(_side(poly[a],poly[b],sign),p) for a,b,p in vertices])
        s,t,x,y = (sum(w*z for w,z in zip(ws,xs))
                   for xs in zip(*((a,b,*p) for a,b,p in vertices)))
        rows.append(dict(component=index, k=observer._angle(poly,s,t,(x,y))))
    return ids, rows


def _side_roots(poly, sign, o, h, ids):
    n = len(poly)-1
    for i,j in product(range(n), repeat=2):
        a,b = poly[i],poly[j]
        p = _side(a,b,sign)
        d = sub(_side(poly[i+1],b,sign),p)
        e = sub(_side(a,poly[j+1],sign),p)
        det = cross(d,e)
        if not det:
            continue
        r = sub(o,p)
        s,t = F(cross(r,e),det), F(cross(d,r),det)
        if 0 < s < 1 and 0 < t < 1:
            x,y = sub(_position(poly,i+s),o)
            if sub(_position(poly,j+t),o) != (x+sign*y,y-sign*x):
                raise ArithmeticError("wrong side root")
            yield dict(component=ids[n+i,n+j,h], times=[i+s,j+t], sign=1 if det>0 else -1,
                       k=observer._angle(poly,i+s,j+t,o))


def _degrees(rows, roots):
    totals = {}
    for row in rows:
        hits = [r for r in roots if r["component"] == row["component"]]
        degree = sum(r["sign"] for r in hits)
        k = row["k"]
        if abs(degree) > 1 or any(r["k"] != k for r in hits):
            raise ArithmeticError("invalid component degree or angular index")
        row.update(degree=degree, hits=len(hits))
        totals[k] = totals.get(k,0) + degree
    charged = [r["component"] for r in rows if r["degree"]]
    cycle = observer._cycle(roots)
    if any(totals.values()) or sorted(cycle) != charged:
        raise ArithmeticError("unbalanced observer cycle")
    return dict(components=rows, roots=roots, cycle=cycle, all_zero=not charged)


def _constraints(cell, probes):
    """Pull strict cell conditions back to the two open edge parameters."""
    rows = []
    for i,(a,b,c) in enumerate(_lines(cell)):
        v,x,y = (a*s+b*t+2*c for s,t in probes)
        if len(cell) == 2 and i < 2:
            if v or x or y:
                return None  # seam preimage has empty interior
        else:
            rows.append((F(x-v), F(y-v), F(v)))
    return rows


def _strict_sample(poly, i, j, left, right):
    probes = [(poly[i+a],poly[j+b]) for a,b in ((0,0),(1,0),(0,1))]
    rows = [(F(1),0,0),(-F(1),0,1),(0,F(1),0),(0,-F(1),1)]
    for cell,sign in ((left,1),(right,-1)):
        cond = _constraints(cell, [observer._twice(u,q,sign) for u,q in probes])
        if cond is None:
            return None
        rows.extend(cond)
    z,_ = _solve(rows)
    if z is not None and all(_at(row,z) > 0 for row in rows):
        return i+z[0],j+z[1]
    return None


def _route(cells, start, end):
    """Connect two cell means inside the open polygon via its seam intervals."""
    neighbors = [[] for _ in cells]
    for i, row in enumerate(_incidence(cells)):
        for j in row[1:]:
            neighbors[i].append(j)
            neighbors[j].append(i)
    paths = {start:[start]}
    queue = [start]
    for v in queue:
        if v == end:
            return [_mean(cells[h]) for h in paths[v]]
        for w in neighbors[v]:
            if w not in paths:
                paths[w] = paths[v]+[w]
                queue.append(w)
    raise ArithmeticError("disconnected polygon interior")


def _edges(poly, cells, ids, rows):
    """One witness per directed edge. A witness needs b_U = 0."""
    n = len(poly)-1
    available = {}
    for i,j,h in ids:
        if min(i,j) >= n:
            available.setdefault((i-n,j-n), []).append(h)
    edges = {}
    for (i,j), left in available.items():
        for h,k in product(left, available.get((j,i), [])):
            a,b = ids[n+i,n+j,h], ids[n+j,n+i,k]
            if (a,b) in edges:
                continue
            times = _strict_sample(poly,i,j,cells[h],cells[k])
            if times is None:
                continue
            u,q = (_position(poly,t) for t in times)
            p,d = (tuple(F(x,2) for x in observer._twice(u,q,s)) for s in (1,-1))
            if not (observer._inside(poly,p) and observer._inside(poly,d)):
                raise ArithmeticError("invalid strict diagonal")
            path = [p]+_route(cells,h,k)+[d]
            bu,bq = direct_winding(path,u), direct_winding(path[::-1],q)
            if rows[a]["k"] + rows[b]["k"] != 2+bu+bq:
                raise ArithmeticError("angular identity failed")
            if not bu:
                edges[a,b] = dict(row=a, column=b, times=times, b_U=bu, b_Q=bq)
    return [edges[key] for key in sorted(edges)]


def _integer_solution(n, equations):
    """Maintain the full affine lattice of solutions after each equation."""
    x = [0]*n
    basis = [[int(i==j) for j in range(n)] for i in range(n)]

    def value(a,b):
        return sum(i*j for i,j in zip(a,b))

    for row,target in equations:
        delta = target-value(row,x)
        w = [value(row,col) for col in basis]
        if not any(w):
            if delta:
                return None
            continue
        for j in range(1,len(w)):
            while w[j]:
                q = w[0]//w[j]
                w[0],w[j] = w[j],w[0]-q*w[j]
                basis[0],basis[j] = basis[j],[a-q*b for a,b in zip(basis[0],basis[j])]
        if delta % w[0]:
            return None
        x = [a+(delta//w[0])*b for a,b in zip(x,basis.pop(0))]
    if any(value(row,x) != target for row,target in equations):
        raise ArithmeticError("matrix verification failed")
    return x


def _matrix(rows, edges):
    equations = []
    for j,row in enumerate(rows):
        for field,sign in (("row",1),("column",-1)):
            equations.append(([int(e[field]==j) for e in edges],sign*row["degree"]))
    levels = [rows[e["row"]]["k"]+rows[e["column"]]["k"] for e in edges]
    for level in sorted(set(levels)):
        equations.append(([int(h==level) for h in levels],0))
    return _integer_solution(len(edges), equations)


def check(data):
    poly, scale, orientation = _polygon(data, None)
    if orientation == "cw":
        poly.reverse()
    cells = _cells(poly)[True]
    factor = lcm(*(x.denominator for c in cells for z in c for x in z))
    poly = [(x*factor,y*factor) for x,y in poly]
    cells = [tuple((int(x*factor),int(y*factor)) for x,y in c) for c in cells]
    scale *= factor
    center = _mean(next(c for c in cells if len(c)>2))
    if "observer" in data:
        center = tuple(x*scale for x in point(data["observer"]))
        if not observer._inside(poly,center):
            raise ValueError("observer must be strictly interior")
    o,h = _regular(poly,cells,center)
    ids,rows = observer._components(observer._graph(poly,cells,1),poly,cells,1)
    diagonal = _degrees(rows,list(observer._roots(poly,1,o,h,ids)))
    sides = []
    for sign in (1,-1):
        labels,part = _side_components(poly,cells,sign)
        roots = list(_side_roots(poly,sign,o,h,labels))
        sides.append(dict(_degrees(part,roots),sign=sign))
    edges = _edges(poly,cells,ids,rows)
    solution = _matrix(rows,edges)
    zeros = [s["all_zero"] for s in sides]
    sectors = [i for i,u in enumerate(poly[:-1]) if all(
        dot(sub(a,u),sub(b,u)) >= 0 for a,b in product(poly[:-1], repeat=2))]
    reasons = []
    if diagonal["all_zero"]:
        reasons.append("all diagonal degrees vanish")
    if zeros[0] != zeros[1]:
        reasons.append("opposite side tests disagree")
    if any(zeros) and solution is None:
        reasons.append("side vanishing with incompatible matrix")
    if any(zeros) and sectors:
        reasons.append("side vanishing with a pointed sector")
    return dict(status="Proof draft",test="A71",lemma="L94",orientation=orientation,
                observer=[x/scale for x in o],adjusted=o!=center,diagonal=diagonal,
                sides=sides,sector_vertices=sectors,dual_agreement=zeros[0]==zeros[1],
                matrix_required=any(zeros),edges=edges,matrix=solution,
                compatible=solution is not None,certified=bool(reasons),reasons=reasons)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="simple polygon JSON, or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.input, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        report = check(data)
    except (ValueError,OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(report, default=str, indent=2))


if __name__ == "__main__":
    main()
