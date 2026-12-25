"""A robust separator in the (midpoint, gap) cylinder.
Python 3.10+ standard library, assertions enabled.
The input spiral uses normalized arclength starting at the tip on the outward arm.
Arithmetic primitives adapted from the original L12 spiral experiment.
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

# Barrier for the capped spiral in its original coordinates.
N = 1024
SCALE = 10**7
w = box(5)/2
c = (box(11)/20,)*2
d = sqrt(norm2((c[0]-1,c[1])))
v = sqrt(1+w.sq())
r = sqrt(norm2(c))
L = v*(1+r)+d
assert L < box("5.5")

def quotient(a,b):
    # Enclose positive scalar division on interval endpoints.
    assert a.lo>=0 and b.lo>0
    return B(a.lo*D//b.hi, -((-a.hi*D)//b.lo))

def gridpoint(k):
    if not k:
        return (0,0)
    s = k*L/N
    if s < v:
        x = quotient(s,v)
        pt = mul((x, box(0)),cis(w*log(x)))
    elif s > v+d:
        x = quotient((N-k)*L/N,v*r)
        pt = mul(mul(c,(x,box(0))),cis(w*log(x)))
    else:
        assert v < s < v+d
        u = quotient(s-v,d)
        pt = (1+(c[0]-1)*u,c[1]*u)
    def quant(x):
        y=x.lo*SCALE//D
        assert x.hi*SCALE <= (y+2)*D
        return y
    # Euclidean error <= 2 sqrt(2)/10^7 < 10^-6.
    return tuple(quant(x) for x in pt)

def winding(a,b,edges):
    number=0
    for (x,y),(u,v) in edges:
        if y<=b<v:
            if (u-x)*(b-y) > (v-y)*(a-x):
                number += 1
        elif v<=b<y:
            if (u-x)*(b-y) < (v-y)*(a-x):
                number -= 1
    return number

# Periodic PL graph H of g against directed arc midpoint m=t+g/2.
# Knots are (m, g) in thousandths. Coordinates on a lift of the cylinder.
knots=[(250,500),(510,120),(565,100),(570,180),
       (760,500),(1125,750),(1250,500)]

def check_barrier():
    assert knots[-1]==(knots[0][0]+1000,knots[0][1])
    assert all(0<g<1000 for m,g in knots)
    assert all(a[0]<b[0] for a,b in zip(knots,knots[1:]))
    poly=[gridpoint(k) for k in range(N)]
    edges=list(zip(poly,poly[1:]+poly[:1]))
    # The actual Jordan curve may be further perturbed by eps in sup norm.
    eps = F(1,200)
    rate = F(11,2)
    rho = F(1,10**6)
    # Nearest vertex along the completed graph and boundary, respectively.
    pos = eps + rate/N + rho
    bdry = eps + rate/(2*N) + rho
    assert F(1415,1000)**2>2
    margin = F(2415,1000)*pos + bdry
    cut = (margin*SCALE)**2
    def outside(z):
        a,b=z
        if any(((x-a)**2+(y-b)**2)*cut.denominator<=cut.numerator
               for x,y in poly):
            return False
        return winding(a,b,edges)==0
    count=0
    for (m,g),(n,h) in zip(knots,knots[1:]):
        p,q=2*m-g,2*m+g
        dp,dq=2*n-h-p,2*n+h-q
        steps=(N*max(abs(dp),abs(dq))+1999)//2000
        assert 2000*steps>=N*max(abs(dp),abs(dq))>0
        for j in range(steps+1):
            def nearest(y,delta):
                return ((N*(steps*y+j*delta)+1000*steps)//(2000*steps))%N
            x,y=poly[nearest(p,dp)]
            u,f=poly[nearest(q,dq)]
            a=(x+y-f,y+u-x)
            b=(u+y-f,f+u-x)
            assert outside(a) or outside(b), (m,g,j)
            count+=1
    print(f"Verified {count} chord samples and {N} boundary points.")
    print(f"Excluded graph for all uniform perturbations <= {eps}.")
    print("Vertex distance threshold",margin)

if __name__=='__main__':
    check_barrier()
