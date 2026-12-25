"""Exploratory grouping of endpoints of square families on polygonal spirals."""
from fractions import Fraction as Q
from itertools import combinations
import numpy as np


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
                        def at(e,t,u):
                            a,b,c,d=e
                            return (a*t+b*u+c)/d
                        face=[]
                        for t,u in vs:
                            coords=t,at(s1,t,u),u,at(s2,t,u)
                            loc=tuple(sorted((r,t0) if t0<1 else ((r+1)%n,Q(0)) for r,t0 in zip((i,k,j,l),coords)))
                            if len(set(loc))==4: face.append(loc)
                        if face:found.add(tuple(sorted(face)))
                        continue
                    # Canonicalize vertices after searching the closed intervals.
                    loc=tuple(sorted((r,parameter) if parameter<1 else ((r+1)%n,Q(0))
                                     for r,parameter in zip((i,k,j,l),coords)))
                    if len(set(loc))==4:
                        found.add((loc,))
    return found,candidates,singular



def get(ctr=[1+1j],N=10,piece=[1],q=.5-.5j,phi=1j):
  arm=[a*q**j for j in range(N) for a in piece]+[q**N]
  xy=[0]+arm[::-1]+ctr+[a*phi for a in arm]
  sc=2**(N+20)
  n=len(xy)
  return polygon({'xy':[(round(a.real*sc),round(a.imag*sc)) for a in xy],'scale':sc,'times':[str(Q(j,n)) for j in range(n)]})
def coord(loc,data):
 x,_,sc,edges=data
 return [complex(*x[r])/sc+complex(*edges[r][2])*float(t)/sc for r,t in loc]
def inspect(data,show=True,minr=.7):
 x,_,sc,edges=data
 faces,_,_=independent(data)
 cluster=[]
 for f in faces:
  this=set(f)
  for c in cluster[:]:
   if c.intersection(this):
    this.update(c)
    cluster.remove(c)
  cluster.append(this)
 out=[]
 for c in cluster:
  z=[coord(l,data) for l in c]
  maxr=max(max(map(abs,row)) for row in z)
  if maxr<minr: continue
  out.append(c)
  if show:
   print('Group',len(c),'radius',maxr, 'dist-origin %.4g'%min(min(map(abs,row)) for row in z))
   for l in sorted(c)[:5]:
    print(np.round(coord(l,data),4),np.round([float(r+t) for r,t in l],3))
 return out
if __name__=='__main__': 
 for a in [1,.75,1.25]:
  print('a',a)
  inspect(get([a*(1+1j)]))
