"""Uniform contraction for three tip branches on 0 <= h=1/S <= 1e-4.
The analytic series and the Cauchy bounds are explained in the proof note.
"""
from mpmath import iv,mp
from pathlib import Path
import csv

if not __debug__:
    raise RuntimeError('Run without -O')
iv.dps=45
mp.dps=66
I=iv.mpf
C=iv.mpc
i=C(0,1)
one=C(1,0)
zero=C(0,0)
unit=I([-1,1])
flat=unit*I('1e-100')
tail=unit*I('1e-8')
h=I([0,'1e-4'])
N=10

def series(a):
    y=zero
    for x in a[::-1]:
        y=y*C(h)+x
    return y

def divseries(a,b):
    assert b[0]==one
    z=[]
    for n,x in enumerate(a):
        z.append(x-sum((b[j]*z[n-j] for j in range(1,min(n+1,len(b)))),zero))
    return z

def vertex(b,K,s):
    assert abs(b)<60 and 0<=K<38
    Y=s*iv.pi/2
    if K==0:
        assert s==1 and abs(b)<8
        e=iv.exp(-b)
        cdiv=e+flat
        ratio=1/iv.sqrt(1-(h*cdiv)**2)
        ell=-cdiv*I([1,ratio.b])
        db=(e+flat)*ratio
    else:
        assert K>12
        ell=db=flat
    assert abs(ell)<2000 and abs(db)<2000
    # Truncated series in a dummy variable t. The values ell, db,
    # determined by h and b, are held fixed in this series.
    V=[one,C(-2*K),C(K*K-b,Y),C(0,ell)]+[zero]*(N-2)
    U=[one]
    for n in range(1,N+2):
        U.append((V[n]-sum((U[j]*U[n-j] for j in range(1,n)),zero))/2)
    Lp=divseries([V[j]*j for j in range(1,N+1)],V)
    g=[zero]+[-Lp[j-1]/(4*j)-i*U[j+1]/2 for j in range(1,N+1)]
    G=[one]
    for n in range(1,N+1):
        G.append(sum((g[j]*G[n-j]*j for j in range(1,n+1)),zero)/n)
    # W=(Z-X-i*b)/h.  Its real part is the scaled radial correction.
    W=series([4*x for x in G[2:]])
    # dZ/db=(1-i*h*db) G [h/V+i/U].
    GU=divseries(G[:N],U)
    GV=divseries(G[:N-1],V)
    J=[i]+[i*GU[j]+GV[j-1] for j in range(1,N)]
    Wb=series([J[j]-C(0,db)*J[j-1] for j in range(1,N)])
    X=2*K+Y
    return X,W.real+tail,W.imag+tail,Wb.real+tail,Wb.imag+tail

def equations(b,K,sign):
    vals=[vertex(*args) for args in zip(b,K,sign)]
    x=[r[0]+h*r[1] for r in vals]
    y=[u+h*r[2] for u,r in zip(b,vals)]
    def f(x,y,rad):
        return [y[0]+y[2]-y[1]-y[3], x[3]-x[0]+y[1]-y[0],
                y[3]-y[0]-x[1]+x[0],rad[0]+rad[2]-rad[1]-rad[3]]
    result=f(x,y,[r[1] for r in vals])
    J=[]
    for j,r in enumerate(vals):
        e=[int(m==j) for m in range(4)]
        J.append(f([a*h*r[3] for a in e],[a*(1+h*r[4]) for a in e],
                   [a*r[3] for a in e]))
    assert x[1]-x[0]>20
    return result,J

def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),I(0))

def certify(k,l):
    K=[4*iv.pi*n for n in (0,k,k+l,l)]
    sign=[1,1,-1,-1]
    p,q=8*iv.pi*k,(8*l-1)*iv.pi
    t=-iv.ln(p*q)
    center=[t,t-q,t+p-q,t+p]
    R=I('0.24')
    F,C0=equations(center,K,sign)
    _,J=equations([x+R*unit for x in center],K,sign)
    inv=mp.matrix([[mp.mpf(v.mid) for v in row] for row in zip(*C0)])**-1
    M=[[I(mp.nstr(inv[a,b],52)) for b in range(4)] for a in range(4)]
    L=max(sum(abs(int(j==k0)-dot(row,col)).b for k0,col in enumerate(J)).b for j,row in enumerate(M))
    move=max(abs(dot(row,F)).b for row in M)
    assert move+L*R<R,(k,l,h,L,move)
    with Path(__file__).with_name('crowded_results.csv').open() as stream:
        rows=[row for row in csv.DictReader(stream) if row['branch']==f'T({k},{l})']
    assert sorted(int(row['S']) for row in rows)==[10000,1000000,100000000]
    for row in rows:
        for u,j in zip(center,'ABCD'):
            assert abs(I(row[j])-u)+I('1e-21')<R

    return L.b,move.b,(move+R*L).b

if __name__=='__main__':
    # Enforce the displayed upper bounds without converting to binary floats.
    limits = {(1, 1): ('0.3020', '0.0348', '0.1073'),
              (1, 2): ('0.3405', '0.1145', '0.1962'),
              (2, 1): ('0.3357', '0.1240', '0.2045')}
    for pair, bounds in limits.items():
        results=[]
        for j in range(20):
            h=I([j,j+1])/200000
            results.append(certify(*pair))
        for values, limit in zip(zip(*results), bounds):
            assert max(values) < I(limit), (pair, max(values), limit)
        print(pair,'upper bounds for derivative, displacement, combined:',bounds)
    print('All three continuous tip families passed.')
