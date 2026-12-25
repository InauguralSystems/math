"""Exact observer check for regular integer polygons. No square search is used here."""
from itertools import product
if not __debug__: raise RuntimeError('Run with assertions enabled')

class Singular(Exception):
    pass
def add(x,y):return x[0]+y[0], x[1]+y[1]
def sub(x,y):return x[0]-y[0], x[1]-y[1]
def mul(a,x):return x[0]*a,x[1]*a
def dot(x,y):return x[0]*y[0]+x[1]*y[1]
def det(x,y):return x[0]*y[1]-x[1]*y[0]
def rot(x):return -x[1],x[0]
def ang(x,y):return dot(x,y)+det(x,y)
def signum(a):return int(a>0)-int(a<0)

def roots(a,b,c):
    # Return (sign evaluator, repeated root flag) for each real z.
    # The evaluator computes sign(x + y*z) with integer arithmetic.
    if a==0:
        if b==0:
            if not c:raise Singular('zero angular polynomial')
            return
        yield lambda x,y:signum(b)*signum(b*x-c*y),False
        return
    if a<0:a,b,c=-a,-b,-c
    d=b*b-4*a*c
    if d<0:return
    for k in ((1,-1) if d else (1,)):
        def test(x,y,k=k):
            r,t=2*a*x-b*y,k*y
            if not t or not d:return signum(r)
            if not r or t*r>0:return signum(t)
            return signum(r)*signum(r*r-d*t*t)
        yield test,(d==0)

def inside(poly,q,r,z,A0,A1):
    # Test P=(A0+A1*root)/q for membership. r is the array of edge vectors.
    flag=0
    for p,e in zip(poly,r):
        x,y=sub(A0,mul(q,p))
        s=z(det(e,(x,y)),det(e,A1))
        if not s and 0<=z(dot(e,(x,y)),dot(e,A1)) and z(dot(e,(x,y))-q*dot(e,e),dot(e,A1))<=0:
            raise Singular('point on boundary')
        yp=z(y,A1[1])
        yq=z(y-q*e[1],A1[1])
        if (yp>=0>yq and s>0) or (yq>=0>yp and s<0):flag^=1
    return flag

def visible(poly,r,z,A0,A1,q,skip):
    # Test whether the open segment O,P meets any other edge.
    for i,(p,e) in enumerate(zip(poly,r)):
        if i==skip:continue
        # P and O must straddle the line of the edge and vice versa.
        a=z(det(A0,p),det(A1,p))
        b=z(det(A0,add(p,e)),det(A1,add(p,e)))
        if a*b>0:continue
        c=det(e,p)
        if not c:
            if not a and not b:raise Singular('collinear visibility query')
            continue
        if signum(c)*z(det(e,A0)-q*c,det(e,A1))>0:return False
    return True

def observe(vertices,O):
    poly=[sub(v,O) for v in vertices]
    v=[sub(p,q) for p,q in zip(poly[1:]+poly[:1],poly)]
    where=inside(poly,1,v,lambda a,b:signum(a),(0,0),(0,0))
    hits=[]
    for i,(p,e) in enumerate(zip(poly,v)):
      for j,(h,g) in enumerate(zip(poly,v)):
        # Reject if angle equation impossible, using bilinear extrema.
        vs=[(a,d) for a in (p,add(p,e)) for d in (h,add(h,g))]
        vals=[ang(a,d) for a,d in vs]
        if min(vals)>0 or max(vals)<0 or max(det(a,d) for a,d in vs)<=0:continue
        # C=h+t*g + J*(p+s*e-h-t*g). Its edge membership fixes a line.
        base=add(h,rot(sub(p,h)))
        dx,dy=rot(e),sub(g,rot(g))
        for k,(l,w) in enumerate(zip(poly,v)):
            X,Y,Z=det(w,dx),det(w,dy),det(w,sub(l,base))
            if not min(0,X)+min(0,Y)<=Z<=max(0,X)+max(0,Y):continue
            if Y:
                q=abs(Y)
                s0,s1,t0,t1=0,q,Z*signum(Y),-X*signum(Y)
            elif X:
                q=abs(X)
                s0,s1,t0,t1=Z*signum(X),0,0,q
            else:
                raise Singular('rank deficient line')
            a0=add(mul(q,p),mul(s0,e));a1=mul(s1,e)
            d0=add(mul(q,h),mul(t0,g));d1=mul(t1,g)
            b0=add(a0,rot(sub(a0,d0)));b1=add(a1,rot(sub(a1,d1)))
            c0=add(d0,rot(sub(a0,d0)));c1=add(d1,rot(sub(a1,d1)))
            assert det(w,sub(c0,mul(q,l)))==det(w,c1)==0
            u0,u1,span=dot(w,sub(c0,mul(q,l))),dot(w,c1),q*dot(w,w)
            if u0+min(0,u1)>span or u0+max(0,u1)<0:continue
            for z,rep in roots(ang(a1,d1),ang(a0,d1)+ang(a1,d0),ang(a0,d0)):
                limits=(z(s0,s1),z(q-s0,-s1),z(t0,t1),z(q-t0,-t1),z(u0,u1),z(span-u0,-u1))
                if min(limits)<0:continue
                # At ang=0, det(A,D)>0 iff dot(A,D)<0.
                # Reduce the quadratic determinant exactly at the root.
                alpha=ang(a1,d1)
                m=det(a0,d0);n=det(a0,d1)+det(a1,d0);o=det(a1,d1)
                if alpha:
                    orient=signum(alpha)*z(alpha*m-o*ang(a0,d0),alpha*n-o*(ang(a0,d1)+ang(a1,d0)))
                else:
                    u=ang(a0,d1)+ang(a1,d0);v0=ang(a0,d0)
                    orient=signum(m*u*u-n*v0*u+o*v0*v0)
                if orient<=0:continue
                if not min(limits) or rep:raise Singular('endpoint or tangent')
                mark=inside(poly,q,v,z,b0,b1)
                near=visible(poly,v,z,a0,a1,q,i) and visible(poly,v,z,d0,d1,q,j)
                hits.append((i,j,k,mark,int(near)))
    W=sum(row[3] for row in hits)%2
    return where,W,hits
