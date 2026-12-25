#!/usr/bin/env python3
"""Proof draft A83 / L106. Test the two endpoint projections of one charge."""
import argparse
from fractions import Fraction as F
from itertools import pairwise, product
import json
import sys

from balance import _route
from charged import _diameter2, _in_arc, check as observer_report
from circuit import _cells
from components import _polygon
from endpoint import cross, direct_winding, sub
from itinerary import _at, _closure
from localize import _pockets
from observer import _inside
from supportarc import _hull


# Ordered B,X,V. V is supported at the finite probes.
CASES = (("T+", "UQP"), ("B+", "PUQ"), ("B-", "PQU"))


def _large(d2, total2):
    """Strict comparison d > (sqrt(2)-1)*D using squared inputs."""
    return 3*total2 < d2 or (3*total2-d2)**2 < 8*total2**2


def _size(a2, b2, total2, diagonal):
    if not _large(max(a2,b2),total2):
        return False
    x,y = (F(a2,2),F(b2,2)) if diagonal else (2*a2,b2)
    return total2 <= x+y or (total2-x-y)**2 <= 4*x*y


def _image(b, x, factor):
    dx,dy = sub(x,b)
    a,c = factor
    return b[0]+a*dx-c*dy, b[1]+a*dy+c*dx


def _fourth(v, b, x, diagonal):
    if diagonal:
        return b[0]+x[0]-v[0], b[1]+x[1]-v[1]
    return v[0]+x[0]-b[0], v[1]+x[1]-b[1]


def _hits(poly, i, j, v, factor):
    """Solutions on two closed edges. Split a solution interval by R contacts."""
    b,x = poly[i],poly[j]
    p = _image(b,x,factor)
    d = sub(_image(poly[i+1],x,factor),p)
    e = sub(_image(b,poly[j+1],factor),p)
    z = sub(v,p)
    det = cross(d,e)
    if det:
        u,w = F(cross(z,e),det), F(cross(d,z),det)
        if 0 <= u <= 1 and 0 <= w <= 1:
            yield i+u,j+w
        return
    if cross(z,e):
        return
    # t = c + k*s in the two local edge coordinates
    h = 0 if e[0] else 1
    c,k = F(z[h],e[h]),-F(d[h],e[h])
    lo,hi = sorted((-c/k,(1-c)/k))
    lo,hi = max(F(0),lo),min(F(1),hi)
    if lo > hi:
        return

    def fourth(s):
        return _fourth(v,_at(poly,i+s),_at(poly,j+c+k*s),factor[0]!=0)

    a = fourth(lo)
    delta = sub(fourth(hi),a)
    cuts = {lo,hi}
    for y,y2 in pairwise(poly):
        edge = sub(y2,y)
        slope = cross(edge,delta)
        if slope:
            t = F(cross(edge,sub(y,a)),slope)
            if 0 < t < 1:
                cuts.add(lo+t*(hi-lo))
        elif not cross(edge,sub(a,y)):
            for r in (y,y2):
                for j0 in (0,1):
                    if delta[j0]:
                        t = F(r[j0]-a[j0],delta[j0])
                        if 0 < t < 1:
                            cuts.add(lo+t*(hi-lo))
    for s in sorted(cuts | {(l+r)/2 for l,r in pairwise(sorted(cuts))}):
        yield i+s,j+c+k*s


def _bad(cells, base, v, other, r):
    def containing(point):
        return next(i for i,c in enumerate(cells) if len(c)>2 and _closure(c,point))
    end = containing(r)
    return any(direct_winding([z]+_route(cells,containing(z),end)+[r],base)
               for z in (v,other))


def _probe(poly, cells, first, second, factor, vertex):
    n = len(poly)-1
    v = poly[vertex]
    if (vertex in (first["start"],first["end"]) and
            vertex in (second["start"],second["end"])):
        return dict(vertex=vertex,allowed=True,collapse=True)
    def edges(arc):
        return [(arc["start"]+j)%n for j in range((arc["end"]-arc["start"])%n)]
    exists = inside = False
    for i,j in product(edges(first),edges(second)):
        for s,t in _hits(poly,i,j,v,factor):
            if not _in_arc(first,s,n) or not _in_arc(second,t,n):
                continue
            b,x = _at(poly,s),_at(poly,t)
            if _image(b,x,factor)!=v:
                raise ArithmeticError("bad support equation")
            exists = True
            r = _fourth(v,b,x,factor[0]!=0)
            if not _inside(poly,r):
                continue
            inside = True
            if _bad(cells,b,v,x,r) and _bad(cells,x,v,b,r):
                return dict(vertex=vertex,allowed=True,collapse=False,times=[s%n,t%n],R=r)
    reason = ("one endpoint good" if inside else
              "fourth corner not interior" if exists else "no triangle")
    return dict(vertex=vertex,allowed=False,reason=reason)


def check(data):
    poly,scale,orientation = _polygon(data,None)
    if "multiplier" in data:
        raise ValueError("the three multipliers are fixed")
    if orientation == "cw":
        poly.reverse()
    poly = [(F(x,scale),F(y,scale)) for x,y in poly]
    n = len(poly)-1
    tests = observer_report(data)["tests"]
    cells = _cells(poly)[True]
    probes = sorted(poly.index(p) for p in _hull(poly[:-1]))
    total2 = _diameter2(poly,dict(full=True))
    arcs = []
    for a,b in _pockets(poly):
        arc = dict(full=False,start=a,end=b)
        d2 = _diameter2(poly,arc)
        arcs.append(dict(arc,diameter_squared=d2,large=_large(d2,total2)))
    rows = []
    for (name,order),test in zip(CASES,tests):
        charged = [r for r in test["components"] if r["degree"]]
        for i,j in product(range(len(arcs)),repeat=2):
            first,second = arcs[i],arcs[j]
            if i!=j and first["end"]!=second["start"] and first["start"]!=second["end"]:
                continue
            def labels(arc,key,index):
                return {r["component"] for r in charged if not r[key]["supported"] and
                        _in_arc(arc,r["sample"][index],n)}
            left,right = labels(first,"U",0),labels(second,"Q",1)
            common = sorted(left & right)
            if i!=j:
                k = int(first["start"]==second["end"])
                if any(test["components"][a]["k"]!=k for a in common):
                    raise ArithmeticError("incorrect end at a shared support")
            size = _size(first["diameter_squared"],second["diameter_squared"],total2,name=="T+")
            checks = []
            if size and common:
                checks = [_probe(poly,cells,first,second,test["multiplier"],s) for s in probes]
            possible = bool(checks) and all(x["allowed"] for x in checks)
            rows.append(dict(observer=name,BXV=order,arcs=[i,j],first=sorted(left),
                             second=sorted(right),common=common,size_possible=size,
                             probes=checks,possible=possible))
    return dict(status="Proof draft",test="A83",lemma="L106",orientation=orientation,
                diameter_squared=total2,arcs=arcs,support_vertices=probes,cases=rows,
                two_bad_excluded=not any(r["possible"] for r in rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="simple polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin,parse_float=F)
        else:
            with open(args.input,encoding="utf-8") as stream:
                data = json.load(stream,parse_float=F)
        r = check(data)
    except (OSError,ValueError) as error:
        parser.error(str(error))
    print(json.dumps(r,default=str,indent=2))


if __name__ == "__main__":
    main()
