#!/usr/bin/env python3
"""Check rational square certificates and independently search polygon edges.

Run python3 audit.py inputs.json witnesses.json --out audit.json --max-edges 64
Use --max-edges 0 to run the independent enumeration on every polygon.
Only standard Python 3 libraries are required. All validity checks are exact.
"""

import argparse
from fractions import Fraction as Q
from itertools import combinations
import json
import math
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def rat(x):
    require(type(x) in (str, int), 'A rational coordinate must be an integer or rational string')
    return Q(x)


def add(p,q):
    return p[0]+q[0],p[1]+q[1]


def sub(p,q):
    return p[0]-q[0],p[1]-q[1]


def left(p):
    return -p[1],p[0]


def cross(p,q):
    return p[0]*q[1]-p[1]*q[0]


def dot(p,q):
    return p[0]*q[0]+p[1]*q[1]


def norm2(p):
    return dot(p,p)


def polygon(case):
    scale=case['scale']
    require(type(scale)==int and scale>0,'Expected a single positive integer scale')
    xy=list(map(tuple,case['xy']))
    n=len(xy)
    require(n>=3 and len(set(xy))==n and all(len(p)==2 and all(type(x)==int for x in p) for p in xy),
            'Invalid or repeated polygon vertices')
    times=list(map(rat,case['times']))+[Q(1)]
    require(len(times)==n+1 and times[0]==0 and all(a<b for a,b in zip(times,times[1:])),
            'Expected strictly increasing knots beginning at zero and ending before one')
    # Simple polygon check. Adjacent edges can share just their endpoint.
    sides=[]
    for i,a in enumerate(xy):
        b=xy[(i+1)%n]
        ab=sub(b,a)
        ca=sub(a,xy[i-1])
        require(cross(ca,ab) or dot(ca,ab)>0,'Adjacent edges overlap')
        sides.append((a,b,ab,min(a[0],b[0]),max(a[0],b[0]),min(a[1],b[1]),max(a[1],b[1])))
    for i,(a,b,ab,x0,x1,y0,y1) in enumerate(sides):
        for j in range(i+2,n-(i==0)):
            c,d,cd,r,s,t,u=sides[j]
            if x1<r or x0>s or y1<t or y0>u:
                continue
            if (cross(ab,sub(c,a))*cross(ab,sub(d,a))<=0 and
                    cross(cd,sub(a,c))*cross(cd,sub(b,c))<=0):
                raise ValueError(f'Polygon edges {i} and {j} meet')
    return xy,times,scale,sides


def certificate(row,data):
    xy,times,scale,sides=data
    require(len(row)==4,'Expected four edge locations')
    loc=[]
    pts=[]
    ts=[]
    for i,t in row:
        t=rat(t)
        require(type(i)==int and 0<=i<len(xy) and 0<=t<1,'Edge index or parameter out of range')
        loc.append((i,t))
        a,_,ab=sides[i][:3]
        pts.append(add(a,(ab[0]*t,ab[1]*t)))
        ts.append(times[i]+t*(times[i+1]-times[i]))
    e=[sub(pts[(i+1)%4],pts[i]) for i in range(4)]
    r=norm2(e[0])
    require(r>0 and all(norm2(v)==r for v in e) and cross(e[0],e[1])>0,
            'Expected nonzero equal sides and counterclockwise orientation')
    require(all(norm2(sub(pts[i],pts[i+2]))==2*r for i in (0,1)),
            'Both squared diagonals must equal twice the squared side')
    require(len(set(ts))==4,'Distinct vertices must have distinct traversal times')
    delta=[abs(ts[i]-ts[i+2]) for i in (0,1)]
    sep=max(min(d,1-d) for d in delta)
    # The problem only requires all four corners on the curve. The polygon's
    # traversal may visit them in an order different from the square's.
    descents=sum(ts[i]>ts[(i+1)%4] for i in range(4))
    return tuple(sorted(loc)),(2*r/scale**2,sep,descents==2)


def intersects(base,dt,du,sides):
    # The moving corner is (base+dt*t+du*u)/2. Its range over the two closed
    # intervals is inside this axis-aligned box. No rounding and no tolerance.
    ax=base[0]+min(dt[0],0)+min(du[0],0)
    bx=ax+abs(dt[0])+abs(du[0])
    ay=base[1]+min(dt[1],0)+min(du[1],0)
    by=ay+abs(dt[1])+abs(du[1])
    for k,(a,_,e,x0,x1,y0,y1) in enumerate(sides):
        if 2*x0>bx or 2*x1<ax or 2*y0>by or 2*y1<ay:
            continue
        r=base[0]-2*a[0],base[1]-2*a[1]
        eq=cross(e,dt),cross(e,du),cross(e,r)
        if not min(0,eq[0])+min(0,eq[1])<=-eq[2]<=max(0,eq[0])+max(0,eq[1]):
            continue
        # Position on edge k is (a*t+b*u+c)/d.
        coord=dot(e,dt),dot(e,du),dot(e,r),2*norm2(e)
        yield k,eq,coord


def intersection(eq1,eq2):
    a,b,c=eq1
    r,s,v=eq2
    den=a*s-b*r
    if den==0:
        return None
    t,u=b*v-c*s,c*r-a*v
    return (t,u,den) if den>0 else (-t,-u,-den)


def singular_vertices(eq1,eq2,edges):
    # The feasible set is the intersection of two lines (possibly identities)
    # and four closed strips in t,u. It is bounded by the unit parameter box.
    # Every vertex is an intersection of two independent boundary lines.
    lines=[eq1,eq2]
    for a,b,c,d in edges:
        lines.extend([(a,b,c),(a,b,c-d)])
    vertices=set()
    for l,r in combinations(lines,2):
        pt=intersection(l,r)
        if pt is None:
            continue
        t,u,w=pt
        if any(a*t+b*u+c*w for a,b,c in (eq1,eq2)):
            continue
        if all(0<=a*t+b*u+c*w<=d*w for a,b,c,d in edges):
            vertices.add((Q(t,w),Q(u,w)))
    return vertices


def independent(data):
    # Every square has a pair of opposite corners p,q on edges i,j with i<=j.
    # Remaining corners are (p+q - R(q-p))/2 and (p+q + R(q-p))/2.
    # Solve their edge-line constraints first, independently of the witness list.
    xy,_,_,sides=data
    n=len(xy)
    found=set()
    candidates=singular=0
    for i,p in enumerate(xy):
        di=sides[i][2]
        for j in range(i,n):
            q=xy[j]
            dj=sides[j][2]
            mid=add(p,q)
            w=left(sub(q,p))
            near=list(intersects(sub(mid,w),add(di,left(di)),sub(dj,left(dj)),sides))
            if not near:
                continue
            far=list(intersects(add(mid,w),sub(di,left(di)),add(dj,left(dj)),sides))
            for k,eq1,s1 in near:
                for l,eq2,s2 in far:
                    # No line can carry three distinct corners of a square.
                    if (i==j and (i==k or i==l)) or (k==l and (k==i or k==j)):
                        continue
                    candidates+=1
                    sol=intersection(eq1,eq2)
                    if sol is not None:
                        t,u,w0=sol
                        if not (0<=t<=w0 and 0<=u<=w0):
                            continue
                        a,b,c,d=s1
                        h=a*t+b*u+c*w0
                        if h<0 or h>d*w0:
                            continue
                        a,b,c,f=s2
                        h2=a*t+b*u+c*w0
                        if h2<0 or h2>f*w0:
                            continue
                        coords=Q(t,w0),Q(h,d*w0),Q(u,w0),Q(h2,f*w0)
                    else:
                        singular+=1
                        vs=singular_vertices(eq1,eq2,[(1,0,0,1),(0,1,0,1),s1,s2])
                        if not vs:
                            continue
                        if len(vs)>1:
                            for t,u in vs:
                                if add(p,(di[0]*t,di[1]*t))!=add(q,(dj[0]*u,dj[1]*u)):
                                    raise ValueError(f'Continuous positive square family on edges {i,k,j,l}')
                            continue
                        t,u=next(iter(vs))
                        def at(e):
                            a,b,c,d=e
                            return (a*t+b*u+c)/d
                        coords=t,at(s1),u,at(s2)
                    # Canonicalize vertices after searching the closed intervals.
                    loc=tuple(sorted((r,parameter) if parameter<1 else ((r+1)%n,Q(0))
                                     for r,parameter in zip((i,k,j,l),coords)))
                    if len(set(loc))==4:
                        found.add(loc)
    return found,candidates,singular


def check(case,witnesses,max_edges):
    data=polygon(case)
    n=len(data[0])
    checked={}
    for row in witnesses:
        key,entry=certificate(row,data)
        require(key not in checked,'Repeated square (allowing cyclic shifts)')
        checked[key]=entry
    require(checked,'Expected at least one nondegenerate square')
    d=max(row[0] for row in checked.values())
    h=max(row[1] for row in checked.values())
    result=dict(id=case['id'],edges=n,count=len(checked),
                max_diag_squared=str(d), max_diag=math.sqrt(float(d)),
                max_traversal_exact=str(h),max_traversal=float(h),
                noncyclic_order_count=sum(row[2] for row in checked.values()),
                independently_enumerated=False)
    if max_edges==0 or n<=max_edges:
        other,tested,singular=independent(data)
        missing=other-checked.keys()
        extra=checked.keys()-other
        if missing or extra:
            raise ValueError(f'Enumeration mismatch: {len(missing)} missing, {len(extra)} extra. '
                             f'Examples {next(iter(missing),None)} {next(iter(extra),None)}')
        result.update(independently_enumerated=True,quadruples_tested=tested,singular_systems=singular)
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('inputs',type=Path)
    p.add_argument('witnesses',type=Path)
    p.add_argument('--out',type=Path)
    p.add_argument('--max-edges',type=int,default=64)
    opts=p.parse_args()
    cases=json.loads(opts.inputs.read_text())
    hits=json.loads(opts.witnesses.read_text())
    require(len(cases)==len(hits)>0 and set(hits)=={c['id'] for c in cases},
            'Case IDs must be unique, nonempty and match the witness keys')
    result=[]
    for case in cases:
        try:
            row=check(case,hits[case['id']],opts.max_edges)
        except Exception as exc:
            raise ValueError(f"Case {case['id']}: {exc}") from exc
        result.append(row)
    body=json.dumps(result,indent=2)+'\n'
    if opts.out:
        opts.out.write_text(body)
        print(f"Verified {sum(r['count'] for r in result)} squares on {len(result)} polygons. "
              f"Independent set equality on {sum(r['independently_enumerated'] for r in result)} polygons.")
    else:
        print(body,end='')


if __name__=='__main__':
    main()
