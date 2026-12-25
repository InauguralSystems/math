"""Recompute the feasible vertices using all pairs of boundary lines.
This independently checks clipping and polygon decomposition, sharing the
input vertices, observer rectangle and the basic vector operations."""
import csv
from Envelope_Check import V,F,R,product,add,sub,J
from itertools import combinations

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def planes(p,j,e):
    def line(y,u,w):
        # Wedge j has two upper support lines explicitly through model vertices.
        d=sub(w,u)
        return det(d,sub(y,u))+4*e*(abs(d[0])+abs(d[1]))
    i=5-j*2
    return [line(p,V[k],V[(k+1)%7]) for k in (0,1,6,i-1,i)]
def tup(n,m,e):
    def vals(x,y):
        p,q=at(n,x),at(m,y)
        u=J(sub(q,p))
        return (p,q,add(p,u),add(q,u))
    return vals
def at(n,s):
    return tuple((1-s)*v+s*w for v,w in zip(V[n],V[(n+1)%7]))
def solve(e,i,j,k,l):
    def lin(x,y):
        p,q,r,s=tup(i,j,e)(x,y)
        return planes(r,k,e)+planes(s,l,e)+[x,1-x,y,1-y]
    equations=[(u-z,v-z,z) for u,v,z in zip(lin(F(1),F(0)),lin(F(0),F(1)),lin(F(0),F(0)))]
    ps=[]
    for (a,b,c),(d,f,g) in combinations(equations,2):
        k0=a*f-b*d
        if k0==0:continue
        x=(b*g-c*f)/k0
        y=(c*d-a*g)/k0
        if all(a*x+b*y+c>=0 for a,b,c in equations):
            ps.extend([at(i,x),at(j,y)])
    if ps:
        xs,ys=zip(*ps)
        box=(min(xs)-e,max(xs)+e,min(ys)-e,max(ys)+e)
        return box+(max(R[0]-box[1],box[0]-R[1],R[2]-box[3],box[2]-R[3]),)

if __name__=='__main__':
    with open('Envelope_Boxes.csv') as f:
        rr=csv.reader(f)
        next(rr)
        expected={tuple(map(F,r[:5])):tuple(map(F,r[5:])) for r in rr}
    for params in product([F(0),F(1,2000),F(1,1000)],range(7),range(7),range(2),range(2)):
        assert solve(*params)==expected.pop(params,None),params
    assert not expected
    print("All 588 choices reproduced by exact line intersections.")
