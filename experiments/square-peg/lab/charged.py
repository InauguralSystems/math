#!/usr/bin/env python3
"""Proof draft A79 / L102. Charged angular sheets for non-real multipliers."""
import argparse
from fractions import Fraction as F
from itertools import count, pairwise, product
import json
from math import lcm
import sys

from balance import _degrees, _mean, _route
from circuit import _cells, _feasible, _incidence, _weights
from components import _polygon, _turn
from endpoint import cross, direct_winding, intersects, point, sub
from itinerary import _at, _closure
from observer import _angle, _inside
from prism import _clip
from supportarc import _hull, _lines


DEFAULTS = [(F(1,2),-F(1,2)), (F(0),-F(1)), (F(0),F(1))]


def _images(poly, cells, image):
    """As in A67. Both time factors include open edges and vertices."""
    n = len(poly)-1
    parts = [(v,) for v in poly[:-1]] + list(pairwise(poly))
    up = [[j,n+j,n+(j-1)%n] for j in range(n)] + [[n+j] for j in range(n)]
    inside = _incidence(cells)
    graph = {}
    for i,j in product(range(2*n), repeat=2):
        values = [image(u,q) for u,q in product(parts[i],parts[j])]
        for k,cell in enumerate(cells):
            if _feasible(sub(v,p) for v in values for p in cell):
                graph[i,j,k] = []
    for key in graph:
        i,j,k = key
        for other in product(up[i], up[j], inside[k]):
            if other != key and other in graph:
                graph[key].append(other)
                graph[other].append(key)
    ids, groups = {}, []
    for root in graph:
        if root in ids:
            continue
        idx = len(groups)
        ids[root] = idx
        queue = [root]
        for v in queue:
            for w in graph[v]:
                if w not in ids:
                    ids[w] = idx
                    queue.append(w)
        groups.append(queue)
    return ids, groups


def _regular(poly, cells, center, image):
    lines = []
    for v,(a,b) in product(poly[:-1],pairwise(poly)):
        lines.extend(((image(v,a),image(v,b)),(image(a,v),image(b,v))))
    for k in count():
        t = F(0) if not k else F(1,2**k)
        z = center[0]+t,center[1]+t*t
        if any(x == z[0] for x,y in poly) or any(intersects(a,b,z,z) for a,b in lines):
            continue
        for h,cell in enumerate(cells):
            if len(cell) > 2 and all(_turn(a,b,z)>0 for a,b in pairwise(cell+cell[:1])):
                return z,h


def _roots(poly, image, ids, z, h):
    n = len(poly)-1
    for i,j in product(range(n), repeat=2):
        p = image(poly[i],poly[j])
        v = sub(image(poly[i+1],poly[j]),p)
        w = sub(image(poly[i],poly[j+1]),p)
        det = cross(v,w)
        if not det:
            continue
        s,t = F(cross(sub(z,p),w),det),F(cross(v,sub(z,p)),det)
        if 0 < s < 1 and 0 < t < 1:
            s,t = i+s,j+t
            if image(_at(poly,s),_at(poly,t)) != z:
                raise ArithmeticError("wrong root")
            yield dict(component=ids[n+i,n+j,h],times=[s,t],
                       sign=1 if det>0 else -1,k=_angle(poly,s,t,z))


def _sample(poly, cells, group, image):
    n = len(poly)-1
    i,j,k = next(v for v in group if min(v[:2]) >= n)
    vertices = list(product((i-n,i-n+1),(j-n,j-n+1),cells[k]))
    ws = _weights([sub(image(poly[a],poly[b]),p) for a,b,p in vertices])
    s,t,x,y = (sum(w*z for w,z in zip(ws,xs))
               for xs in zip(*((a,b,*p) for a,b,p in vertices)))
    u,q,p = _at(poly,s),_at(poly,t),(x,y)
    if image(u,q) != p or not _inside(poly,p):
        raise ArithmeticError("invalid component sample")

    def defect(base, other):
        start = next(h for h,c in enumerate(cells) if len(c)>2 and _closure(c,other))
        return direct_winding([other]+_route(cells,start,k)+[p],base)

    return dict(sample=[s,t],k=_angle(poly,s,t,p),a=defect(u,q),c=defect(q,u))


def _clock(intervals, n):
    """Connected open projection from open intervals and included singletons."""
    cuts = sorted({F(0), F(n), *(x for pair in intervals for x in pair)})

    def present(t):
        return any(a < t < b or a == b == t for a,b in intervals)

    # Endpoints of a maximal open arc are omitted, including a single puncture.
    gaps = [present((a+b)/2) for a,b in pairwise(cuts)]
    if not any(gaps):
        raise ArithmeticError("empty projection")
    starts,ends = [],[]
    for i,t in enumerate(cuts[:-1]):
        if present(t):
            if not gaps[i-1] or not gaps[i]:
                raise ArithmeticError("projection is not open")
        else:
            if gaps[i]:
                starts.append(t)
            if gaps[i-1]:
                ends.append(t)
    if not starts and not ends:
        return dict(full=True)
    if len(starts) != 1 or len(ends) != 1:
        raise ArithmeticError("disconnected projection")
    return dict(full=False,start=starts[0],end=ends[0])


def _projections(poly, cells, group, image, supports):
    """Project the closure of each feasible open edge product by clipping."""
    n = len(poly)-1
    intervals = [set(),set()]
    gaps = []
    for i,j,k in group:
        if i < n:
            intervals[0].add((F(i),F(i)))
        if j < n:
            intervals[1].add((F(j),F(j)))
        if min(i,j) < n:
            continue
        i,j = i-n,j-n
        square = [(F(i+x),F(j+y)) for x,y in ((0,0),(1,0),(1,1),(0,1))]
        p = image(poly[i],poly[j])
        d = sub(image(poly[i+1],poly[j]),p)
        e = sub(image(poly[i],poly[j+1]),p)
        for a,b,c in _lines(cells[k]):
            x,y,z = a*d[0]+b*d[1],a*e[0]+b*e[1],a*p[0]+b*p[1]+c
            square = _clip(square, lambda v: z+x*(v[0]-i)+y*(v[1]-j))
        if not square:
            raise ArithmeticError("lost feasible cell in clipping")
        # The open piece misses the diagonal, so one lift works on its closure.
        raw = [t-s for s,t in square]
        if min(raw) < 0 < max(raw):
            raise ArithmeticError("piece crossing the diagonal")
        shift = n if min(raw) < 0 else 0
        gaps.extend(x+shift for x in raw)
        for h,axis in enumerate(zip(*square)):
            intervals[h].add((min(axis),max(axis)))
    u,q = [dict(_clock(ranges,n),supported=any(v[h] in supports for v in group))
           for h,ranges in enumerate(intervals)]
    return u,q,[min(gaps),max(gaps)]


def _in_arc(arc, t, n, closure=False):
    if arc["full"]:
        return True
    x = (t-arc["start"]) % n
    length = (arc["end"]-arc["start"]) % n or n
    return x <= length if closure else 0 < x < length


def _missing(u, q, n, supports):
    cuts = sorted(set(range(n+1)) | {r[key] for r in (u,q) if not r["full"]
                                    for key in ("start","end")})
    for a,b in pairwise(cuts):
        for t in (F(a),F(a+b,2)):
            if int(t)+(0 if t%1 == 0 else n) not in supports:
                continue
            if (not _in_arc(u,t,n) and not _in_arc(q,t,n) and
                    not (_in_arc(u,t,n,True) and _in_arc(q,t,n,True))):
                return t
    return None


def _diameter2(poly, arc):
    n = len(poly)-1
    pts = [v for i,v in enumerate(poly[:-1]) if _in_arc(arc,i,n,True)]
    if not arc["full"]:
        pts.extend(_at(poly,arc[key]) for key in ("start","end"))
    return max((x-a)**2+(y-b)**2 for (x,y),(a,b) in product(pts, repeat=2))


def _verify(row, n, a, b, diameter2):
    k = row["k"]
    if k not in (0,1):
        raise ArithmeticError("nonzero degree outside sheets zero and one")
    lo,hi = row["gap_range"]
    if lo and hi != n:
        raise ArithmeticError("charged component misses both ends")
    if (row["a"] or row["c"]) and row["gap_range"][k] != k*n:
        raise ArithmeticError("missing end for nonzero endpoint defect")
    if row["missing_support"] is not None and row["gap_range"][1-k] == (1-k)*n:
        raise ArithmeticError("support fails to exclude opposite end")
    x = ((1-a)**2+b**2)*row["U"]["diameter_squared"]
    y = (a**2+b**2)*row["Q"]["diameter_squared"]
    if diameter2 > x+y and (diameter2-x-y)**2 > 4*x*y:
        raise ArithmeticError("projected arcs too small")


def _one(poly, cells, center, scale, multiplier, supports):
    a,b = multiplier
    den = lcm(a.denominator,b.denominator)
    ar,bi = int(a*den),int(b*den)
    poly = [(x*den,y*den) for x,y in poly]
    cells = [tuple((x*den,y*den) for x,y in c) for c in cells]
    center = tuple(v*den for v in center)

    def image(u,q):
        x,y = sub(q,u)
        return u[0]+(ar*x-bi*y)//den, u[1]+(bi*x+ar*y)//den

    # Integer vertices are multiples of den. Rational samples need true division.
    def exact(u,q):
        x,y = sub(q,u)
        return u[0]+a*x-b*y, u[1]+b*x+a*y

    ids,groups = _images(poly,cells,image)
    z,h = _regular(poly,cells,center,image)
    roots = list(_roots(poly,exact,ids,z,h))
    rows = []
    for j,group in enumerate(groups):
        row = _sample(poly,cells,group,exact)
        pu,pq,gaps = _projections(poly,cells,group,image,supports)
        if row["k"] != int(b < 0)+row["c"]-row["a"]:
            raise ArithmeticError("endpoint defect identity failed")
        if (row["a"] and pu["supported"]) or (row["c"] and pq["supported"]):
            raise ArithmeticError("nonzero angle defect at a supporting point")
        for arc in (pu,pq):
            arc["diameter_squared"] = F(_diameter2(poly,arc),(scale*den)**2)
        row.update(component=j,U=pu,Q=pq,gap_range=gaps,
                   missing_support=_missing(pu,pq,len(poly)-1,supports))
        rows.append(row)
    result = _degrees(rows,roots)
    diameter2 = F(_diameter2(poly,dict(full=True)),(scale*den)**2)
    for row in rows:
        if row["degree"]:
            _verify(row,len(poly)-1,a,b,diameter2)
    return dict(result,multiplier=multiplier,observer=[v/(scale*den) for v in z],
                adjusted=z!=center,off_sheet=[r["component"] for r in rows if r["k"] not in (0,1)])


def check(data):
    poly, scale, orientation = _polygon(data,None)
    if orientation == "cw":
        poly.reverse()
    factors = DEFAULTS if "multiplier" not in data else [point(data["multiplier"])]
    if any(not b for a,b in factors):
        raise ValueError("multiplier must be non-real")
    cells = _cells(poly)[True]
    f = lcm(*(x.denominator for c in cells for p in c for x in p))
    scale *= f
    poly = [(x*f,y*f) for x,y in poly]
    cells = [tuple((int(x*f),int(y*f)) for x,y in c) for c in cells]
    center = _mean(next(c for c in cells if len(c)>2))
    if "observer" in data:
        center = tuple(x*scale for x in point(data["observer"]))
        if not _inside(poly,center):
            raise ValueError("observer must be strictly inside")
    n = len(poly)-1
    supports = set()
    for a,b,c in _lines(_hull(poly)):
        incident = {i for i,(x,y) in enumerate(poly[:-1]) if not a*x+b*y+c}
        supports.update(incident)
        supports.update(n+i for i in incident if (i+1)%n in incident)
    return dict(status="Proof draft",test="A79",lemma="L102",orientation=orientation,
                period=n,tests=[_one(poly,cells,center,scale,m,supports) for m in factors])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="simple polygon JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin,parse_float=F)
        else:
            with open(args.input,encoding="utf-8") as f:
                data = json.load(f,parse_float=F)
        result = check(data)
    except (ValueError,OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(result,indent=2,default=str))


if __name__ == "__main__":
    main()
