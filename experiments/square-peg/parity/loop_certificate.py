"""Cover a full paired sweep by open half-planes, then count quarter turns.
Python 3.10 or later, only standard library modules.
Elementary interval arithmetic using fixed-point integers with outward rounding.
"""
from math import isqrt
from fractions import Fraction as Q
import csv

if not __debug__:
    raise RuntimeError("Run without -O so all checks are enabled.")

U=10**48
class I:
    __slots__='a','b'
    def __init__(self,a,b=None):
        self.a,self.b=(a*U,a*U) if b is None else (a,b)
    @staticmethod
    def to(x): return x if isinstance(x,I) else I(x)
    def __neg__(x): return I(-x.b,-x.a)
    def __add__(x,y):
        y=I.to(y)
        return I(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __sub__(x,y): return x+(-y)
    def __rsub__(x,y): return y+(-x)
    def __mul__(x,y):
        if isinstance(y,int) and y>=0:return I(x.a*y,x.b*y)
        y=I.to(y)
        v=(x.a*y.a,x.a*y.b,x.b*y.a,x.b*y.b)
        return I(min(v)//U,-(-max(v)//U))
    __rmul__=__mul__
    def __truediv__(x,y):
        if isinstance(y,int) and y>0:return I(x.a//y,-(-x.b//y))
        y=I.to(y)
        assert y.a>0
        return x*I(U*U//y.b,-(-U*U//y.a))
    def sqrt(x):
        assert x.a>=0
        return I(isqrt(x.a*U),isqrt(x.b*U)+1)
    def max(x,y):return I(max(x.a,y.a),max(x.b,y.b))
    def mid(x):return (x.a+x.b)//2

def atan_inv(d):
    # Alternating series for atan(1/d), remainder <= d^-71 / 71.
    assert d>=5 and 71*d**71>U
    return sum(I((-1)**k)/((2*k+1)*d**(2*k+1)) for k in range(35))+I(-1,1)
PI=16*atan_inv(5)-4*atan_inv(239)
def log_near(x):
    # |v|<=0.34. Tail at 2*sum_{k>=48} v^(2k+1)/(2k+1) < 10^-44.
    v=(x-1)/(x+1)
    assert max(-v.a,v.b)*100<=34*U
    w=v*v
    h=I(0)
    for k in range(47,-1,-1):
        h=h*w+I(1)/(2*k+1)
    return 2*v*h+I(-10000,10000)
LN2=log_near(I(2))
def log(x):
    assert x.a>0
    n=0
    while x.mid()<U:
        n-=1;x=x*2
    while x.mid()>=2*U:
        n+=1;x=x/2
    return log_near(x)+n*LN2

def cis(x):
    x=x-2*PI*((x.mid()+PI.mid())//(2*PI.mid()))
    assert max(-x.a,x.b)<4*U
    # Taylor through degree 64 for cos and 65 for sin, |remainder| <= 4^65/65! < 10^-48
    w=-x*x
    r,s=I(1),I(1)
    for k in range(32,0,-1):
        r=1+w*r/(2*k*(2*k-1))
        s=1+w*s/((2*k+1)*(2*k))
    return r+I(-1,1),s*x+I(-1,1)
SQ=I(2).sqrt()
C=PI/(2*LN2)
L=(1+C*C).sqrt()
T=2*L+PI/2
P=L/T
assert (T*(1+SQ)*(1+(L+I(1)/SQ)*(L+I(1)/SQ)).sqrt()).b<54*U

def arc(t):
    u=t%1; v=min(u,1-u)
    if v==0:return I(0),I(0)
    y=I(v.numerator)/v.denominator
    if y.a>P.b:
        return cis(T*(I(u.numerator)/u.denominator)-L)
    assert y.b<P.a
    r=y/P;x,y=cis(C*log(r));x,y=x*r,y*r
    return (x,y) if u< Q(1,2) else (-y,x)
def f(x,y):
    q=x*x+y*y
    if q.a<=0:
        # Uniform radial bound near the origin
        b=2*isqrt(max(0,q.b)*U)+2
        assert b<U//2
        return I(-b,b)
    r=q.sqrt()
    a,b=cis(C*log(r)+PI/4)
    return (r-1).max(r/SQ-x*a-y*b)
def pair(t,d):
    x,y=arc(t);z,w=arc(t+d)
    return f(x+y-w,y+z-x),f(z+y-w,w+z-x)
def steps(d,margin):
    def cover(n,h):
        assert h<22
        m=2**(h+1)
        x,y=pair(Q(2*n+1,m),d)
        a=[x.a,y.a,-x.b,-y.b]
        j=a.index(max(a))
        if Q(a[j],U)>Q(54,m)+margin:
            yield (n,h,j)
        else:
            yield from cover(2*n,h+1)
            yield from cover(2*n+1,h+1)
    return list(cover(0,0))

def sweep(d,margin):
    cells=steps(d,margin)
    a=[i[2] for i in cells]
    turns=[(v-u+1)%4-1 for u,v in zip(a,a[1:]+a[:1])]
    assert 2 not in turns and sum(turns)%4==0
    k=sum(turns)//4
    print('offset',d,'margin >',margin,'pieces',len(a),'max depth',max(h for n,h,j in cells),'winding',k,'selected parity',(k+1)%2)
    return k,cells
if __name__=='__main__':
    with open('loop_cells.csv','w',newline='') as f_csv:
        writer=csv.writer(f_csv)
        writer.writerow(['offset','n','h','half_plane'])
        for d,e in [(Q(1,3),Q(1,100)),(Q(3,10),Q(1,400)),(Q(7,25),Q(1,5000))]:
            k,cells=sweep(d,e)
            writer.writerows((str(d),n,h,['x+','y+','x-','y-'][j]) for n,h,j in cells)
