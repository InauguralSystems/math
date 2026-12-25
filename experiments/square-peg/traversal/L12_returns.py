"""L12 return and separator checks with rigorous integer interval arithmetic.
Use Python 3.10+ without -O. No third-party packages.
Interval arithmetic and loop from the earlier L12 boundary experiment.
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
    # Prove that an extra independent perturbation of 1e-7 in each
    # corner coordinate does not land in the old closed domain.
    pad=box("0.0000001").hi
    e=B(-pad,pad)
    return any(outside((x+j[0]+e,y+j[1]+e)) for x,y in (p,q))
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

# Argument enclosures use the principal branch. Confirm each target arc by
# projection onto a cone centered at its midpoint. Check the quadrant of the
# unrotated vector and that [l,h] + (5/2)log(|z|^2) lies inside (-pi,pi).
def idx(x,v):
    return B(box(x).lo,box(v).hi)
def ratio(a,b):
    x,y=a
    den=norm2(b)
    assert den>0
    inv=B((D*D)//den.hi,-((-D*D)//den.lo))
    return mul(mul(a,(b[0],-b[1])),(inv,box(0)))
def corners(q):
    x,y=q
    return (1-y,x-1),(x-y,x+y-1)
def point(sig,t):
    return mul((sig*exp(-t),box(0)),cis(-5*t))
def certify(z,lo,hi):
    lo,hi=box(lo),box(hi)
    assert lo < hi and hi-lo<PI
    assert signs(z,-(hi+lo)/2,hi-lo)==1
    shift=5*log(norm2(z))/2
    assert lo+shift > -PI and hi+shift < PI
def opposite(sig,t):
    return corners(point(sig,box(t)))
def validate():
    window=[
     (1,'-.258','-.240','-.209',
      [('-.051','-.049','2.202','2.205'),('.90','.92','2.56','2.57'),('3.00','3.01','3.15','3.16')],
      [('-.2570','-.2569'),('-.2098','-.2097')]),
     (-1,'.406','.408','.410',
      [('-.009','-.007','2.88','2.90'),('.014','.016','3.04','3.05'),('.038','.039','3.20','3.21')],
      [('.4066','.4067'),('.4092','.4093')])]
    for sig,l,b,h,test,roots in window:
        print('Gap to',int(sig<0))
        for i in range(128):
            w0,w1=F(l),F(h)
            t=idx(w0+(w1-w0)*i/128,w0+(w1-w0)*(i+1)/128)
            x,y=point(sig,t)
            assert y>x>0
            r,s=corners((x,y))
            assert r[1]<0 and sig*s[1]>0
            assert norm2(r)>box('.25').sq() and norm2(s)>box('.25').sq()
        for t,(a1,a2,b1,b2) in zip([l,b,h],test):
            r,s=opposite(sig,t)
            certify(r,a1,a2)
            certify(s,b1,b2)
            if t==b:
                if sig==1: assert r[0]<0 and s[0]<0 and box('1.2')<PI/2
                else: assert norm2(r)<1 and norm2(s)<1 and 5*box(b)<PI
        for i,(u,v) in enumerate(roots):
            a,c=[(box(1),box(-1)),(box(0),box(-1))][i],[(box(0),box(1)),(box(1),box(1))][i]
            before=opposite(sig,u)[i];after=opposite(sig,v)[i]
            for z,sg in [(before,-1),(after,1)]:
                # Values within 0.1 of desired phase and on strict opposite sides.
                theta=i*PI
                certify(z,theta-box('0.1'),theta+box('0.1'))
                rotated=mul(z,cis(-theta-5*log(norm2(z))/2))
                assert sg*rotated[1]>0
            q=point(sig,idx(u,v))
            z=corners(q)[i]
            A=ratio(a,z);C=ratio(mul(c,q),z)
            assert A[0].sq()>box('.1').sq() and C[0].sq()>box('.1').sq()
            assert C[1].sq()>box('.4').sq()
            assert norm2(z)>box('.28').sq() and norm2(z)<box('.9').sq()
            assert norm2(q)>box('.65').sq() and norm2(q)<box('1.31').sq()
            assert norm2((q[0]-1,q[1]))>box('.1').sq()
            assert norm2((q[0]-z[0],q[1]-z[1]))>box('.1').sq()
            print(' ', 'RS'[i],u,v,'root bracket and local coordinate bounds verified')
validate()

# Exact arithmetic tests for ordered contact gates in a compact band.
# Universal wall bounds and arbitrary closed sets are proved in the note.
def finite_test(n):
    times=[F(2*j-n+1,100*n) for j in range(n)]
    # R and S alternate in both directions.
    for parity in (0,1):
        sets=([2*u for i,u in enumerate(times) if (i+parity)%2==0],
              [u for i,u in enumerate(times) if (i+parity)%2==1])
        def f(k,x):
            return min([F(1)]+[abs(x-y) for y in sets[k]])/4
        def roof(x):
            return min(1+f(0,x),2-x+f(1,x-1))
        def pair(u,v):
            R=(2*u-v,1+2*abs(v))
            S=(1+u+2*abs(v)-v,1-u+2*abs(v)+v)
            return R,S
        def check(u,v,k):
            X,Y=pair(u,v)[::1-2*k]
            assert -1<X[0]<F(3,2) and -1<Y[0]<F(3,2)
            assert X[1]==roof(X[0]) and F(1,4)<Y[1]<roof(Y[0])
            return X
        for i,a in enumerate(times):
            k=(i+parity)%2
            check(a,F(0),k)
            for scale in [10,1000,10**9]:
                x=(2-k)*a+F(1,100*n*scale)
                t=f(k,x)/(2+2*k)
                assert t>0
                up,um=((x+t)/2,(x-t)/2) if k==0 else (x-t,x-3*t)
                assert check(up,t,k)==check(um,-t,k)
                assert up-um==(1+k)*t
                # ΔQ=(0,2t) and ΔP=(up-um,up-um).
        points=[-F(1,100)]+times+[F(1,100)]
        for l,r in zip(points,points[1:]):
            for x,y in pair((l+r)/2,F(0)):
                assert F(1,4)<y<roof(x)
for n in (2,5,12,32):
    finite_test(n)
print('Finite contact examples passed for 2, 5, 12 and 32 gates, both orders.')

# Independent exact polynomial integration of -y dx on the moving arc.
for i in range(101):
    b=F(i,100)
    yy={2:1-(1-b)**2,3:-2*b*(1-b),4:-b*b}
    dx={0:3-2*b,1:4*b}
    area=sum(y*v/(m+n+1) for m,y in yy.items() for n,v in dx.items())
    assert area==b*(15-b)/30
print('101 exact area comparisons passed.')
