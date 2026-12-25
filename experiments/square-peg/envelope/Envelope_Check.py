"""An exact certificate for the seven-sided example and a family of rough curves.

Python 3.10+, standard library, assertions enabled. Run python3 Envelope_Check.py.
Optional flag --csv writes the retained boxes to Envelope_Boxes.csv.

Source of the necessary condition
---------------------------------
Cole Hugelmeyer, Inscribed Squares and Relation Avoiding Paths, 2023,
https://arxiv.org/pdf/2301.01340, proof of Theorem 1, page 6, before the
outward perturbation. If a Jordan curve has no square, there is a continuous
path of ordered boundary pairs (P,Q) joining the two ends of the annulus
of distinct ordered pairs. Both P+J(Q-P) and Q+J(Q-P) are strictly inside.
J rotates by 90 degrees counterclockwise.

Deduction used here
-------------------
Every interior observer O must lie on a segment [P,Q] of this path.
Indeed parametrize the Jordan curve counterclockwise by t mod 1 and lift
arg(gamma(t)-O) to phi(t), with phi(t+1)=phi(t)+2*pi. Write P=gamma(s)
and Q=gamma(s+u), 0<u<1. The difference phi(s+u)-phi(s) is independent
of the lift of s. It varies continuously from 0 to 2*pi along the path
(reverse it if needed), since phi(t)-2*pi*t is periodic and uniformly
continuous. At pi the endpoints are on opposite rays, proving the claim.
The same path works for every interior point. No claim of a converse.

A sufficient test
-----------------
Let K be the closed polygonal region below, a union of two overlapping
convex regions K0 and K1. Let Gamma be any Jordan curve contained in the
closed infinity-norm e-neighborhood of the polygon boundary, with at least
one point O of the test rectangle R in its bounded complementary component.
We prove existence of a square on Gamma for e <= 1/2000. In particular this
includes a Jordan parametrization uniformly within e of one trip around
the model polygon. In that case a straight-line homotopy avoids R and
preserves winding there. The box is separated from the floor by 1/20,
from the ends by over 2, and its horizontal range even enlarged by e is
under the second roof at height above 1.6.

Gamma and its interior lie in the union of the two K_j expanded by the
closed infinity-norm ball of radius e. The union is star-shaped about
a common interior point. Its complement connects radially to infinity.

Round a hypothetical pair P,Q to points p,q on polygon edges with
infinity errors <= e. Both completed corners move by at most 3e, by the
triangle inequality since J is an infinity-norm isometry. Each rounded
completed corner lies in some K_j expanded by 4e. Relax each half-plane
of K_j by 4e times the 1-norm of its normal. The resulting polytope may
overestimate the expansion, which is safe for an exclusion test.

There are 7*7*2*2 choices of two ordered edges and two regions. Clipping
[0,1]^2 of the two edge parameters by ten affine inequalities gives a
closed convex parameter polygon, possibly empty, a point or a segment.
For each nonempty case the coordinate extrema of p and q occur at the
retained vertices. Their common bounding box, enlarged by e, contains
the whole segment [P,Q]. The check shows that every box misses R.
This contradicts the necessary condition. We never solve for four
boundary contacts. We do not infer a square size bound from the test.

Exploratory checks
------------------
R was chosen after inspecting the unrelaxed boxes. This is an exact
geometric inequality check on the chosen region, not a holdout test.
At e=1/1000 the relaxed boxes intersect R. That outcome is inconclusive.
The test also explicitly constructs a qualifying chord at the original
incenter on the unperturbed polygon, where this test cannot exclude it.
"""
from fractions import Fraction as F
from itertools import product
import sys, csv
if not __debug__:
    raise RuntimeError("Enable assertions")

V = [(F(-3),F(0)), (F(21,5),F(0)), (F(21,5),F(607,1400)),
     (F(2),F(401,200)), (F(5949,7250),F(9617,5800)),
     (F(0),F(2)), (F(-3),F(3,4))]
R = (F(17,20), F(39,20), F(1,20), F(23,20))
def add(p,q): return p[0]+q[0],p[1]+q[1]
def sub(p,q): return p[0]-q[0],p[1]-q[1]
def mul(k,p): return k*p[0],k*p[1]
def J(p): return -p[1],p[0]
def interpolate(p,q,t): return add(p,mul(t,sub(q,p)))

def slacks(p,j,extra):
    x,y=p
    # -3 <= x <= 21/5, 0 <= y <= both lines of tent j.
    a,b=12+5*j,12-5*j
    h=2+F(j,200)
    return (x+3+extra,F(21,5)-x+extra,y+extra,
            a*(h-y)+5*(x-2*j)+(a+5)*extra,
            b*(h-y)-5*(x-2*j)+(b+5)*extra)

def clip(poly,f):
    out=[]
    for x,y in zip(poly,poly[1:]+poly[:1]):
        a,b=f(x),f(y)
        if a>=0: out.append(x)
        if a*b<0: out.append(interpolate(x,y,a/(a-b)))
    return list(dict.fromkeys(out))

def bounds(vertices,e):
    xs,ys=zip(*vertices)
    return min(xs)-e,max(xs)+e,min(ys)-e,max(ys)+e

def gap(box):
    l,r,b,t=box
    return max(R[0]-r,l-R[1],R[2]-t,b-R[3])

def check(e):
    rows=[]
    for i,j,k,l in product(range(7),range(7),range(2),range(2)):
        def pair(z):
            return (interpolate(V[i],V[(i+1)%7],z[0]),
                    interpolate(V[j],V[(j+1)%7],z[1]))
        def inequalities(z):
            p,q=pair(z)
            u=J(sub(q,p))
            return slacks(add(p,u),k,4*e)+slacks(add(q,u),l,4*e)
        poly=[(F(0),F(0)),(F(1),F(0)),(F(1),F(1)),(F(0),F(1))]
        for a in range(10):
            poly=clip(poly,lambda z:inequalities(z)[a])
            if not poly:break
        if not poly:continue
        assert all(min(inequalities(z))>=0 for z in poly)
        box=bounds([p for z in poly for p in pair(z)],e)
        rows.append((e,i,j,k,l,*box,gap(box)))
    return rows

def positive_control():
    O=(F(0),F(24,25))
    h=F(120024,60025)
    P=((O[1]-h)/1000,h)
    Q=(O[1]/1000,F(0))
    assert interpolate(Q,P,O[1]/h)==O and 0<O[1]<h
    assert min(slacks(P,0,0))==0 and min(slacks(P,1,0))<0
    assert Q[1]==0 and V[0][0]<Q[0]<V[1][0]
    for point in (P,Q):
        assert min(slacks(add(point,J(sub(Q,P))),1,0))>0
    return O,P,Q

if __name__=='__main__':
    print("A qualifying chord through the incenter",positive_control())
    out=[]
    for e in (F(0),F(1,2000),F(1,1000)):
        rows=check(e)
        bad=sum(p[-1]<=0 for p in rows)
        sep=min(p[-1] for p in rows)
        print(f"e={e}  retained={len(rows)}/196  boxes touching R={bad}  min signed gap={sep}")
        if e<=F(1,2000):assert sep>0
        else:assert bad>0
        out.extend(rows)
    if '--csv' in sys.argv:
        with open("Envelope_Boxes.csv","w",newline="") as f:
            w=csv.writer(f)
            w.writerow("tolerance i j k l x_min x_max y_min y_max signed_gap".split())
            w.writerows(out)
