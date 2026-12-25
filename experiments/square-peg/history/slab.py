"""Enclose an entire continuous motion of the two-root example using integer intervals."""
import json
from pathlib import Path
from itertools import permutations, combinations
from local import enumerate_arc,sub,add,mul,cross,turn,dot
if not __debug__:raise RuntimeError('Run without -O')
class I:
    def __init__(self,l,h=None):self.l=l;self.h=l if h is None else h
    def __add__(self,b):
        if isinstance(b,int):return I(self.l+b,self.h+b)
        return I(self.l+b.l,self.h+b.h)
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return (-self)+b
    def __mul__(self,b):
        if isinstance(b,int):b=I(b)
        w=(self.l*b.l,self.l*b.h,self.h*b.l,self.h*b.h)
        return I(min(w),max(w))
    __rmul__=__mul__
    def strict(self):return self.l>0 or self.h<0
    def __repr__(self):return str((self.l,self.h))
def parity(p):return (-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2))
perm=[(p,parity(p)) for p in permutations(range(4))]
def det(c):
    return sum(s*c[0][i]*c[1][j]*c[2][k]*c[3][l] for (i,j,k,l),s in perm)
def F(a,b,c,d):
    return sub(add(a,c),add(b,d))+sub(turn(sub(b,a)),sub(d,a))
def certify(amplitude):
    src=json.loads(Path('arcs.json').read_text())
    u=src['unit']
    base=[tuple(x) for x in src['arcs']['k0q-1']]
    _,_,_,roots=enumerate_arc(base,u)
    assert len(roots)==2
    p=[(I(a),I(b)) for a,b in base]
    h=I(-amplitude,amplitude)
    moving=set()
    for delta,i in zip(((h,-h),(2*h,0),(h,h)),(8,19,35)):
        for j in (i,i+1):p[j]=add(p[j],delta);moving.update((j-1,j))
    assert all(dot(a,a).h<=(6*u)**2 for a in p[1:-1])
    V=[sub(y,x) for x,y in zip(p,p[1:])]
    n=len(V)
    for i in moving:
        assert any(z.strict() for z in V[i])
        for j in range(n):
            if j==i:continue
            if abs(i-j)==1:
                assert cross(V[i],V[j]).strict()
                continue
            if any(max(p[i][z].h,p[i+1][z].h)<min(p[j][z].l,p[j+1][z].l) or
                   max(p[j][z].h,p[j+1][z].h)<min(p[i][z].l,p[i+1][z].l) for z in [0,1]):continue
            assert any((cross(V[m],sub(p[r],p[m]))*cross(V[m],sub(p[r+1],p[m]))).l>0
                       for m,r in ((i,j),(j,i))), (i,j)
    zeros=[];num=0;bad=[]
    # Independent columns of the original four real equations.
    Z=(I(0),I(0))
    cols=[[F(*([Z]*j+[v]+[Z]*(3-j))) for v in V] for j in range(4)]
    for i in range(n):
      for j in range(i,n):
        A,B=p[i],p[j]
        # Componentwise bounds on completed corners.
        box=lambda h: tuple(I(min(p[h][z].l,p[h+1][z].l),max(p[h][z].h,p[h+1][z].h)) for z in [0,1])
        a,b=box(i),box(j)
        rot=turn(sub(b,a))
        def candidates(R):
            return [l for l in range(j,n) if all(not z.strict() for z in sub(box(l),R))]
        C=candidates(add(b,rot));D=candidates(add(a,rot))
        for k in C:
          if i==k:continue
          for l in D:
            T=(i,j,k,l)
            if l<k or j==l or l-i<=1 or moving.isdisjoint(T):continue
            num+=1
            X=[cols[m][a] for m,a in enumerate(T)]
            Y=tuple(-y for y in F(A,B,p[k],p[l]))
            den=det(X)
            nums=[]
            for a in range(4):
                z=det(X[:a]+[Y]+X[a+1:])
                if z.l>max(0,den.h) or z.h<min(0,den.l):break
                nums.append(z)
            else:
                if den.h<0:nums=[-v for v in nums];den=-den
                if den.l>0 and all(v.l>0 and v.h<den.l for v in nums) and len(set(T))==4:
                    zeros.append(T)
                    # For the companion bound the dot product after clearing the determinant.
                    if T!=(3,8,19,35):
                        a=add(mul(den,A),mul(nums[0],V[i]))
                        c=add(mul(den,p[k]),mul(nums[2],V[k]))
                        assert dot(a,c).h<0
                else:bad.append(T)
    print('Amplitude',amplitude,'systems after filters',num,'interior roots',zeros,'undecided',len(bad),bad[:6])
    assert not bad and set(zeros)=={r[:4] for r in roots}
if __name__=='__main__':certify(1)
