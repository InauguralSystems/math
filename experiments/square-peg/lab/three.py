#!/usr/bin/env python3
"""Proof draft A86 / L109. Three prescribed arcs on a simple polygon."""
import argparse
from fractions import Fraction as F
from itertools import combinations, permutations, product
import json
import sys

from components import _polygon, _turn
from directional import distance2, hull
from endpoint import dot, sub
from itinerary import _at
from search import _cube_vertices, _reduce


def _sector(poly, i):
    candidates = [sub(v,poly[i]) for j,v in enumerate(poly[:-1]) if j!=i]
    low = min(dot(u,v) for u,v in combinations(candidates,2))
    return "acute" if low>0 else "right" if not low else "fails"


def _bound(poly, m):
    """Squared minimum chord length for circular separation at least m."""
    n = len(poly)-1
    values = []
    for i,j in combinations(range(n),2):
        # The gap cuts have integer intercepts, so all corners are integral.
        points = [sub(poly[v],poly[u]) for u,v in product((i,i+1),(j,j+1))
                  if m <= v-u <= n-m]
        if points:
            values.append(distance2(hull(points)))
    return min(values)


def _residual(a,b,c,d):
    x,y = sub(b,a)
    return d[0]-a[0]+y,d[1]-a[1]-x,c[0]-b[0]+y,c[1]-b[1]-x


PERMS = [(p,(-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2)))
         for p in permutations(range(4))]


def _det(cols):
    a,b,c,d = cols
    return sum(sign*a[i]*b[j]*c[k]*d[l] for (i,j,k,l),sign in PERMS)


def _regular_count(cols, z):
    """Sign after perturbing the target by (e,e^2,e^3,e^4), e positive tiny."""
    det = _det(cols)
    if not det:
        return 0
    for i,x in enumerate(z):
        if x==0 or x==1:
            for k in range(4):
                basis = tuple(int(k==j) for j in range(4))
                v = _det(cols[:i]+[basis]+cols[i+1:])
                if v:
                    if (v*det>0) != (x==0):
                        return 0
                    break
    return 1 if det>0 else -1


def _zeros(poly, indices):
    n = len(poly)-1
    starts = [poly[i%n] for i in indices]
    base = _residual(*starts)
    cols = []
    for j,i in enumerate(indices):
        next_pts = starts[:j]+[poly[i%n+1]]+starts[j+1:]
        cols.append(tuple(x-y for x,y in zip(_residual(*next_pts),base)))
    if any(v+sum(min(0,x) for x in row)>0 or v+sum(max(0,x) for x in row)<0
           for v,row in zip(base,zip(*cols))):
        return [],0
    reduced,pivots = _reduce([list(row)+[-v] for row,v in zip(zip(*cols),base)])
    if reduced is None:
        return [],0
    local = sorted(set(_cube_vertices(reduced,len(pivots))))
    if not local:
        return [],0
    clocks = [tuple(i+x for i,x in zip(indices,ts)) for ts in local]
    if all(s>t for s,t,_,_ in clocks):
        return [],0
    if not all(s<t<v<w<s+n for s,t,v,w in clocks):
        raise ArithmeticError("unexpected collision in an assignment")
    return clocks,_regular_count(cols,local[0])


def _assignment(poly, raw, marks, index, bound):
    n = len(poly)-1
    a,b,c,d = (marks[j%3]+n*(j//3) for j in range(index,index+4))
    def interior(ts):
        s,t,v,w = ts
        return a<s<t<b<v<c<w<d
    sample = None
    positive = negative = solutions = varying = 0
    boundary = False
    for i in range(a,b):
        for j,k,l in product(range(i,b),range(b,c),range(c,d)):
            clocks,sign = _zeros(poly,(i,j,k,l))
            if not clocks:
                continue
            solutions += 1
            varying += int(len(clocks)>1)
            positive += int(sign>0)
            negative += int(sign<0)
            boundary |= any(not interior(z) for z in clocks)
            center = tuple(sum(xs)/len(xs) for xs in zip(*clocks))
            if sample is None or (interior(center) and not interior(sample)):
                sample = center
    if sample is None:
        raise ArithmeticError("missing closed assignment")
    degree = None if boundary else positive-negative
    if degree is not None and degree!=-1:
        raise ArithmeticError("signed degree differs from -1")
    ts = [s%n for s in sample]
    pts = [_at(raw,s) for s in ts]
    v = sub(pts[1],pts[0])
    side2 = dot(v,v)
    if any(_residual(*pts)) or _turn(*pts[:3])<=0 or side2<bound:
        raise ArithmeticError("witness verification failed")
    row = dict(doubled=[a%n,b%n],cells=solutions,varying_cells=varying,
               boundary_zero=boundary,degree=degree,open_witness=interior(sample),
               times=ts,points=pts,side_squared=side2)
    if not boundary:
        row.update(positive=positive,negative=negative)
    return row


def check(data):
    poly,scale,orientation = _polygon(data,None)
    n = len(poly)-1
    if orientation=="cw":
        poly.reverse()
    raw = [(F(x,scale),F(y,scale)) for x,y in poly]
    if "marks" in data:
        indices = data["marks"]
        if (not isinstance(indices,list) or len(indices)!=3 or
                any(type(i) is not int or not 0<=i<n for i in indices) or len(set(indices))!=3):
            raise ValueError("marks must be three distinct vertex indices in range")
        candidates = sorted(i if orientation=="ccw" else -i%n for i in indices)
    else:
        candidates = list(range(n))
    sectors = {i:_sector(poly,i) for i in candidates}
    good = [i for i in candidates if sectors[i]!="fails"]
    results = []
    for marks in combinations(good,3):
        gap = min((marks[(i+1)%3]-marks[i])%n for i in range(3))
        bound = _bound(raw,gap)/2
        rows = [_assignment(poly,raw,marks,j,bound) for j in range(3)]
        strict = all(sectors[i]=="acute" for i in marks)
        if strict and any(r["boundary_zero"] for r in rows):
            raise ArithmeticError("a square meets a strict mark")
        distinct = len({tuple(sorted(r["times"])) for r in rows})
        results.append(dict(marks=marks,strict=strict,minimum_gap=gap,
                            side_squared_bound=bound,assignments=rows,
                            distinct_witnesses=distinct))
    return dict(status="Proof draft",test="A86",lemma="L109",orientation=orientation,
                period=n,sectors=[dict(vertex=i,sector=s) for i,s in sectors.items()],
                applicable=bool(results),triples=results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input=="-":
            data = json.load(sys.stdin,parse_float=F)
        else:
            with open(args.input,encoding="utf-8") as stream:
                data = json.load(stream,parse_float=F)
        report = check(data)
    except (ValueError,OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(report,default=str,indent=2))


if __name__ == "__main__":
    main()
