"""Counterexamples on a twisted diameter. Python 3 and NumPy, no geometric solver."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import numpy as np
import csv
if not __debug__: raise RuntimeError("Run without -O")

def choices(m):
    # Every combination recurs on one infinite curve. m=0 is the outermost band.
    return (m%2, [-1,1][(m//2)%2], [-.25,0.,.25][(m//4)%3])

def target(x):
    # Exact square, geometric order A B C D, A and C opposite.
    return np.array([5+0j,(6+x+1j*(6-x))/2,x+1j,(4+x+1j*(x-4))/2])

def knots(k,q,x):
    A,B,C,D=target(x)
    rad=np.array([.75,abs(C),abs(D),abs(B),abs(A),6.])
    phi=np.array([0,np.angle(C)+2*np.pi*k,np.angle(-D)+2*np.pi*k,
                  np.angle(B)+2*np.pi*k,0,0])
    slope=np.array([0.,0.,0.,q,1.,0.])
    return np.log(rad),phi,slope

def phase(t,k,q,x):
    a,p,h=knots(k,q,x)
    i=np.clip(np.searchsorted(a,t,side='right')-1,0,len(a)-2)
    gap=a[i+1]-a[i]
    w=(t-a[i])/gap
    return p[i]*(1-w)**2*(1+2*w)+p[i+1]*w*w*(3-2*w)+gap*w*(1-w)*(h[i]*(1-w)-h[i+1]*w)

def twist(u):
    """Signed diameter coordinate u, for one fixed infinite curve."""
    u=np.asarray(u,dtype=float)
    r=np.abs(u)
    safe=np.where(r==0,6.,r)
    m=np.floor(np.log(6/safe)/np.log(8)).astype(int)
    theta=np.zeros_like(r)
    for a in np.unique(m):
        if a<0: continue
        mask=(m==a)&(r>0)
        t=np.log(r[mask]*8.**a)
        theta[mask]=phase(t,*choices(a))
    return u*np.exp(1j*theta)

def jacobian(v):
    h=v*[1,-1,1,-1]; w=v*[1-1j,1j,0,-1]
    return np.vstack([h.real,h.imag,w.real,w.imag])

def parity(p):
    return (-1)**sum(1 for j,a in enumerate(p) for b in p[j+1:] if a>b)

def exact(q,x):
    x=F(str(x))
    # Row entries for signed local log radii increasing in the traversal direction.
    a,b=(x,6) if q==1 else (6,-x)
    t=-2-x/2
    j=[[-5,a,-x,t],[-5,b,-1,2-x/2],[-10,b,0,t],[0,-a,0,2-x/2]]
    det=F(0)
    for p in permutations(range(4)):
        det+=parity(p)*j[0][p[0]]*j[1][p[1]]*j[2][p[2]]*j[3][p[3]]
    want=F(5,2)*(x**3-9*x*x-14*x-24) if q==1 else -F(5,2)*(x**3-9*x*x+86*x-24)
    assert det==want and det*q<0
    return det

def residual(z):
    A,B,C,D=z
    return max(abs(A+C-B-D),abs(1j*(B-A)-(D-A)))/abs(B-A)

def one(m):
    k,q,x=choices(m); s=8.**(-m)
    u=abs(target(x))*[1,1,1,-1]*s
    assert np.all(np.diff(u)<0)
    z=twist(u)
    assert np.max(abs(z/s-target(x)))<2e-12
    assert residual(z)<2e-12
    A,B,C,D=z
    # The two continuous chord motions on the actual interpolated diameter.
    x1=C-twist(np.linspace(u[0],u[1],2049))
    x2=twist(np.linspace(u[2],u[3],4097))-B
    theta=np.unwrap(np.angle(np.r_[x1,x2]))
    w=(theta[-1]-theta[0]-np.pi/2)/(2*np.pi)
    assert np.max(abs(np.diff(theta)))<.1 and abs(w-k)<2e-10
    # Numerical derivative in oriented log-radius variables.
    # These Hermite splines are C1. Cancel the first-order error at a knot.
    def fd(h):
        d=h*np.array([-1,-1,-1,1])
        return (twist(u*np.exp(d))-twist(u*np.exp(-d)))/(2*h*s)
    v=2*fd(1e-6)-fd(2e-6)
    det=np.linalg.det(jacobian(v))
    want=exact(q,x)
    assert abs(det/float(want)-1)<.001
    for j in range(1,4):
        relabeled=np.linalg.det(jacobian(np.roll(v,-j)))
        assert abs(relabeled/det-(-1)**j)<1e-8
    assert abs((C/A).real-x/5)<1e-12
    damaged=z.copy();damaged[1]+=.001*s
    assert residual(damaged)>1e-5
    return (m,k,q,x,s,abs(A-B),residual(z),w,float(want),det)

if __name__=="__main__":
    a=[one(m) for m in range(48)]
    with Path("contacts.csv").open("w",newline="") as fp:
        out=csv.writer(fp)
        out.writerow(["band","extra_turns","B_phase_slope","x","scale","side","relative_error","measured_turns","exact_det_normalized","numeric_det_normalized"])
        out.writerows(a)
    print("Verified",len(a),"marked squares on a single curve.")
    print("Smallest marked side",min(row[5] for row in a))
    print("Largest relative equation residual",max(row[6] for row in a))
    print("Largest turn error",max(abs(row[7]-row[1]) for row in a))
    print("Largest relative determinant error",max(abs(row[9]/row[8]-1) for row in a))
    print("Cyclic relabelings checked:",3*len(a))
    print("Injected displacements detected:",len(a))
    for q in (-1,1):
        print("Exact determinants at x=-1/4, 0, 1/4 for q=",q,[str(exact(q,x)) for x in (-.25,0,.25)])
