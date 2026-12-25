"""Compare the signs in the earlier two-branch experiment. Run with Python + NumPy."""
import numpy as np
from original import solve,check
if not __debug__: raise RuntimeError("Do not use -O")
def jac(t):
    # Complex derivative of t^(-1/2)*exp(2 pi i t), followed by the 4 real equations.
    z=np.exp((2j*np.pi)*t)/np.sqrt(t)
    v=z*(2j*np.pi-0.5/t)
    h=v*np.array([1,-1,1,-1])[:,None]
    m=v*np.array([1-1j,1j,0,-1])[:,None]
    J=np.stack([h.real,h.imag,m.real,m.imag]).transpose(2,0,1)
    return z,np.linalg.det(J)
def compare(n):
    edges=np.arange(30*n//100,36*n//100)
    far=np.arange(96*n//100,102*n//100)
    count=0; signs=set();low=1.; worst=0
    for j in edges:
        k=np.array(np.meshgrid([j],far,edges,indexing='ij')).reshape(3,-1)
        pair=[]
        for b in [-1,1]:
            t=solve(k,n,b)
            worst=max(worst,check(t,k,n,b)[2])
            z,det=jac(t)
            low=min(low,abs(det).min())
            assert np.all(det!=0)
            assert np.all((t[1]<t[3])==(k[0]<=k[2]))
            chord=lambda i,j: 2*np.pi*t[i]+np.pi+np.angle(1-z[j]/z[i])
            ac=chord(0,2)
            # Use chord from the earlier endpoint, reverse by adding pi when needed.
            bd=np.where(t[1]<t[3],chord(1,3),chord(3,1)+np.pi)
            w=(bd-ac-np.pi/2)/(2*np.pi)
            assert np.allclose(w,np.rint(w),rtol=0,atol=1e-8)
            assert np.all(np.rint(w)==np.where(t[1]<t[3],k[0],k[2]+1))
            assert np.all(np.sign(np.imag(z[2]/z[0]))==np.sign(t[3]-t[1]))
            pair.append((np.sign(det).astype(int),np.rint(w)))
        assert np.all(pair[0][0]==-pair[1][0])
        assert np.all(pair[0][1]==pair[1][1])
        signs.update(zip(pair[0][0].tolist(),pair[1][0].tolist()))
        count+=k.shape[1]
    print(f'N={n}, pairs={count}, Jacobian signs (- branch, + branch)={sorted(signs)}, equal chord readings={count}, min absolute det={low:.4g}, worst relative residual={worst:.4g}')
if __name__=="__main__":
    for n in (50,100,500,1000):compare(n)
