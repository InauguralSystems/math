"""Interval tests for the crowded spiral, using real mpmath.iv intervals.
Read the proposed centers from the CSV alongside this script.
The only floating point linear algebra is used to pick the preconditioner.
All tests below re-enclose its actual entries. No assertions may be disabled.
"""
from functools import lru_cache
import csv
from itertools import combinations
from pathlib import Path
from mpmath import iv, mp

if not __debug__:
    raise RuntimeError('Run without -O')
mp.dps=96
iv.dps=74
I=iv.mpf
ZERO=I(0)
UNIT=I([-1,1])
D=I(['1.16649411','1.16649412'])

def mul(a,b):
    x,y=a
    u,v=b
    return x*u-y*v,x*v+y*u

def dif(a,b):
    return a[0]-b[0],a[1]-b[1]

def norm(a):
    return iv.sqrt(a[0]**2+a[1]**2)

def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),ZERO)

def value(x,y):
    """Value and complex derivative as functions of x+iy=4-Log(1-z)."""
    R=iv.sqrt(x*x+y**2)
    u=iv.sqrt((R+x)/2)
    v=y/(2*u)
    h=iv.exp(v/2)/iv.sqrt(iv.sqrt(R))
    theta=-u/2-iv.atan2(y,x)/4
    F=h*iv.cos(theta),h*iv.sin(theta)
    # -1/(4 w) - i/(4 sqrt(w))
    return F,mul(F, (-(x/R+v)/(4*R),(y/R-u)/(4*R)))

def vertex(x,sign,delta,dx):
    h=iv.exp(4-x)
    c=(h+delta/h)/2
    assert c>=0 and c<1
    sn=iv.sqrt(1-c*c)
    y=sign*iv.atan2(sn,c)
    dy=sign*(h-delta/h)/(2*sn)
    W,dW=value(x,y)
    # Return 1-z in place of z for stable chord differences.
    return W,(h*c,-sign*h*sn),mul(dW,(dx,dx*dy))

def residual(P):
    (a,b),(c,d),(e,f),(g,h)=P
    return [a+e-c-g,b+f-d-h,g-a+d-b,h-b-c+a]

def solve_box(row):
    name=row['branch']
    S=row['S']
    if name.startswith('T'):
        k,l=map(int,name[2:-1].split(','))
        K=[0,k,k+l,l]
        signs=[1,1,-1,-1]
        s=I(S)
        d=iv.exp(4-s*s)/s
        def coord(t,j):
            return (s-4*iv.pi*K[j])**2-t,signs[j],I(-1)
    else:
        d=I([0,'1e-300'])
        def coord(t,j):
            assert abs(t)>0
            return 4-iv.ln(2)+t*t,1 if t>0 else -1,2*t
    delta=d*(2-d)
    def evaluate(values):
        P,U,der=[],[],[]
        for j,t in enumerate(values):
            x,sgn,dx=coord(t,j)
            p,u,dw=vertex(x,sgn,delta,dx)
            P.append(p)
            U.append(u)
            der.append(dw)
        cols=[residual([der[j] if j==k else (ZERO,ZERO)
                        for j in range(4)]) for k in range(4)]
        return residual(P),cols,P,U
    center=[I(row[s]) for s in 'ABCD']
    radius=I('1e-21')
    if name=='P1':
        for j,t in enumerate(center):
            x,_,_=coord(t+UNIT*radius,j)
            assert x>I('3.8') and x<I('6.7')
    F,C,_,_=evaluate(center)
    _,J,P,U=evaluate([x+UNIT*radius for x in center])
    mat=mp.matrix([[mp.mpf(v.mid) for v in r] for r in zip(*C)])
    inv=mat**-1
    B=[[I(mp.nstr(inv[i,j],76)) for j in range(4)] for i in range(4)]
    b=max(abs(dot(r,F)).b for r in B)
    L=max(sum(abs(dot(r,col)-int(i==j)).b for j,col in enumerate(J)).b for i,r in enumerate(B))
    assert b+L*radius<radius and L<1,(name,S,b,L)
    assert max(b/radius,L)<I('0.0001')
    # Source order, using the angular coordinate on [0,2 pi).
    # On each half-circle the unsigned angle increases in |1-z|.
    order=[]
    for j in range(4):
        x,sgn,dx=coord(center[j]+UNIT*radius,j)
        order.append((sgn,x))
    def before(j,k):
        s,x=order[j]
        t,y=order[k]
        if s!=t: return s>t
        return x>y if s>0 else x<y
    for i,j in combinations(range(4),2):
        assert before(i,j) or before(j,i)
    # Positive cyclic order allows one wrap, at any label.
    cyclic=sum(before(j, (j+1)%4) for j in range(4)) == 3
    assert cyclic==name.startswith(('P','T'))
    side=norm(dif(P[0],P[1]))
    assert side>0
    lengths=[norm(dif(u,v)) for u,v in combinations(U,2)]
    chord=I([min(x.a for x in lengths), min(x.b for x in lengths)])
    assert chord>0
    half=chord/(2*(1-d))
    m=iv.atan2(half,iv.sqrt(1-half**2))/iv.pi
    def near(x,key,tol):
        assert abs(x/I(row[key])-1)<I(tol),(name,S,key,x)
    near(side,'side','1e-14')
    near(side/D,'side_over_diam_est','1e-8')
    near(m,'min_gap_turns','1e-14')
    near(chord/(2-d),'depth_times_H','1e-14')
    loggap=iv.ln(m)/iv.ln(10)
    assert abs(loggap-I(row['log10_min_gap']))<I('1e-10')
    if name.startswith('T'):
        logH=iv.ln(chord/delta)/iv.ln(10)
        assert abs(logH-I(row['log10_H']))<I('1e-10')
    print(name,S,'PASS, contraction < 0.0001, relative displacement < 0.0001')

@lru_cache(None)
def curve(lo,hi):
    """Boundary parameter t in a dyadic interval confined to one half-axis."""
    assert lo>=0 or hi<=0
    t=I([lo,hi])
    x=4-iv.ln(2)+t**2
    c=iv.exp(-(t**2))
    assert c<=1
    sn=iv.sqrt(1-c**2)
    y=(1 if lo>=0 else -1)*iv.atan2(sn,c)
    f,g=value(x,y)
    yp=I([0,2]) if lo==0 or hi==0 else 2*abs(t)*c/sn
    return f,mul(g,(2*t,yp))

def diameter():
    # Outside [-25,25], use |F| <= exp(pi/(8u))/sqrt(u), u>=25.
    # Every point has u>1.8. This also treats the zero tip.
    def bound(u):
        return iv.exp(iv.pi/(8*u))/iv.sqrt(u)
    assert bound(I(25))+bound(I('1.8'))<I('1.16649411')
    A=curve(0.68797556,0.68797556)[0]
    B=curve(7.72928101,7.72928101)[0]
    assert norm(dif(A,B))>I('1.16649411')
    # Upper bound by subdivision of both parameter intervals. Use the
    # first derivatives of the squared distance near maximizing pairs.
    def check(l,h,a,b,depth):
        assert depth<35
        F,Fp=curve(l,h)
        G,Gp=curve(a,b)
        c=dif(F,G)
        if dot(c,c)<I('1.16649412')**2: return 1
        x,y=(l+h)/2,(a+b)/2
        diff=dif(curve(x,x)[0],curve(y,y)[0])
        top=dot(diff,diff)+abs(dot(c,Fp))*(h-l)+abs(dot(c,Gp))*(b-a)
        if top<I('1.16649412')**2: return 1
        return sum(check(*r,*s,depth+1) for r in [(l,x),(x,h)] for s in [(a,y),(y,b)])
    n=sum(check(i,i+1,j,j+1,0) for i in range(-25,25) for j in range(i,25))
    print('Diameter in',D,'PASS,',n,'terminal boxes')

def main():
    iv.dps=32
    diameter()
    iv.dps=74
    with Path(__file__).with_name('crowded_results.csv').open() as f:
        data=list(csv.DictReader(f))
    expected={(name, 'boundary limit') for name in ('P1','P2','P3','U1','U2','U3','U4','U5')}
    expected.update((name, str(10**k)) for name in ('T(1,1)','T(1,2)','T(2,1)') for k in (4,6,8))
    assert len(data) == len(expected) and {(r['branch'], r['S']) for r in data} == expected
    for row in data:
        solve_box(row)
    old=[row for row in data if row['S']=='boundary limit']
    assert len(old)==8
    for a,b in combinations(old,2):
        assert abs(I(a['side'])-I(b['side']))>I('0.001')
    print('All interval tests passed.')

if __name__=='__main__':
    main()
