"""Certify persistence on four-arc boxes by degree mod 2 and interval exclusion."""
from attack import *
from itertools import product
from audit import polygon,certificate
from functools import lru_cache
# For the counterclockwise square with vertices A,B,C,D, require these equations.
# The first four correspond to midpoint agreement and a rotated diagonal.
X=((1,-1,1,-1),(0,0,0,0),(0,1,0,-1),(-1,0,1,0))
Y=((0,0,0,0),(1,-1,1,-1),(1,0,-1,0),(0,1,0,-1))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def det(M):
    if len(M)==1:return M[0][0]
    return sum((-1)**k*v*det([r[:k]+r[k+1:] for r in M[1:]]) for k,v in enumerate(M[0]))
def interval_test(c,eta):
    # Unions of linear forms for pruning. All computations here use integers.
    xy=c['xy'];n=len(xy);unit=8;T=n*unit
    pts=[(x*(unit-j)+u*j,y*(unit-j)+v*j) for (x,y),(u,v) in zip(xy,xy[1:]+xy[:1]) for j in range(unit)]
    # Include equivalent equations from adding and subtracting rows.
    forms=[]
    for q in [(1,0,0,0),(0,0,1,0),(0,0,0,1),(0,1,0,0)]+[(1,s,v,w) for s,v,w in product((-1,1),repeat=3)]:
        xx=[dot(q,p) for p in zip(*X)]
        yy=[dot(q,p) for p in zip(*Y)]
        # The integer-valued extrema of the sum on an arc box occur at knots or endpoints.
        forms.append((list(zip(xx,yy)),[int(eta*unit*k) for k in range(5)]))
    @lru_cache(None)
    def bounds(ab,i,j):
        a,b=ab
        if a==b==0:return 0,0
        vs=[a*pts[l%T][0]+b*pts[l%T][1] for l in [i,j,*range((i//unit+1)*unit,j,unit)]]
        return min(vs),max(vs)
    cache={}
    def clear(B):
        if B in cache:return cache[B]
        for co,tol in forms:
            lo=hi=t=0
            for ab,(i,j) in zip(co,B):
                low,high=bounds(ab,i,j)
                lo+=low;hi+=high
                if i!=j:t+=abs(ab[1])
            if lo>tol[t] or hi < -tol[t]:
                cache[B]=1
                return 1
        # If uncertainty remains, split and certify both parts or abstain.
        s=max(range(4),key=lambda k:B[k][1]-B[k][0])
        l,h=B[s]
        if h-l<=1:return 0
        m=(l+h)//2
        v=clear(B[:s]+((l,m),)+B[s+1:])
        if v:
            z=clear(B[:s]+((m,h),)+B[s+1:])
            if z:v+=z
            else:v=0
        if len(cache)<120000:cache[B]=v
        return v
    def faces(box):
        B=tuple((int(a)*unit,int(b)*unit) for a,b in box)
        count=0
        for i in range(4):
            for edge in B[i]:
                size=clear(B[:i]+((edge,edge),)+B[i+1:])
                if size==0:return 0
                count+=size
        return count
    def expand(root):
        # Only expand a side when the present face cannot exclude zero.
        B=[[int(i),int(i)+1] for i in root]
        for _ in range(n):
            change=False
            for i in range(4):
                for j in (0,1):
                    V=tuple((lo*unit,hi*unit) for lo,hi in B)
                    e=V[i][j]
                    if clear(V[:i]+((e,e),)+V[i+1:])==0:
                        B[i][j]+=(2*j-1)
                        change=True
            if not change or value(B,n)<=0:break
        return tuple(map(tuple,B))
    faces.expand=expand
    return faces
def loads(path):
    d=json.loads(path.read_text())
    c=d['inputs'][-1];hits=d['hits'][c['id']];n=len(c['xy'])
    data=polygon(c)
    ss=sorted(hits,key=lambda w: -certificate(w,data)[1][1])
    roots=[]
    for w in ss:
        z=[i+F(t) for i,t in w]
        # Check all roots are on linear pieces with nonsingular derivative.
        diff=[tuple(v-u for u,v in zip(c['xy'][i],c['xy'][(i+1)%n])) for i,t in w]
        jac=[[a*x+b*y for a,b,(x,y) in zip(r,s,diff)] for r,s in zip(X,Y)]
        assert min(F(t) for _,t in w)>0 and det(jac)!=0
        for j in range(4):roots.append(z[j:]+z[:j])
    rate=F(d['meta'][-1]['rate'])
    # Any two successive midpoint perturbations have joint peak <= max(1,1/2+r).
    tail=F(d['meta'][-1]['tail_units'])*max(1,F(1,2)+rate)/(1+rate)
    return c,roots,tail
def distance(i,j,n): return min((i-j)%n,(j-i)%n)
def value(box,n):
    return max(max(0,distance(a+b,c+d,2*n)-(b-a)-(d-c)) for (a,b),(c,d) in zip(box[:2],box[2:]))/(2*n)
def check_parity(box,roots,n):
    return sum(all(0<(a-i)%n<j-i for a,(i,j) in zip(z,box)) for z in roots)
def boxes(roots,n):
    for z in roots[:min(48,len(roots)):4]:
        for width in [4,8,12,16,24,32,40,48,56,64,72,80,96,112,128,152,180]:
            yield tuple((int(u)-width,int(u)+width+1) for u in z)
def work(file):
    c,roots,tail=loads(file);n=len(c['xy'])
    faces=interval_test(c,tail)
    from itertools import chain
    # First try the narrowest expanding boxes then fixed symmetric choices.
    for box in chain((faces.expand(u) for u in roots[:48:4]),boxes(roots,n)):
        h=value(box,n)
        if h<=0 or not check_parity(box,roots,n)%2:continue
        cnt=faces(box)
        if cnt:
            print(c['id'],float(tail/S),h,box,cnt,flush=True)
            return dict(name=c['id'],eta=str(tail),lower=h,box=box,root_count=check_parity(box,roots,n),leaves=cnt)
    print(c['id'],'inconclusive',flush=True)
    return dict(name=c['id'],eta=str(tail),lower=0)
if __name__=='__main__':
    with multiprocessing.Pool(5) as p: res=p.map(work,sorted(out.glob('[abc][123].json')))
    (out/'bounds.json').write_text(json.dumps(res,indent=2))
