"""Opposite-arm spiral estimates with rigorous integer interval arithmetic.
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


w=box(5)
t=box(1)/2
q=mul((-exp(-t),box(0)),cis(-w*t))
x,y=q
assert box('.485')<x<box('.487')
assert box('.362')<y<box('.364')
assert x>norm2(q) and y>0
a=(1-y,x-1)
b=(x-y,x+y-1)
assert norm2(b)<box('.2').sq()<box('.6').sq()<norm2(q)
for z in (a,b):
 assert z[0]>0 and z[1]<0 and norm2(z)<1
 # Check a narrow angular sector strictly contained in the desired phase interval.
 center,width = (box(1)/2,box('.6')) if z is a else (box(1),box('.4'))
 assert signs(z,-center,width)==1
assert -5*log(norm2(a))/2<PI
# Explicit constants. atan(5/2) > 1.19 follows from monotonicity of tangent.
ang=box('1.19')
co,si=cis(ang)
assert 2*si<5*co
assert exp(-PI/5)<box('.534')
assert 25*exp(-4*ang/5)<29*box('.577').sq()
xp=box('1.15')
u=mul((exp(-xp),box(0)),cis(-5*xp/2))
assert norm2((1+u[0],u[1]))<box('.701').sq()
print('Opposite-arm constants, diameter example, b=5 eligible phase intervals verified.')

# Faster opposite-arm example. One revolution of a blocked loop. Units 1/1000.
LOOP=[(0,720),(130,840),(395,580),(405,60),(601,85),
      (600,274),(582,396),(798,713),(1000,720)]
V=sqrt(26)
L=V*2+PI
assert L<box('13.35')
def divpos(a,b):
    assert a.lo>=0 and b.lo>0
    return B(a.lo*D//b.hi,-((-a.hi*D)//b.lo))
def gamma(s):
    # At a single rational parameter, using normalized arclength.
    h=s%1
    if h==0: return box(0),box(0)
    d=L*min(h,1-h)
    if d<V:
        r=divpos(d,V)
        return mul(((1 if h<=F(1,2) else -1)*r,box(0)),cis(5*log(r)))
    assert d>V
    return cis(L*h-V)
def outside(z):
    u=norm2(z)
    if u>1: return True
    if u.lo<=0: return False
    # Untwist into upper half-disk. A strictly negative imaginary part suffices.
    return mul(z,cis(-5*log(u)/2))[1]<0
def blocked(a,b):
    m=(a[0]+b[0])/2
    g=(a[1]+b[1])/2
    dm=(a[0]-b[0])/2
    dg=(a[1]-b[1])/2
    def enclose(t,dt):
        h=box(F('13.35')*abs(dt)).hi
        e=B(-h,h)
        return tuple(x+e for x in gamma(t))
    p,q=enclose(m-g/2,dm-dg/2),enclose(m+g/2,dm+dg/2)
    j=p[1]-q[1],q[0]-p[0]
    return any(outside((x+j[0],y+j[1])) for x,y in (p,q))
def testloop():
    assert LOOP[-1]==(LOOP[0][0]+1000,LOOP[0][1])
    assert all(0<g<1000 for m,g in LOOP)
    k=[(F(m,1000),F(g,1000)) for m,g in LOOP]
    parts=[(a,b,0) for a,b in zip(k,k[1:])]
    accepted=depth=0
    while parts:
        a,b,n=parts.pop()
        if blocked(a,b):
            accepted+=1; depth=max(n,depth)
            continue
        assert n<21,(a,b,n)
        m=tuple((x+y)/2 for x,y in zip(a,b))
        parts.extend([(a,m,n+1),(m,b,n+1)])
    print("Loop certified over",accepted,"closed subintervals, maximum depth",depth)
testloop()

# Nine-vertex counterexample. Coordinates are exact rationals.
ZERO=(F(0),F(0))
def pt(a,b):return F(a),F(b)
poly=[pt(-1,-1),pt('1/4','1/4'),pt('3/2',-1),pt('3/2','-1/2'),
      pt(1,0),pt(2,1),pt(2,2),pt(0,1),pt(-1,'3/2')]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def orient(a,b,c):return cross(sub(b,a),sub(c,a))
def apart(a,b,c,d):
    return (orient(a,b,c)*orient(a,b,d)>0 or orient(c,d,a)*orient(c,d,b)>0 or
            any(max(a[i],b[i])<min(c[i],d[i]) or max(c[i],d[i])<min(a[i],b[i]) for i in (0,1)))
edges=list(zip(poly,poly[1:]+poly[:1]))
def cls(p):
    w=0
    for a,b in edges:
        det=orient(a,b,p)
        if det==0 and all(min(i,j)<=h<=max(i,j) for i,j,h in zip(a,b,p)):
            return 0
        if a[1]<=p[1]<b[1] and det>0:w+=1
        if b[1]<=p[1]<a[1] and det<0:w-=1
    assert w in (0,1)
    return 2*w-1
def chord(u,v):
    P=(u,u); Q=(1+abs(v),v)
    R=(2*u-v,1+abs(v)); S=(1+abs(v)-v+u,1+v+abs(v)-u)
    j=(u-v,1+abs(v)-u)
    assert sub(R,P)==sub(S,Q)==j
    return P,Q,R,S
def check_segment(a,b,status):
    # Split at all intersections with polygon edges, including collinear overlaps.
    cuts={F(0),F(1)}
    z=sub(b,a)
    if z==ZERO:
        assert cls(a)==status
        return
    for c,d in edges:
        h=sub(d,c)
        if cross(z,h):
            t=cross(sub(c,a),h)/cross(z,h)
            s=cross(sub(c,a),z)/cross(z,h)
            if 0<=t<=1 and 0<=s<=1:cuts.add(t)
        elif orient(a,b,c)==0:
            j=int(z[0]==0)
            for v in (c,d):
                t=(v[j]-a[j])/z[j]
                if 0<t<1:cuts.add(t)
    a0=sorted(cuts)
    for l,r in zip(a0,a0[1:]):
        for t in (l,(l+r)/2,r):
            p=(a[0]+t*z[0],a[1]+t*z[1])
            want=status if not callable(status) else status(t)
            assert cls(p)==want,(p,want,cls(p))
def check_pinch():
    assert sum(cross(a,b) for a,b in edges)>0
    n=len(edges)
    for i,(a,b) in enumerate(edges):
        assert a!=b and orient(a,b,edges[(i+1)%n][1])!=0
        for j,(c,d) in enumerate(edges):
            if 1<j-i<n-1: assert apart(a,b,c,d)
    f=F
    p=chord(0,0)
    assert [cls(z) for z in p]==[0,0,0,1]
    for end in [f('-1/10'),f('1/10')]:
        q=chord(end,0)
        for i,s in enumerate([0,0,lambda t: 0 if t==0 else 1,1]):check_segment(p[i],q[i],s)
    # Boundary of the trapping rectangle. At the extra contact on the bottom
    # edge of the parameter box, the other corner is strictly exterior.
    for u in (0,-1):
        for v in (f('-1/2'),f(1)):
            check_segment(chord(u,0)[2],chord(u,v)[2],
                          lambda t: 0 if (u==0 and t==0) else -1)
    check_segment(chord(-1,1)[2],chord(0,1)[2],-1)
    check_segment(chord(-1,f('-1/2'))[2],chord(0,f('-1/2'))[2],
                  lambda t: 0 if t==f('1/4') else -1)
    assert cls(chord(f('-3/4'),f('-1/2'))[3])==-1
    for h in (f(1,100),f(1,10**6)):
        p,q=chord(3*h/2,h),chord(h/2,-h)
        assert p[2]==q[2] and cls(p[2])==0
        assert cls(p[3])==cls(q[3])==1
        assert sub(p[1],q[1])==(0,2*h) and sub(p[0],q[0])==(h,h)
    print('Polygon verified. Both branches strict except at one shared contact.')
    print('All four walls verified. Their only weak chord is that contact.')
check_pinch()

# Forward arm family on the SAME b=5 spiral. Normalize Q to 1.
p=mul((exp(box('-.05')),box(0)),cis(box('-.25')))
x,y=p
for z in ((x+y,y+1-x),(1+y,1-x)):
    assert norm2(z)<box('.80').sq()
    assert signs(z,-box('1.5'),box('.4'))==1
assert exp(box('-.05'))*cis(box('.25'))[0]>box('.90')
print('Same moving first endpoint, opposite gap limits and matching winding checks passed.')
