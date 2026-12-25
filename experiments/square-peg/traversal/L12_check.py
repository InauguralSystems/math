"""Reproduce the finite inequalities in L12_Notes.md. Python 3.10+, standard library.
All operations below use integers, fractions and outward enclosures. Run without -O.
The accompanying topological arguments are separate from these computations.
"""
from fractions import Fraction as F
from math import isqrt, factorial
from functools import lru_cache

if not __debug__:
    raise SystemExit("Assertions must be enabled")
D = 2**72

class B:
    """Closed box with endpoints lo/D and hi/D. Raw constructor uses scaled integers."""
    __slots__ = ("lo", "hi")
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi

    def __add__(self, y):
        y = box(y)
        return B(self.lo+y.lo, self.hi+y.hi)
    __radd__ = __add__

    def __neg__(self):
        return B(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + (-box(y))

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        y = box(y)
        v = (self.lo*y.lo, self.lo*y.hi, self.hi*y.lo, self.hi*y.hi)
        return B(min(v)//D, -((-max(v))//D))
    __rmul__ = __mul__

    def __truediv__(self, n):
        assert isinstance(n, int) and n > 0
        return B(self.lo//n, -((-self.hi)//n))

    def __lt__(self, y):
        return self.hi < box(y).lo

    def __gt__(self, y):
        return self.lo > box(y).hi

    def sq(self):
        a,b = self.lo**2, self.hi**2
        lo = 0 if self.lo <= 0 <= self.hi else min(a,b)//D
        return B(lo, -((-max(a,b))//D))

    def __repr__(self):
        return f"[{self.lo}/{D}, {self.hi}/{D}]"

def box(x):
    if isinstance(x,B):
        return x
    if isinstance(x,int):
        return B(x*D,x*D)
    assert isinstance(x,(str,F))
    f = F(x)*D
    return B(f.numerator//f.denominator, -((-f.numerator)//f.denominator))

def sqrt(x):
    x = box(x)
    return B(isqrt(D*x.lo), isqrt(D*x.hi)+1)

def atan_small(q):
    # Alternating series, enclosed by consecutive truncations.
    x = F(1,q)
    s = sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(20))
    return B(box(s).lo,box(s+x**41/41).hi)

PI = 16*atan_small(5)-4*atan_small(239)  # Machin identity
assert box("3.14159") < PI < box("3.14160")
ERR = B(-1,1)

def log_mantissa(r):
    # 1 <= r <= 2. 2 atanh((r-1)/(r+1)) has tail after 26 terms
    # <= 2*(1/3)^53/(53*(1-1/9)), less than one rounding unit.
    assert 1 <= r <= 2 and F(2,3**53)*F(9,8*53) < F(1,D)
    t = box((r-1)/(r+1))
    h = box(0)
    for k in range(51,0,-2):
        h = h*t.sq()+box(1)/k
    return 2*t*h + ERR

LOG2 = log_mantissa(F(2))
@lru_cache(maxsize=32768)
def log_point(n):
    assert n>0
    e = n.bit_length()-D.bit_length()
    return log_mantissa(F(n,D)*F(2)**(-e))+e*LOG2

def log(x):
    return B(log_point(x.lo).lo, log_point(x.hi).hi)

def elementary_point(n, kind):
    # For |x|<=1/8, exp or exp(i*x) through degree 15 has error
    # <= 2/(8^16 * 16!) < 1/D. Recover by repeated squaring.
    assert 2*D < 8**16 * factorial(16)
    k = 0
    while abs(n)*8 > D*(2**k):
        k += 1
    x = B(n,n)/(2**k)
    a,b = box(1),box(0)
    for m in range(15,0,-1):
        if kind=="exp":
            a = 1+x*a/m
        else:
            a,b = 1-x*b/m, x*a/m
    a,b = a+ERR,b+ERR
    for _ in range(k):
        if kind=="exp":
            a = a.sq()
        else:
            a,b = a.sq()-b.sq(), 2*a*b
    return a,b

@lru_cache(maxsize=32768)
def exp_point(n):
    return elementary_point(n,"exp")[0]

def exp(x):
    x = box(x)
    return B(exp_point(x.lo).lo,exp_point(x.hi).hi)

def cis(x):
    # Sine and cosine are both 1-Lipschitz.
    x = box(x)
    mid = (x.lo+x.hi)//2
    radius = B(mid-x.hi, x.hi-mid)
    a,b = elementary_point(mid,"cis")
    return a+radius,b+radius

def mul(z,v):
    a,b = z
    x,y = v
    return a*x-b*y,b*x+a*y

def norm2(z):
    return z[0].sq()+z[1].sq()

def det(z,v):
    return z[0]*v[1]-z[1]*v[0]

def complete(z):
    # After dividing through by P the side is 1 -> z.
    x,y = z
    return (1-y,x-1),(x-y,y+x-1)

w = box(5)/2
c = (box(11)/20,)*2
phi = PI/4 - w*log(norm2(c))/2
cut = PI/6
assert 0 < phi < PI/2

def signs(z,offset,width):
    # Rotate to the center of the phase interval. Dot > 0 is necessary
    # since width < pi. Squaring then compares to cos(width/2)^2.
    rr = norm2(z)
    if rr.lo<=0:
        return 0
    h = offset - w*log(rr)/2
    x = mul(z,cis(h))[0]
    target = rr*cis(width/2)[0].sq()
    if x<0 or x.sq()<target:
        return -1
    if x>0 and x.sq()>target:
        return 1
    return 0

def check_curve():
    assert box("1.41")<phi<box("1.42")
    cap = (c[0]-1,c[1])
    caplen = sqrt(norm2(cap))
    assert c[1] - w*(norm2(c)-c[0])>0
    assert c[1]>box(".77")*caplen
    assert det((1,w),cap)>0
    assert det(cap,mul((-box(1),-w),c))>0
    for v in complete(c):
        assert norm2(v)<box(".64").sq()
        assert signs(v,-phi/2,phi)==1
    # Through-tip family, P=c U(t), Q=U(t+2) with t>=1.
    # z=U(2)/c. Inverting c explicitly gives (10/11)(1-i).
    a=exp(-2)*10/11
    z=mul((a,-a),cis(box(-5)))
    assert norm2(z)<box(".18").sq() and z[1]>0
    for v in complete(z):
        assert norm2(v)*norm2(c)*exp(-2)<box(".77").sq()
        assert v[1]<box("-.75")
        assert signs(v,phi/2,phi)==1
    assert exp(box("-.30")) < box(".75")
    speed=sqrt(1+w.sq())
    arms=speed*(1+sqrt(norm2(c)))
    L=arms+caplen
    max0=speed*(sqrt(norm2(c))*exp(-1)+exp(-3))
    assert box(".1292")*L<caplen<box(".1293")*L
    assert box(".1645")*L<max0<box(".1646")*L
    # For |log|Q/P||>=4 the phase deviation from +/- pi/2
    # is bounded by sqrt(1+w^2) * -log(1-sqrt(2)*exp(-4)).
    assert PI/2+speed*log(1-sqrt(2)*exp(-4))>phi
    print("Cap, tip exclusions, two families, windings and gap overlap passed.")

def prove(i,k):
    # (None,None) checks every placement with beta=pi/6. Other cases
    # use i,k in {0 outgoing, 1 incoming} as the arm labels of P,Q.
    pending=[(-4*D,4*D,0)]
    tested=0
    while pending:
        lo,hi,level=pending.pop()
        tested+=1
        x=B(lo,hi)
        if i is None:
            beta=cut
            if cut-w*x>phi or cut-w*x < -phi:
                continue
        else:
            beta=w*x+(k-i)*phi
            if i==0 and k==1 and beta>box(".70"):
                continue
            if i==1 and k==0:
                raise AssertionError("Case not needed in the proof")
            if i==k and ((i==0 and lo>=0 and beta<box(".36")) or
                         (i==1 and hi<=0)):
                continue
        cs,sn=cis(beta)
        z=(exp(x)*cs,exp(x)*sn)
        a,b=complete(z)
        if i is None:
            # The relative phases must lie in [-phi,phi].
            if any(signs(v,box(0),2*phi)==-1 for v in (a,b)):
                continue
        else:
            if i==k and ((i==0 and hi<=0) or (i==1 and lo>=0)) and x.lo>=-D//64 and x.hi<=D//64:
                # Compare against the phase at x=0. Use the entire
                # interval up to 0 when taking the derivative.
                t=B(min(lo,0),max(hi,0))
                co,si=cis(w*t)
                z=(exp(t)*co,exp(t)*si)
                a,_=complete(z)
                assert z[0]*a[0]+z[1]*a[1] > 0
                assert norm2((a[0]-1,a[1])) < box(".1").sq()
                assert -sqrt(1+w.sq())*log(box(".9"))<1
                continue
            if any(signs(v,i*phi-phi/2,phi)==-1 for v in (a,b)):
                continue
        assert level<34, (i,k,x)
        mid=(lo+hi)//2
        pending.extend([(lo,mid,level+1),(mid,hi,level+1)])
    print(f"{'angle barrier' if i is None else 'arm pair '+str((i,k))} passed, {tested} boxes tested.")
    return tested

if __name__=="__main__":
    check_curve()
    total=sum(prove(*pair) for pair in [(None,None),(0,0),(1,1),(0,1)])
    print(f"All checks passed ({total} boxes including parent boxes).")
