"""Replay the proof boxes independently of the selection code.

Exhaustive enumeration needs check.py as well. This checks exact face inequalities,
the signed counts against the supplied square lists, and the dyadic tail bound.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product,permutations
from pathlib import Path
from audit import certificate,polygon
import json,csv
folder=Path('data')
def residual(A,B,C,D):
    a,b=A;c,d=B;e,f=C;g,h=D
    return a+e-c-g,b+f-d-h,c-g+b-f,d-h-a+e
def matrix():
    return [residual(*[(int(i==j and k==0),int(i==j and k==1)) for j in range(4)]) for i in range(4) for k in (0,1)]
M=matrix()
# Generate test directions for the four simultaneous equations by linearity.
def directions():
    for q in product((-1,0,1),repeat=4):
        if next((a for a in q if a),0)!=1:continue
        vals=[sum(a*b for a,b in zip(q,v)) for v in M]
        yield tuple(zip(vals[::2],vals[1::2]))
forms=sorted(directions(),key=lambda p:sum(abs(a)+abs(b) for a,b in p))
def verify_bound(rec):
    key=rec['name']
    D=json.loads((folder/(key[:2]+'.json')).read_text())
    inp=D['inputs'][-1];n=512
    assert inp['id']==key and inp['scale']==2**20 and len(inp['xy'])==n
    q=polygon(inp)
    box=tuple(tuple(pair) for pair in rec['box'])
    assert all(0<b-a<n and int(a)==a and int(b)==b for a,b in box)
    rate=[Q(7,20),Q(11,20),Q(3,4)][int(key[1])-1]
    mult=2**(16 if key[0]=='a' else 17)
    peak=max(Q(1,2)+rate,Q(1))
    margin=mult*rate**6*peak/(1-rate**2)
    assert Q(rec['eta'])==margin
    def mingap(pair,other):
        i,j=pair;u,v=other
        return min(max(i-v+k*n,u-j-k*n,0) for k in range(-3,4))
    lower=max(mingap(box[0],box[2]),mingap(box[1],box[3]))
    assert lower>0 and Q(lower,n)==Q(rec['lower'])
    xy=inp['xy']
    signs=[]
    for w in D['hits'][key]:
        certificate(w,q)
        for shift in range(4):
            rotated=w[shift:]+w[:shift]
            if not all(any(a<i+Q(t)+n*j<b for j in (-1,0,1)) for (i,t),(a,b) in zip(rotated,box)):continue
            cols=[]
            for i,t in rotated:
                assert 0<Q(t)<1
                dx,dy=[b-a for a,b in zip(xy[i],xy[(i+1)%n])]
                cols.append([dx*a+dy*b for a,b in zip(*M[2*len(cols):2*len(cols)+2])])
            det=0
            for p in permutations(range(4)):
                prod=1
                for j in range(4):
                    prod*=cols[j][p[j]]
                    for i in range(j):
                        if p[i]>p[j]:prod*=-1
                det+=prod
            assert det
            signs.append(1 if det>0 else -1)
    assert len(signs)==rec['root_count'] and sum(signs)%2
    # All face extrema are bounded in units of 1/64 of an integer-grid coordinate.
    U=64
    @lru_cache(None)
    def arc(a,b,l,r):
        def f(i):
            k,i=divmod(i,U)
            x,y=xy[k%n];xx,yy=xy[(k+1)%n]
            return (a*x+b*y)*(U-i)+(a*xx+b*yy)*i
        vals=[f(l),f(r)]+[f(j*U) for j in range(l//U+1,(r+U-1)//U)]
        return min(vals),max(vals)
    def exclude(L,dim):
        for form in forms:
            ranges=[arc(a,b,i,j) for (a,b),(i,j) in zip(form,L)]
            allowance=sum(abs(v[1]) for k,v in enumerate(form) if k!=dim)
            gap=max(sum(l for l,h in ranges),-sum(h for l,h in ranges))
            if gap*margin.denominator>margin.numerator*U*allowance:return 1
        idx=max(range(4),key=lambda j:L[j][1]-L[j][0])
        l,r=L[idx];mid=(l+r)//2
        if mid==l:raise ValueError('Face could not be certified')
        return sum(exclude(L[:idx]+[part]+L[idx+1:],dim) for part in [(l,mid),(mid,r)])
    count=0
    B=[(a*U,b*U) for a,b in box]
    for dim,bounds in enumerate(B):
        for t in bounds:count+=exclude(B[:dim]+[(t,t)]+B[dim+1:],dim)
    arc.cache_clear()
    return dict(series=key[:2],lower_laps=str(Q(lower,n)),decimal=lower/n,roots=len(signs),signed_degree=sum(signs),
                boundary_pieces=count,eta_exact=str(margin/(2**20)),tail_coordinate_error=float(margin/(2**20)))
if __name__=='__main__':
    a=json.loads((folder/'bounds.json').read_text())
    assert {r['name'] for r in a}=={p+t+'-512' for p in 'abc' for t in '123'}
    r=[verify_bound(rec) for rec in a]
    with (folder/'replay.csv').open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=r[0]);out.writeheader();out.writerows(r)
    print('All nine certificates passed. Floor',min(x['decimal'] for x in r))
