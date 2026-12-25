"""Optional generator for the frozen integer polylines in arcs.json."""
import json
from pathlib import Path
import numpy as np
from shrink import phase,knots,target
from local import simple
U=1000000
def pt(z):return (round(float(z.real)*U),round(float(z.imag)*U))
def fixture(k,q):
    knots1,phi,h=knots(k,q,0.)
    rng=np.random.default_rng(4791)
    points=[(64*U,0),(6*U,0)]
    for side in (1,-1):
        blocks=[]
        for i in range(1,len(knots1)):
            lo,hi=knots1[i-1:i+1]
            parts=int(2+np.ceil(abs(phi[i]-phi[i-1])/.43))
            for t in np.linspace(lo,hi,parts+1)[1:-1]:
                z=side*np.exp(t+1j*phase(t,k,q,0))
                blocks.append(pt(z+(rng.normal()+1j*rng.normal())*3e-5))
            if i==len(knots1)-1:continue
            if (side>0 and i in (1,3,4)) or (side<0 and i==2):
                z=target(0.)[{1:2,2:3,3:1,4:0}[i]]
                delta=.002*z*(1+1j*h[i])
                blocks.extend([pt(z-delta),pt(z+delta)])
            else:
                blocks.append(pt(side*np.exp(hi+1j*phi[i])+(rng.normal()+1j*rng.normal())*3e-5))
        if side==1:blocks.reverse()
        points.extend(blocks)
    points.extend([(-6*U,0),(-64*U,0)])
    simple(points)
    return points
if __name__=='__main__':
    arcs={f'k{k}q{q:+}':fixture(k,q) for k in [0,1] for q in [1,-1]}
    Path('arcs.json').write_text(json.dumps(dict(unit=U,arcs=arcs),indent=1)+'\n')
