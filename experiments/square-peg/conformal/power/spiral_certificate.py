#!/usr/bin/env python3
"""Recheck two square families on f(z)=(1-z)^((4+17i)/100).

Run python3 spiral_certificate.py. Uses only integers and fractions.
The input boxes are numerical guesses checked here by rational arithmetic.
See powerclock.md for the equations and interpretation.
"""
from fractions import Fraction as Q
from math import factorial, isqrt

if not __debug__:
    raise RuntimeError("Run without -O because assertions verify the bounds")

# Closed rational intervals with endpoints in units of 10^(-32).
S = 10**32

class I:
    __slots__ = ('lo','hi')
    def __init__(self, a, b=None):
        if b is None:
            b = a
        x, y = Q(a)*S, Q(b)*S
        self.lo = x.numerator // x.denominator
        self.hi = -((-y.numerator) // y.denominator)
        assert self.lo <= self.hi

    @classmethod
    def raw(cls,lo,hi):
        obj=cls.__new__(cls)
        obj.lo,obj.hi=lo,hi
        assert lo<=hi
        return obj

    def __neg__(self):
        return I.raw(-self.hi,-self.lo)
    def __add__(self,b):
        if not isinstance(b,I): b=I(b)
        return I.raw(self.lo+b.lo,self.hi+b.hi)
    __radd__=__add__
    def __sub__(self,b):
        if not isinstance(b,I): b=I(b)
        return self+(-b)
    def __rsub__(self,b):
        return -self+b
    def __mul__(self,b):
        if not isinstance(b,I): b=I(b)
        v=[a*c for a in (self.lo,self.hi) for c in (b.lo,b.hi)]
        return I.raw(min(v)//S,-((-max(v))//S))
    __rmul__=__mul__
    def __truediv__(self,b):
        assert isinstance(b,int) and b>0
        return I.raw(self.lo//b,-((-self.hi)//b))
    def upper(self):
        return Q(max(-self.lo,self.hi),S)
    def mid(self):
        return Q(self.lo+self.hi,2*S)

def elementary(t,imaginary=False):
    """Enclose exp(t) or (cos(t), sin(t)) by Taylor and five squarings."""
    x=t/32
    assert x.upper()<=1
    n=36
    a,b=I(1),I(0)
    # Horner recursion for sum through degree n. For exp(i*x),
    # multiply by i*x at each step.
    for k in range(n,0,-1):
        if imaginary:
            a,b=1-(b*x)/k,(a*x)/k
        else:
            a=1+(a*x)/k
    # Sum from n+1 is bounded in modulus by 2/(n+1)! for |x|<=1.
    eps=Q(2,factorial(n+1))
    a=a+I(-eps,eps)
    if imaginary: b=b+I(-eps,eps)
    for _ in range(5):
        if imaginary:
            a,b=a*a-b*b,2*a*b
        else:
            a=a*a
    return (a,b) if imaginary else a

# Real/imaginary parts of candidate logarithms, NOT fixed boundary angles.
SEEDS = {
    "small": [
        ("24.621182225823","1.570796326775"),
        ("0.017100430365","-0.184408123341"),
        ("11.894578607071","-1.570789499477"),
        ("18.599866869308","-1.570796318435")],
    "large": [
        ("-3.749994272265","-1.559037115508"),
        ("-1.354212290953","-1.441359923587"),
        ("-0.615944605928","1.297335557008"),
        ("-4.604227356575","1.565791589532")]
}

def system(mode,X,d):
    """Four circle equations and four square equations, with full Jacobian."""
    assert mode in SEEDS and len(X) == 8
    zero=I(0)
    rows=[[zero]*8 for _ in range(4)]
    val=[]
    pts=[]
    # For each normalized image point store real and imaginary gradients.
    deriv=[]
    source=[]
    for j in range(4):
        x,y=X[2*j:2*j+2]
        assert y.upper()<2
        ex,inv=elementary(x),elementary(-x)
        cy,sy=elementary(y,True)
        if mode=="small":
            # 2*cos(y) = d*exp(x) + (2-d)*exp(-x)
            plus,minus=d*ex,(2-d)*inv
        else:
            # 2*cos(y) = exp(x) + d*(2-d)*exp(-x)
            plus,minus=ex,d*(2-d)*inv
        val.append(2*cy-plus-minus)
        rows[j][2*j:2*j+2]=[minus-plus,-2*sy]
        # z = 1 - scale*exp(x+i*y). For the small branch use
        # Im(z)/d so the boxes stay separated right down to d=0.
        scale=d if mode=="small" else I(1)
        # The two branch boxes give disjoint source sets, even if a
        # comparison of physical side lengths alone is inconclusive.
        if mode == "small":
            assert (scale*ex).hi < S//1000
        else:
            assert ex.lo > 9*S//1000
        source.append((1-scale*ex*cy,-ex*sy))
        u=(4*x-17*y)/100
        v=(17*x+4*y)/100
        cv,sv=elementary(v,True)
        mag=elementary(u)
        a,b=mag*cv,mag*sv
        pts.append((a,b))
        h,k=(4*a-17*b)/100,(17*a+4*b)/100
        row1,row2=[zero]*8,[zero]*8
        row1[2*j:2*j+2]=[h,-k]
        row2[2*j:2*j+2]=[k,h]
        deriv.append((row1,row2))

    def eq(points):
        # AC and BD are equal perpendicular diagonals sharing a midpoint.
        (a,b),(c,e),(f,g),(h,k)=points
        return [a+f-c-h,b+g-e-k,h-c+g-b,k-e-f+a]
    val.extend(eq(pts))
    columns=[eq([(a[j],b[j]) for a,b in deriv]) for j in range(8)]
    rows.extend(map(list,zip(*columns)))
    return val,rows,pts,source

def inverse(matrix):
    # Gaussian elimination on exact fractions at the enclosure midpoints.
    n=len(matrix)
    a=[[v.mid() for v in row]+[Q(int(j==i)) for j in range(n)]
       for i,row in enumerate(matrix)]
    for i in range(n):
        k=next(j for j in range(i,n) if a[j][i])
        a[i],a[k]=a[k],a[i]
        a[i]=[v/a[i][i] for v in a[i]]
        for k in range(n):
            if k!=i:
                a[k]=[v-a[k][i]*w for v,w in zip(a[k],a[i])]
    # Enclose the exact inverse; we need no floating-point preconditioner.
    return [[I(v) for v in row[n:]] for row in a]

def dot(x,y):
    return sum((i*j for i,j in zip(x,y)),I(0))

def certify(mode,radius,depth,*,verbose=True):
    """Bound the working side of one root, uniformly from 0 to depth."""
    assert radius > 0 and 0 <= depth <= Q("1e-14")
    d=I(0,depth)
    center=[I(z) for pair in SEEDS[mode] for z in pair]
    assert all(c.lo==c.hi for c in center)
    box=[c+I(-radius,radius) for c in center]
    vals,_,_,_=system(mode,center,d)
    _,J,pts,z=system(mode,box,d)
    _,J0,_,_=system(mode,center,I(0))
    C=inverse(J0)
    move=max(dot(row,vals).upper() for row in C)
    norm=max(sum((int(i==j)-dot(row,col)).upper()
                 for j,col in enumerate(zip(*J))) for i,row in enumerate(C))
    assert move+norm*radius<radius,(mode,move,norm,radius)
    # All source points lie in the right half-plane. Their imaginary
    # coordinates increase in a chosen cyclic order. Each is on the same
    # circle, so the positive geometric square is in positive clock order.
    assert all(x.lo>0 for x,y in z)
    if mode=='large': z=z[2:]+z[:2]
    assert all(z[i][1].hi<z[i+1][1].lo for i in range(3))
    angular_test(box)
    x=pts[1][0]-pts[0][0]
    y=pts[1][1]-pts[0][1]
    s=x*x+y*y
    assert s.lo>0
    lo=isqrt((s.lo*10**16)//S)
    hi=isqrt((s.hi*10**16)//S)+1
    if verbose:
        print(mode, 'depth up to', depth, 'box radius',radius)
        print('  displacement <=',Q(int(move*10**12)+1,10**12))
        print('  derivative norm <=',Q(int(norm*10**8)+1,10**8))
        print('  working side between',lo,'and',hi,'in units of 1e-8')
    return Q(lo,10**8),Q(hi,10**8)

def angular_test(X):
    """Bound the non-principal part of the log-domain secants.
    See the accompanying note for the lifting argument.
    """
    for j in range(4):
        for k in range(j):
            a=X[2*j]-X[2*k]
            b=X[2*j+1]-X[2*k+1]
            x=(4*a-17*b)/200
            y=(17*a+4*b)/200
            assert y.upper()<Q(11,5)
            ep=elementary(x)
            em=elementary(-x)
            c,s=elementary(y,True)
            # 2*sinh(x+iy) times conjugate(x+iy).
            u=(ep-em)*c
            v=(ep+em)*s
            real,imag=u*x+v*y,v*x-u*y
            assert real.lo>2*max(-imag.lo,imag.hi),(j,k,real.lo,imag.upper())


def main():
    bands=[
        (Q("0.002"),Q("1e-14")),
        (Q("0.00001"),Q("1e-16")),
        (Q("0.000000002"),Q("1e-20")),
    ]
    for rad,depth in bands:
        a,b=certify("small",rad,depth)
        c,e=certify("large",rad,depth)
        assert a>Q("2.66") and b<Q("2.68")
        assert c>Q("0.48") and e<Q("0.49")
    assert a>=Q("2.67317568") and b<=Q("2.67317569")
    assert c>=Q("0.48481355") and e<=Q("0.48481356")
    print("Both connected solution families and the four angle tests passed.")


if __name__=="__main__":
    main()

