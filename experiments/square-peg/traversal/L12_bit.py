"""Check a false splice on a single spiral and the control on a polygon.
Run with python3 -I L12_bit.py, assertions on. Standard library only.
Uses the fixed-point enclosures and separator from L12_joint.py.
"""
from fractions import Fraction as F
from math import factorial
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

Z = (box(".77"),box("-.05"))
EPS = box(".01")
ERRC = box(".03415")
HOLE = box(".017")


def minus(a,b):return a[0]-b[0],a[1]-b[1]


def add(a,b):return a[0]+b[0],a[1]+b[1]
pieces=('out','cap','in')

@lru_cache(None)
def packet(a,l,r):
    """Center and upper radius for a whole closed parameter interval."""
    h=(l+r)/2
    p=point(a,box(h))
    v=tuple(B(x.lo,x.lo) for x in p)
    speed={'cap':box('.711'),'out':box('2.693'),'in':box('2.095')}[a]
    width=B(0,sum(x.hi-x.lo for x in p))
    return v,(box((r-l)/2)*speed+width).hi


def safe(z,radius):
    # Entire closed disk misses the boundary by descending its curve pieces.
    x,y=z[0].lo,z[1].lo
    todo=[(a,F(0),F(1),0) for a in pieces]
    while todo:
        a,l,r,k=todo.pop()
        p,u=packet(a,l,r)
        d=(x-p[0].lo)**2+(y-p[1].lo)**2
        if d>(radius+u)**2:continue
        if (u<=radius and d<=(radius-u)**2) or k>=17:return False
        mid=(l+r)/2
        todo.extend(((a,l,mid,k+1),(a,mid,r,k+1)))
    return True


def exterior(z,rad):return outside(z) and safe(z,rad)


def misses_at(a,b,rad):
    # Lower grid coordinates. The radius includes four grid units for
    # rounding the half-step apex and the fixed observer.
    x,y=Z[0].lo-a[0].lo,Z[1].lo-a[1].lo
    v,w=b[0].lo-a[0].lo,b[1].lo-a[1].lo
    n=v*v+w*w
    k=x*v+y*w
    if k<=0:return x*x+y*y>rad**2
    if k>=n:return (x-v)**2+(y-w)**2>rad**2
    return (x*w-y*v)**2>rad**2*n


def verify(a,b):
    """Split until the connector misses the disk or one corner is exterior."""
    todo=[(F(0),F(1),F(0),F(1),0)]
    n,m,xmax=0,0,0
    while todo:
        l,r,x,y,k=todo.pop()
        p,f=packet(a,l,r)
        q,h=packet(b,x,y)
        n+=1
        j=(p[1]-q[1],q[0]-p[0])
        u=(p[0]+j[0]/2,p[1]+j[1]/2)
        rad=(HOLE.hi+max((1119*f+500*h+999)//1000,h)+4)
        if misses_at(p,u,rad) and misses_at(u,q,rad):
            m+=1
            continue
        if exterior(add(p,j),ERRC.hi+(1415*f+999)//1000+h) or exterior(add(q,j),ERRC.hi+(1415*h+999)//1000+f):continue
        assert k<40,(a,b,float(l),float(x),p,q)
        xmax=max(k+1,xmax)
        if f>=h:
            mid=(l+r)/2
            todo.extend([(l,mid,x,y,k+1),(mid,r,x,y,k+1)])
        else:
            mid=(x+y)/2
            todo.extend([(l,r,x,mid,k+1),(l,r,mid,y,k+1)])
    print(f"{a:4} {b:4} {n:5} {m:5} {(n+1)//2-m:5} {xmax:4}")
    return n,m,(n+1)//2-m

def spiral():
    # Cap has strictly increasing phase and lies on a support line.
    assert c[1]-w*(norm2(c)-c[0]) > 0
    assert exp(box('-.30'))<box('.75')
    assert 202*F(3,4)**2<121
    assert norm2(minus(c,(box(1),box(0)))) < box('.711').sq()
    assert 1+w.sq()<box('2.693').sq()
    assert (1+w.sq())*norm2(c)<box('2.095').sq()
    assert F(1415,1000)**2>2 and F(1119,1000)**2>F(5,4)
    assert F(3415,1000)*F(1,100)==F('0.03415')
    assert F(1619,1000)*F(1,100)<F('0.017')
    # Ordered angles after the radial twist. The cap radius decreases to u=1/2.
    mid=cap(box(1)/2)
    def rotated(z):
        return mul(z,cis(-w*log(norm2(z))/2))
    a,b=rotated(Z),rotated(mid)
    assert a[0]>0 and a[1]>0 and b[0]>0 and b[1]>0
    assert a[0]*b[1]>a[1]*b[0]
    assert norm2(Z)<norm2(mid) and c[0]-1+norm2(minus(c,(box(1),box(0))))/2<0
    assert safe(Z,EPS.hi+2)
    for corner in ((box('.45'),box('-.45')),(box(0),box('.1'))):
        assert signs(corner,-phi/2,phi)==1 and norm2(corner)<box('.64').sq()
    assert box('.77').sq()*norm2((c[0]-1,c[1]))<c[1].sq()
    # Second (through-tip) family. Divide by P=c U(s).
    a=exp(-2)*10/11
    q=mul((a,-a),cis(box(-5)))
    x,y=q
    assert box('.15')<x<box('.16') and box('.08')<y<box('.09')
    assert norm2(q)<box('.18').sq()
    for u in ((1-y,x-1),(x-y,y+x-1)):
        assert u[0]>0 and u[1]<box('-.75')
        rr=norm2(u)
        assert box('.75').sq()<rr<box('1.26').sq()
        assert rr*norm2(c)*exp(-2)<box('.77').sq()
        # Unwrapped angle phi + arg(u) - w log|u| belongs to (-pi,pi).
        assert phi-PI/2-w*log(rr)/2 > -PI and phi-w*log(rr)/2 < PI
        assert signs(u,phi/2,phi)==1
    # Length test. Longer low-gap family starts at s=0.
    a=exp(box('-1.7'))*10/11
    q=mul((a,-a),cis(box('-4.25')))
    x,y=q
    assert norm2(q)<box('.235').sq()
    assert norm2(c)*norm2((x-1,y))>box('.74').sq()
    R,S=(1-y,x-1),(x-y,y+x-1)
    assert R[1]<box('-.70') and S[1]<box('-.70')
    arm1,arm2=mul(c,R),mul(c,S)
    assert signs(arm1,-phi/2,phi)==signs(arm2,-phi/2,phi)==1
    early=cap(box('.075'))
    a,b=rotated(arm1),rotated(early)
    assert a[0]>0 and a[1]>0 and b[0]>0 and b[1]>0
    assert a[0]*b[1]>b[0]*a[1]
    assert norm2(arm1)<box('.941').sq()<box('.967').sq()<norm2(early)
    assert norm2(arm2)<box('.56').sq()
    # atan(2.5)>1.18, so max exp(-r) sin(2.5r) is below .60.
    ca,sa=cis(box('1.18'))
    assert ca>0 and sa<w*ca
    assert exp(box('-.944'))*w.sq()<box('.6').sq()*(1+w.sq())
    print("P    Q    total  miss   out  max split depth")
    tally=[verify(a,b) for a in pieces for b in pieces]
    totals=tuple(map(sum,zip(*tally)))
    assert totals==(1549,462,317)
    print("Spiral certificate",totals,"for matched perturbations <= 1/100.")

# Exact polygon calculations below have no dependency on the spiral test.


def cross(p,q):
    return p[0]*q[1]-p[1]*q[0]

def side(a,b,p):
    return cross(minus(b,a),minus(p,a))

def on(a,b,p):
    return side(a,b,p)==0 and all(min(x,y)<=u<=max(x,y) for x,y,u in zip(a,b,p))

def edges(poly):
    return list(zip(poly,poly[1:]+poly[:1]))

def separate(a,b,c,d):
    return (side(a,b,c)*side(a,b,d)>0 or side(c,d,a)*side(c,d,b)>0 or any(
        max(a[k],b[k])<min(c[k],d[k]) or max(c[k],d[k])<min(a[k],b[k])
        for k in range(2)))

def jordan(poly):
    e=edges(poly)
    assert sum(cross(a,b) for a,b in e)>0
    for j,(a,b) in enumerate(e):
        assert a!=b
        c=e[(j+1)%len(e)][1]
        assert not on(a,b,c) and not on(b,c,a)
        for k,(c,d) in enumerate(e):
            if 1<k-j<len(e)-1:assert separate(a,b,c,d)

def wind(poly,p=(0,0)):
    n=0
    for a,b in edges(poly):
        assert not on(a,b,p)
        if a[1]<=p[1]<b[1] and side(a,b,p)>0:n+=1
        if b[1]<=p[1]<a[1] and side(a,b,p)<0:n-=1
    return n

def model(N):
    e=F(1,4)
    d=F(1,4*(N+1))
    # Each entry gives P_y, Q_x, Q_y.
    rows=[(-1,-e,2),(1,-2,2),(1,-2,-2),(1,2,-2)]
    tips=[]
    for j in range(1,N+1):
        v=4*j*d
        if j%2:
            part=[(v,0,0),(v+d/2,d/2,d),(v+d,d,d)]
            tips.append((-7-v,11))
        else:
            part=[(v-d,-2*d,-d),(v-d/2,-d,0),(v,0,0)]
            tips.append((3-v,10+v))
        for u,t,h in part:
            rows.append((1+t,2-h,u))
        # Between successive pairs put an interior point, even when
        # two consecutive knots lie on the same supporting line.
        if j<N:rows.append((1,2-d,v+2*d))
    rows.extend([(1,2,2),(1,e,2)])
    # A strict intervening knot after the final return.
    rows.insert(-2,(1,2-d,F(3,2)))
    rows.insert(4,(1,2-d,-1))
    states=[]
    for f,x,y in rows:
        p,q=(-8,f),(x,y)
        jt=(f-y,x+8)
        states.append((p,q,add(p,jt),add(q,jt)))
    roof=[(6,13)]
    for x,y in sorted(tips,reverse=True):
        roof.extend([(x+d,13),(x,y),(x-d,13)])
    roof.append((-13,13))
    poly=[(-8,-2),(-6,-2),(-6,3),(-e,3)]+[s[1] for s in states]+[(e,3),(6,3)]+roof+[(-13,3),(-8,3)]
    return poly,roof,states,tips

def check_tail(poly,states):
    # Start at the first configuration and shrink toward gap zero.
    e=F(1,4)
    knots=[((-8,-1),(-e,2)),((-8,-2),(-e,2)),((-6,-2),(-e,2)),
           ((-6,3),(-e,2)),((-6,3),(-e,3))]
    assert knots[0]==states[0][:2]
    coords=[]
    for p,q in knots:
        d=minus(q,p)
        j=-d[1],d[0]
        coords.append((add(p,j),add(q,j)))
    for a,b in zip(coords,coords[1:]):
        for r,s in zip(a,b):
            assert wind(poly,r)==wind(poly,s)==1
            assert all(separate(r,s,x,y) for x,y in edges(poly))
    # The final slide is along a single bottom edge. Both upper corners
    # stay in [-6,-1/4] times (3,8.75], inside the body.
    assert all(3<t[1]<=F(35,4) for t in coords[-1])
    assert ((-6,3),(-e,3)) in edges(poly)

def polygon(N):
    poly,roof,states,tips=model(N)
    jordan(poly)
    assert wind(poly)==wind(poly,(0,1))==1
    check_tail(poly,states)
    actual=[]
    for t,(p,q,r,s) in enumerate(states):
        assert on((-8,-2),(-8,3),p)
        assert -13<r[0]<-4 and 3<r[1]<=11
        assert -5<=s[0]<6 and 3<s[1]<=12 and sum(s)<=13
        assert r!=s
        for col,u in enumerate((r,s)):
            if u in tips:actual.append((t,col,u))
    # On each time segment y_R<=11 and x_S+y_S<=13.
    # In a notched zone only a tip on its own support can touch.
    # Test entire segments even when one is parallel to that support.
    for i in (2,3):
        for a,b in zip(states,states[1:]):
            for v in tips:
                if on(a[i],b[i],v):assert a[i]!=b[i] and v in (a[i],b[i])
    assert len(actual)==2*N
    for j,tip in enumerate(tips):
        t,k,u=actual[2*j]
        l,h,v=actual[2*j+1]
        assert k==h==j%2 and l==t+2 and u==v==tip
        dp=minus(states[l][0],states[t][0])
        dq=minus(states[l][1],states[t][1])
        assert dp!=(0,0) and dq!=(0,0)
        if k==0:assert dq==(dp[0]-dp[1],dp[0]+dp[1])
        else:assert dp==(dq[0]+dq[1],dq[1]-dq[0])
    for st in [states[0],states[-1]]:
        p,q=st[:2]
        assert (4*q[0],4*q[1])==(p[1],-p[0])
        assert sum(x*x for x in minus(q,p))==F(1105,16)
    # The ratio Q/P is a closed path. Closing Q and P separately with
    # their straight returns changes its angle by equal cancelling terms.
    assert wind([st[1] for st in states])==1
    assert wind([st[0] for st in states])==0
    print("Polygon",N,"pairs,",len(actual),"separate contact times, phase degree 1.")

one=(box(1),box(0))
def turn(a):return -a[1],a[0]
def scale(t,a):return t*a[0],t*a[1]
def reciprocal(a):
    a=box(a)
    assert a.lo>0
    return B(D**2//a.hi,-((-D**2)//a.lo))
def div(a,b):
    return scale(reciprocal(norm2(b)),mul(a,(b[0],-b[1])))
def modulus(a):
    return exp(log(norm2(a))/2)
def U(r):
    return scale(exp(-r),cis(-w*r))
def inside(a):
    assert signs(a,-phi/2,phi)==1
def bound(x,l,r):
    assert box(l)<x<box(r),(l,r,x)
def show(name,a):
    print(name,*(format(float(F(x.lo+x.hi,2*D)),'.10f') for x in a))

def false_join():
    k,h=box('1.75'),box('.03')
    a,b=c,U(k)
    C=mul(c,U(h))
    d,e=minus(b,a),minus(C,one)
    m,n=modulus(d),modulus(e)
    J=one[0],w
    speed=modulus(J)
    L=speed*(1+modulus(c))+modulus(minus(one,c))
    A,B0=modulus(c)+modulus(b),1+modulus(C)
    r=log(m)-log(n)
    f=exp(-r)
    Y=f*A+B0
    t=log(speed*Y)-log(L)
    s=t+r
    l=m*exp(-s)
    g=f*A*reciprocal(Y)
    bound(s,'.34691','.34692')
    bound(t,'.24822','.24823')
    bound(l,'.50879','.50880')
    bound(g,'.32944','.32945')
    p,q=mul(U(s),a),mul(U(s),b)
    P,Q=U(t),mul(U(t),C)
    v=div(mul(U(r),d),e)
    assert v[1]>0
    # Check arg(v) in (67.30,67.31) degrees by oriented tests.
    assert cross(cis(PI*box('67.30')/180),v)>0
    assert cross(v,cis(PI*box('67.31')/180))>0
    W=div(minus(mul(U(r),a),v),minus(one,v))
    Zlo=div(W,U(r))
    z=mul(U(t),W)
    inside(W)
    assert modulus(W)<box('.55')
    bound(z[0],'.28439','.28440')
    bound(z[1],'-.31449','-.31448')
    reading=div(minus(W,one),e)
    bound(reading[0],'.33754','.33755')
    bound(reading[1],'.65955','.65956')
    # Eligibility of each entire tail and normalized windings.
    R,S=add(a,turn(d)),add(b,turn(d))
    V,X=add(one,turn(e)),add(C,turn(e))
    for y in (R,S,V,X):inside(y)
    for y in (V,X):
        assert modulus(y)<box('.67')
    assert C[1]>box('.75')*n and modulus(C)>box('.75')
    assert C[0]>0 and C[1]>0 and w*h<PI/4
    # Low normalized loop divided by c. Its two arms are U and (b/c)U.
    assert modulus(div(b,a))<box('.23') and b[1]>box('.16')
    for y in (R,S):
        assert div(y,a)[1]<box('-.70')
        assert y[0]>0 and y[1]<0
        bound(modulus(y),'.50','1')
        assert exp(-s)*modulus(y)<box('.67')
    # The radial contraction of the entire low loop misses Zlo.
    assert modulus(c)*exp(box('-.28'))<box('.59')
    assert PI/4-w*box('.28')>box('.08')
    assert box('.02')<box('.59')*box('.08')
    assert Zlo[0]>box('.59') and 0<Zlo[1]<box('.02')
    bound(modulus(Zlo),'.5','1')
    assert exp(-s)<box('.71')
    assert modulus(R)>box('.9')
    # Positions stay distinct under the rotation.
    assert norm2(minus(q,Q))>box('.52').sq()
    assert w*log(box(2))<PI
    # High upper connector lives in radius < .67. Low upper connector
    # stays below zero while both base endpoints are above .16.
    # Local chart orientation for independent increasing arm parameters.
    for x,y,lo,hi in ((p,q,'.0064','.0065'),(P,Q,'.1663','.1665')):
        A1=mul(minus(one,reading),x)
        A2=mul(reading,y)
        bound(cross(A1,A2),lo,hi)
        assert x[0]>0 and x[1]<0 and y[0]>0 and y[1]>0
        assert y[0]<x[0]
    # Derivative of the observer (k,h) -> z with BOTH equalities imposed.
    # r=log(m/n), Y=exp(-r)A+B0, t=log(speed*Y/L).
    dz=[]
    for dk,dh in [(1,0),(0,1)]:
        dd=scale(-dk,mul(J,b))
        de=scale(-dh,mul(J,C))
        dr=div(dd,d)[0]-div(de,e)[0]
        dY=-f*(dr*A+dk*modulus(b))-dh*modulus(C)
        dt=dY*reciprocal(Y)
        dv=mul(v,minus(minus(div(dd,d),div(de,e)),scale(dr,J)))
        dUa=scale(-dr,mul(J,mul(U(r),a)))
        dW=div(add(dUa,mul(dv,minus(W,one))),minus(one,v))
        dz.append(mul(U(t),minus(dW,scale(dt,mul(J,W)))))
    jac=cross(*dz)
    bound(jac,'-.623','-.622')
    show('s, t, side, gap:',(s,t,l,g))
    for name,pair in [('low P',p),('low Q',q),('high P',P),('high Q',Q),
                      ('observer',z),('common frame',reading),('rotation',v),
                      ('dz/dk',dz[0]),('dz/dh',dz[1]),('observer determinant',(jac,))]:
        show(name,pair)
    print('False join bounds and local orientation passed.')

def control():
    for n in (0,1,2,7,16,32):
        polygon(n)
        poly,_,states,_=model(n)
        # In this orientation each forward path runs from P through
        # vertex 0, ending at Q. Closing by Q -> P adds +pi/2.
        for j,k in ((0,0),(-1,1)):
            p,q=states[j][:2]
            assert wind([p]+poly[:poly.index(q)+1])==k
    print('Forward arc differences are -pi/2 and 3pi/2.')


def near_tip():
    """Retaining w and the full lifted angle fails on an entire region."""
    k=box('1.7')
    b=U(k)
    m=div(minus(b,c),minus(c,one))
    R=add(c,turn(minus(b,c)))
    S=add(b,turn(minus(b,c)))
    for y in (R,S):
        inside(y)
        assert y[1]<0 and y[0]>0 and div(y,c)[1]<box('-.70')
        bound(modulus(y),'.5','1')
    assert b[1]>0 and modulus(div(b,c))<box('.235')
    assert w*log(box(2))<PI
    assert exp(box('-.3'))<box('.75')
    # For the near-tip variant push the two added vertices inward
    # at constant untwisted phase before joining them.
    for y in (R,S):
        a=mul(y,U(box('.30')))
        assert a[1]<0 and modulus(a)<box('.70')
        assert PI/2+w*box('.3')<PI
    left,right=box('.1'),box('.31')
    def zn(x):
        u=U(x)
        return div(mul(u,minus(c,m)),minus(one,mul(u,m)))
    p,q=zn(left),zn(right)
    # For positive Re and negative Im, .52 < abs < .77, raw T is
    # in (-pi/2, 2.5 log(1/.52)) with upper end < pi.
    assert -w*log(box('.52'))<PI
    assert mul(p,cis(-phi-w*log(norm2(p))/2))[1]>0
    assert mul(q,cis(-w*log(norm2(q))/2))[1]<0
    # Cover a closed interval, including all interior points.
    N=1024
    for j in range(N):
        x=left+(right-left)*B(j*D,(j+1)*D)/N
        z=zn(x)
        assert z[0]>0 and z[1]<0
        assert norm2(z)>box('.52').sq() and norm2(z)<box('.77').sq()
        assert mul(c,U(x))[1]>0 and U(k+x)[1]>0
        marker=mul(R,U(x+box('.2')))
        assert marker[0]>0 and marker[1]<0
        bound(modulus(marker),'.5','.71')
    print('All interior observers up to radius .52:',N,'closed boxes passed.')

if __name__=='__main__':
    near_tip()
    false_join()
    control()
    spiral()
