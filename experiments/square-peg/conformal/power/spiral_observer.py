#!/usr/bin/env python3
"""Check the finite inequalities in movingclock.md.
Run alongside spiral_certificate.py with ordinary Python 3. No dependencies.
The separate analytic identities and limits are proved in the note.
"""
from fractions import Fraction as Q
from itertools import combinations
if __package__:
    from .spiral_certificate import I, S, SEEDS, elementary, system, certify
else:
    from spiral_certificate import I, S, SEEDS, elementary, system, certify

if not __debug__:
    raise RuntimeError("Run without -O so the proof checks execute")

D = Q("1e-14")
PI = I("3.14159265358979","3.14159265358980")
ONE = (I(1),I(0))

def add(a,b):
    return (a[0]+b[0],a[1]+b[1])

def sub(a,b):
    return (a[0]-b[0],a[1]-b[1])

def mul(a,b):
    x,y = a
    u,v = b
    return (x*u-y*v,x*v+y*u)

def conj(a):
    return (a[0],-a[1])

def cross(a,b):
    return a[0]*b[1]-a[1]*b[0]

def mag2(a):
    return a[0]*a[0]+a[1]*a[1]

def expxy(x,y):
    h = elementary(x)
    co,si = elementary(y,True)
    return (h*co,h*si)

def strict(x,y):
    if not isinstance(x,I):
        x = I(x)
    if not isinstance(y,I):
        y = I(y)
    assert x.hi < y.lo,(Q(x.hi,S),Q(y.lo,S))

def enclose(branch,h,depth):
    h,depth = Q(h),Q(depth)
    lo,hi = certify(branch,h,depth)
    if branch=='large':
        assert lo>=Q("0.48481355") and hi<=Q("0.48481356")
    else:
        assert lo>Q("2.66") and hi<Q("2.68")
    X = [I(v)+I(-h,h) for pair in SEEDS[branch] for v in pair]
    _,_,P,_ = system(branch,X,I(0,depth))
    E = [expxy(x,y) for x,y in zip(X[::2],X[1::2])]
    return P,E

def edges(pts):
    return zip(pts,pts[1:]+pts[:1])

def sin2(t):
    x = elementary(PI*Q(t),True)[1]
    return x*x

def check_balance(E,low,high):
    # J = |DA BC| / |AC BD|. Check J<1/2, then bracket asin(sqrt(J))/pi.
    assert 0 <= Q(low) < Q(high) <= Q(1, 4)
    a,b,c,d = E
    n = mag2(sub(d,a))*mag2(sub(b,c))
    z = mag2(sub(a,c))*mag2(sub(b,d))
    strict(4*n,z)
    l,h = sin2(low),sin2(high)
    strict(l*l*z,n)
    strict(n,h*h*z)
    print("  best gap in turns on the freely re-centered disk:",low,"to",high)

def fixed_checks(P,E):
    # The centered observer is to the right of oriented edge BC.
    strict(cross(sub(P[2],P[1]),sub(ONE,P[1])),0)
    A = [sub(ONE,e) for e in E]
    # All source points lie on the right semicircle. DA is the small gap.
    assert all(u[0].lo>0 for u in A)
    assert A[3][1].hi<0<A[0][1].lo
    q = I(1-D,1)
    da = mag2(sub(A[3],A[0]))
    strict(4*q*q*sin2("0.005336"),da)
    strict(da,4*q*q*sin2("0.005337"))
    for j in range(3):
        strict(da,mag2(sub(A[j],A[j+1])))
    print("Centered minimum gap in (0.005336,0.005337) turns. Observer outside.")
    check_balance(E,"0.137080","0.137082")

def moving_checks(P,E):
    # On the entire trace with effective depth <= D,
    # |c| < 3e-11 and |(1-c)^p - 1| < 1e-10 by the estimates in the note.
    eps = I("-3e-11","3e-11")
    lam = sub(ONE,(eps,eps))
    eps2 = I("-1e-10","1e-10")
    factor = add(ONE,(eps2,eps2))
    Z = [sub(ONE,mul(lam,e)) for e in E]
    W = [mul(factor,w) for w in P]
    # r <= 1, so the unnormalized clock chord is already a lower bound.
    strict(4*sin2("0.1"),Q("0.63")**2)
    N = 20
    for j in range(N):
        v = I(1-Q(N-j,100*N),1-Q(N-j-1,100*N))
        a = sub(ONE,expxy(v*(-26)/10,v*(-3)/4))
        O = expxy(v*235/10000,v*(-472)/1000)
        strict(Q("1.02")**2,mag2(O))
        for u,w in edges(W):
            edge = sub(w,u)
            strict(mag2(edge),Q("0.49")**2)
            strict(Q("0.11")*Q("0.49"),cross(edge,sub(O,u)))
        b = 1-mag2(a)
        strict(0,b)
        for u,w in edges(Z):
            du = mag2(sub(ONE,mul(conj(a),u)))
            dw = mag2(sub(ONE,mul(conj(a),w)))
            strict(0,du)
            strict(0,dw)
            strict(Q("0.63")**2*du*dw,b*b*mag2(sub(u,w)))
    print("Moving observer and fixed limiting seat: minimum gap > 0.10 turns.")
    print("Far square clearance > 0.11. Distance from tip > 1.02.")

def tip_checks():
    P,E = enclose("small","0.002",D)
    for w in P:
        strict(mag2(w),Q("2.8")**2)
    assert Q("0.276")**25>D
    assert Q("2.8")*Q("0.276")*(1+Q("1e-10"))<Q("0.78")
    print("Whole tip square inside radius 0.78 on the specified path.")
    check_balance(E,"0.010","0.012")
    _,E0 = enclose("small","2e-9","1e-20")
    check_balance(E0,"0.01115","0.01116")
    # The closest limiting pair is B,C. No trigonometric inversion needed.
    bc = mag2(sub(E0[1],E0[2]))
    for i,j in combinations(range(4),2):
        if (i,j)!=(1,2):
            strict(bc,mag2(sub(E0[i],E0[j])))
    L,H = 2*PI*Q("23311.45"),2*PI*Q("23311.47")
    strict(L*L,bc)
    strict(bc,H*H)
    print("Limit of tip minimum gap / (1-r) in (23311.45,23311.47).")

def check_arc():
    """Check the finite geometry of the repeated arc in section 5."""
    from itertools import permutations
    h = Q(1,10)
    arc = [(-2,0),(-1,2),(Q(1,2),2),(h,1+h),(-h,1-h),
           (0,h),(0,-h),(1-h,0),(1+h,0),(1,1-h),(1,1+h),(2,1),(3,0)]
    def orient(a,b,c):
        return cross(sub(b,a),sub(c,a))
    def apart(a,b,c,d):
        if any(max(a[i],b[i])<min(c[i],d[i]) or max(c[i],d[i])<min(a[i],b[i])
               for i in [0,1]):
            return True
        return orient(a,b,c)*orient(a,b,d)>0 or orient(c,d,a)*orient(c,d,b)>0
    for i in range(len(arc)-2):
        assert orient(*arc[i:i+3])!=0
        for j in range(i+2,len(arc)-1):
            assert apart(*arc[i:i+2],*arc[j:j+2]),(i,j)
    # Take the actual segment normals for A,B,C,D. The four columns
    # represent horizontal shift, vertical shift, scale and rotation.
    rows = []
    for i,corner in zip([5,7,9,3],[(0,0),(1,0),(1,1),(0,1)]):
        u,v = arc[i:i+2]
        x,y = corner
        assert add(u,v)==(2*x,2*y)
        dx,dy = sub(v,u)
        nx,ny = -dy,dx
        rows.append([nx,ny,nx*x+ny*y,-nx*y+ny*x])
    det = 0
    for perm in permutations(range(4)):
        prod = 1
        for i,j in enumerate(perm):
            prod *= rows[i][j]
            prod *= (-1)**sum(j>k for k in perm[i+1:])
        det += prod
    assert det == Q(1,625)
    print("Repeated arc is simple. Normal incidence determinant:",det)

def main():
    # The sine changes sign across the bracket in (3,4).
    assert elementary(I(Q(PI.lo,S)),True)[1].lo>0
    assert elementary(I(Q(PI.hi,S)),True)[1].hi<0
    strict(Q("0.07"),elementary(I("-2.6")))
    strict(elementary(I("-2.6")),Q("0.08"))
    # The endpoint inequalities imply B >= 1 by concavity. Verify the
    # remaining constants used for strict nesting and the depth change.
    strict(1, 2*elementary(I("0.75"),True)[0]-elementary(I("-2.6")))
    assert Q("2.6")**2 + Q("0.75")**2 < 9
    assert 1-Q("0.07") < Q("0.97")**2
    assert (1-Q("0.97")) / (1+Q("0.97")) > Q(1,66)
    assert 66*D < Q("0.01")**6
    assert 2*66*D / (1-Q("0.97")**2) < Q("3e-11")
    strict(elementary(I("0.0235")),Q("1.0237784"))
    strict(Q("1.0237782"),elementary(I("0.0235")))
    P,E = enclose("large","1e-10",D)
    fixed_checks(P,E)
    moving_checks(P,E)
    tip_checks()
    check_arc()
    print("All interval checks passed.")

if __name__=='__main__':
    main()
