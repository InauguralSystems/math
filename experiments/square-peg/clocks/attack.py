"""Greedy minimax search on continuous polygon edges. Run after building screen."""
import os,random,json,subprocess,statistics,math,csv,multiprocessing
from pathlib import Path
from fractions import Fraction as F
from collections import Counter

S=2**20
RATES=[F(7,20),F(11,20),F(3,4)]
# Minimum total vertical thickness at x=1/2 in integer units.
FLOOR=[S//16,S//4,S//2]
AMP=[S//16,S//8,S//8]
K=[2000,320,128,64,32,12,5]
out=Path('data')
def unpack(ary):
    return list(zip(ary[:len(ary)//2+1],[ary[0]]+ary[:len(ary)//2-1:-1]))
def tocase(y,tag):
    n=len(y)
    return dict(id=tag,xy=[[S*min(i,n-i)*2//n,z] for i,z in enumerate(y)],times=[str(F(i,n)) for i in range(n)],scale=S)

def initial(r,a):
    bottom=[0];top=[0]
    for i in range(1,4):
        z=min(i,4-i)
        gap=r.randint(FLOOR[a]*z//2+10,FLOOR[a]*z//2+S//2)
        center=r.randint(-S//4,S//4)
        bottom.append(center-gap//2)
        top.append(center+gap-gap//2)
    return bottom+[r.randrange(-S//6,S//6)]+top[:0:-1]
def refine(y,r,a,limit,j):
    old=unpack(y)
    n=len(y)
    lo=[];hi=[]
    # Jitter about exact midpoints within the allowed vertical displacement.
    # At all knots the top-minus-bottom function dominates a fixed tent.
    for i,((b0,t0),(b1,t1)) in enumerate(zip(old,old[1:])):
        b=(b0+b1)//2;t=(t0+t1+1)//2
        floor=FLOOR[a]*2*min(2*i+1,n-2*i-1)//n
        unit=max(2,limit//(1,1,2,4,16)[j%5]-1)
        for _ in range(1000):
            bn=b+r.randint(-unit,unit);tn=t+r.randint(-unit,unit)
            if tn-bn>=floor and max(abs(bn),abs(tn))<=S:break
        else:raise ValueError('could not sample')
        lo.extend((b0,bn));hi.extend((t0,tn))
    return lo+[old[-1][0]]+hi[:0:-1]
class Pipe:
    def __init__(self):
        self.p=subprocess.Popen(['./screen'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    def run(self,y,full=False):
        n=len(y)
        self.p.stdin.write((' ' if full else '')+str(n)+' '+' '.join(f'{min(i,n-i)*2*S//n} {z}' for i,z in enumerate(y))+'\n')
        self.p.stdin.flush()
        h,d,c,s,tests=self.p.stdout.readline().split()
        info=float(h),float(d)/S,int(c),int(s),int(tests)
        if not full:return info
        hits=Counter()
        for _ in range(int(c)):
            q=self.p.stdout.readline().split()
            key=tuple((int(i),str(F(t))) for i,t in zip(q[::2],q[1::2]))
            hits[min(key[i:]+key[:i] for i in range(4))]+=1
        assert all(k==2 for k in hits.values()) and hits
        return info,sorted(hits)
    def close(self):
        self.p.stdin.close()
        assert self.p.wait()==0
def series(job):
    a,b=job
    seed=844731+100*a+(b if b else 0)
    r=random.Random(seed);seed_rng=random.Random(844731+100*a)
    rate=RATES[b]
    tag='abc'[a]+str(b+1)
    rows=[];cases=[];W={}
    pp=Pipe()
    y=None
    for l,attempts in enumerate(K):
        scored=[];skipped=0
        n=8<<l
        bound=int(AMP[a]*rate**(l-1)) if l else 0
        for j in range(attempts):
            q=initial(seed_rng,a) if not l else refine(y,r,a,bound,j)
            assert len(q)==n and all(t-b>=FLOOR[a]*2*min(i,n//2-i)//(n//2) for i,(b,t) in enumerate(unpack(q)))
            h,d,c,s,tests=pp.run(q)
            if not c or s or c%2:skipped+=1;continue
            scored.append((h,d,j,q))
        assert scored, (tag,n)
        h,d,rank,y=min(scored)
        info,w=pp.run(y,True);key=tag+'-'+str(n)
        cases.append(tocase(y,key));W[key]=w
        rows.append(dict(id=key,series=tag,level=l,edges=n,rate=str(rate),proposals=attempts,skipped=skipped,chosen=rank,
                     median=statistics.median(u[0] for u in scored),best=h,maxD=d,squares=len(w),tail_units=str(AMP[a]*rate**l/(1-rate))))
        print(key,len(w),round(h,6),skipped,flush=True)
    pp.close()
    (out/(tag+'.json')).write_text(json.dumps(dict(meta=rows,inputs=cases,hits=W),separators=(',',':')))
    return rows
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    with multiprocessing.Pool(5) as pool:
        rows=sum(pool.map(series,[(a,b) for a in range(3) for b in range(3)],chunksize=1),[])
    with (out/'attack.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
