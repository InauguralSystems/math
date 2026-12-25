"""Numerical cross-check for the square count. Uses NumPy, writes no files."""
import numpy as np
import sys
if not __debug__:
    raise RuntimeError("Use Python without -O")
def solve(k,n,branch=-1,steps=14):
    e=np.array([[.25],[.5],[.75]])
    if branch>0:
        e=np.vstack([np.full(k.shape[1],.05),np.where(k[0]<=k[2],.05,.95),np.full(k.shape[1],.95)])
    for _ in range(steps):
        a,b,c=(k+e)/n
        f=b-a-c
        u=(a*c+np.sqrt((a*c)**2+f*a*b*c))/f
        ss=u/(u+(k+e)/n)
        y=(ss[0]-ss[2])/2
        z=branch*np.sqrt(ss[1]-y*y)+1j*y
        v=(1+z)/2
        w=1j*(1-z)/2
        e=np.angle(np.array([v+w,z,v-w]))/(2*np.pi)%1
    t=np.vstack([u*n, u*n+k+e])
    return t
def check(t,k,n,branch=-1):
    assert np.all(np.floor(t[1:]-t[0])==k)
    assert np.min(t[0])>n/2 and np.max(t[0])<2*n
    assert np.all(t[2]>np.maximum(t[1],t[3]))
    # Direct recomputation, independent of the predicted radii and angles.
    A,B,C,D=np.exp((2j*np.pi)*t)/np.sqrt(t)
    err=np.maximum(abs(A+C-B-D),abs(1j*(B-A)-(D-A)))/abs(B-A)
    assert np.max(err)<1e-9
    assert np.all(branch*np.real(C/A)>0)
    side=abs(B-A)
    lo,hi=(.75,1.85) if branch<0 else (.085,.48)
    assert np.all((side*np.sqrt(n)>lo)&(side*np.sqrt(n)<hi))
    return side.min(),side.max(),err.max()
def run(n,branch):
    assert n>=50 and n%50==0
    width=3*n//50
    edges=np.arange(30*n//100,36*n//100)
    far=np.arange(96*n//100,102*n//100)
    assert len(edges)==len(far)==width
    stats=[]
    for j in edges:
        k=np.array(np.meshgrid([j],far,edges,indexing='ij')).reshape(3,-1)
        t=solve(k,n,branch)
        stats.append(check(t,k,n,branch))
    a,b,e=np.array(stats).T
    print(f'N={n} branch={branch:+d} tested={width**3}  min={min(a):.12g}  max={max(b):.12g}  worst relative residual={max(e):.4g}')
    # Negative control. Move vertex 2 but leave the integer label unaltered.
    t[1,0]+=.001
    try:
        check(t,k,n,branch)
    except AssertionError:
        print('Rejected displaced vertex')
    else:
        raise AssertionError('Missed injected error')
if __name__=='__main__':
    for n in (map(int,sys.argv[1:]) if len(sys.argv)>1 else [50,100,500,1000]):
        run(n,-1)
        run(n,1)
