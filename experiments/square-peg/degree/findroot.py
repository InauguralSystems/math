import math, cmath, itertools, random
import numpy as np
from scipy.optimize import root
c=math.pi/(2*math.log(2))
L=math.hypot(1,c);T=2*L+math.pi/2
def arc(t):
    t=t%T
    r=min(t,T-t)/L
    if r>=1:
        z=cmath.exp(1j*(t-L))
        return z,1j*z
    if not r:return 0,0
    a=cmath.exp(1j*c*math.log(r))
    if t>L:return 1j*r*a,-1j*(1+1j*c)*a/L
    return r*a,(1+1j*c)*a/L

def residual(a,b,c,d):
    p,q=a-b+c-d, b-d-1j*(a-c)
    return [p.real,p.imag,q.real,q.imag]
def f(ts):
    return residual(*(arc(t)[0] for t in ts))
def df(ts):
    out=[]
    for i,t in enumerate(ts):
        z=[0j]*4;z[i]=arc(t)[1];out.append(residual(*z))
    return np.array(out).T
def ordered(ts):
    ts=[float(t%T) for t in ts];k=ts.index(min(ts));return ts[k:]+ts[:k]
if __name__=='__main__':
    r=random.Random(477)
    sols={}
    for i in range(1400):
        t=sorted(r.uniform(0,T) for k in range(4))
        b=root(f,t,jac=df)
        if np.max(np.abs(f(b.x)))>1e-9:continue
        x=ordered(b.x)
        z=[arc(t)[0] for t in x]
        m=min(abs(q-u) for q in x for u in (0,L,T-L,T))
        if m<1e-6 or abs(z[0]-z[1])<1e-3:continue
        d=np.linalg.det(df(x))
        if abs(d)<1e-4:continue
        if tuple(round(t,4) for t in x) in sols:continue
        sols[tuple(round(t,4) for t in x)]=1
        print('s=%.6f margin %.4f det %.6f h %.6f'% (abs(z[0]-z[1]),m,d,max(min((x[j+2]-x[j])%T,(x[j]-x[j+2])%T) for j in (0,1))/T),x,z)
    print(len(sols))
