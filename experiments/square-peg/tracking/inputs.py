"""Generate all inputs in deterministic order. Python 3.10+."""
from fractions import Fraction as F
from pathlib import Path
import math as m, json, random
root=Path(__file__).resolve().parent
tau=m.tau

def smooth(t,s):
    a=t*tau+0.137
    if s==0:return (.99*m.cos(a),.63*m.sin(a))
    r=0.8+.125*m.cos((2*s+1)*a+.7)+.059*m.sin(4*a+.52)
    return (r*m.cos(a)+.12*r*m.sin(a), r*m.sin(a)*(.90-.1*s))

def star(t,s,level):
    a=t*tau+.094
    # Periodic triangle wave in radius with a positive floor at every level.
    u=(8*t)%1
    depth=(.62+.12*s)*(1-2**(-level-1))
    r=(1-depth*(1-abs(2*u-1)))*(1+.08*m.cos(3*a+.12)+.055*m.sin(5*a+.23*s))
    return (r*m.cos(a),(.93-.105*s)*r*m.sin(a))

def koch(k,s):
    v=[.95*m.e**(1j*(tau*t/3+.201)) for t in range(3)]
    for _ in range(k):
        nv=[]
        for p,q in zip(v,v[1:]+v[:1]):
            d=(q-p)/3
            nv.extend((p,p+d,p+d*complex(1.5,-m.sqrt(3)/2),p+2*d))
        v=nv
    return [(p.real+(.075+.08*s)*p.imag,(.94-.19*s)*p.imag) for p in v]

def teeth(n,s):
    # Counterclockwise around a trapezoid. Half the clock is reserved for the top.
    u=[(-.98,-.35),(.98,-.31),(.92,.39-.06*s),(-.92,.53-.055*s)]
    v=[]
    for i,(p,q,h) in enumerate(zip(u,u[1:]+u[:1],(n//4,n//8,n//2,n//8))):
        for j in range(h):
            t=j/h
            bump=0
            if i==2 and j%2:
                bump=(1.84/h)*(1.15+1.3*s)*(1+.09*m.cos(11*t))
            v.append((p[0]*(1-t)+q[0]*t,p[1]*(1-t)+q[1]*t+bump))
    return v

def cases():
    for h,fam in enumerate(('smooth','distorted','koch','teeth')):
        for s in range(3):
            for l in range(4 if fam=='koch' else 5):
                n=32*2**l
                if fam=='smooth':v=[smooth(i/n,s) for i in range(n)]
                elif fam=='distorted':v=[star(i/n,s,l) for i in range(n)]
                elif fam=='koch': v=koch(l+1,s)
                else:v=teeth(n,s)
                n=len(v)
                scale=50000*(2**l)
                seed=19471+1000*h+100*s+l
                rng=random.Random(seed)
                xy=[[round(x*scale)+rng.randint(-3,3),round(y*scale)+rng.randint(-3,3)] for x,y in v]
                assert max(abs(t) for p in xy for t in p)<=1200000
                yield dict(id=f'{fam}-{s+1}-{n}',family=fam,series=s+1,level=l+1,seed=seed,
                    xy=xy,scale=scale,times=[str(F(i,n)) for i in range(n)])

def main():
    rows=list(cases())
    (root/'results').mkdir(exist_ok=True)
    (root/'results/inputs.json').write_text(json.dumps(rows,separators=(',',':')))
    with (root/'results/input.txt').open('w') as out:
        for item in rows:
            print(item['id'],len(item['xy']),item['seed'],item['scale'],file=out)
            for p in item['xy']:print(*p,file=out)
if __name__=='__main__':main()
