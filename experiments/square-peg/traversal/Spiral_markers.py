"""Two marked boundary intervals certify a blocked range of gaps.
Use Python 3.10+ without -O. No third-party packages.
Arithmetic primitives adapted from L12_check.py in this experiment.
All outer enclosures use integers and fractions.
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

w = box(5)/2
c = (box(11)/20,)*2
phi = PI/4 - w*log(norm2(c))/2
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

def interval(a,b):
    return B(box(a).lo,box(b).hi)

AL,AH,BL,BH = map(F,['.078','.082','.745','.755'])

def cap(t):
    return 1-(1-c[0])*t,c[1]*t

def point(piece,t):
    if piece=='cap':
        return cap(t)
    # Radius parameter r from 0 to 1, z = r exp(i w log r).
    if t.lo==0:
        u=B(-t.hi,t.hi)
        v=(u,u)
    else:
        v=mul((t,box(0)),cis(w*log(t)))
    return v if piece=='out' else mul(c,v)

def outside(v):
    x,y=v
    # All interior points must satisfy the support, radius and phase tests.
    return 11*x+9*y>11 or norm2(v)>1 or signs(v,-phi/2,phi)==-1

def check(marker,piece,lo,hi):
    rng=(AL,AH) if marker=='A' else (BL,BH)
    pending=[(*rng,lo,hi,0)]
    count=0
    while pending:
        l,r,x,y,k=pending.pop()
        count+=1
        p=cap(interval(l,r))
        q=point(piece,interval(x,y))
        if marker=='B':
            p,q=q,p
        j=p[1]-q[1],q[0]-p[0]
        if any(outside((v[0]+j[0],v[1]+j[1])) for v in (p,q)):
            continue
        assert k<35,(marker,piece,l,r,x,y)
        if r-l>2*(y-x):
            t=(l+r)/2
            pending.extend([(l,t,x,y,k+1),(t,r,x,y,k+1)])
        else:
            t=(x+y)/2
            pending.extend([(l,r,x,t,k+1),(l,r,t,y,k+1)])
    print(marker, piece, count, "boxes checked")
    return count

def complete(z):
    # After dividing through by P the side is 1 -> z.
    x,y = z
    return (1-y,x-1),(x-y,y+x-1)

def check_curve():
    assert box("1.41")<phi<box("1.42")
    cap = (c[0]-1,c[1])
    caplen = sqrt(norm2(cap))
    assert c[1] - w*(norm2(c)-c[0])>0
    assert c[1]>box(".77")*caplen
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
    print("Both continuous families passed the radius, phase and gap tests.")



if __name__=="__main__":
    check_curve()
    # Positive phase derivative, radius bound, arm decay.
    assert c[1]-w*(norm2(c)-c[0])>0
    assert exp(box('-.30'))<box('.75')
    assert box('.75').sq()*202<121
    assert 0<AL<AH<BL<BH<1
    total=0
    for marker in ('A','B'):
        total+=check(marker,'out',F(0),F(1))
        total+=check(marker,'in',F(0),F(1))
    total+=check('A','cap',BL,F(1))
    total+=check('B','cap',F(0),AH)
    print("All six exclusions passed,",total,"boxes including parent boxes.")
