"""Exact enumeration of ordered squares on a polygonal modification of a diameter.
The fixtures are integer polylines. No floating point in the enumeration or signs.
"""
from fractions import Fraction
from itertools import permutations,combinations
import csv,json
from pathlib import Path
if not __debug__: raise RuntimeError('Run without -O')
def sub(a,b):return a[0]-b[0],a[1]-b[1]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(t,a):return t*a[0],t*a[1]
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def dot(a,b):return a[0]*b[0]+a[1]*b[1]
def turn(a):return -a[1],a[0]
def sign(a): return (a>0)-(a<0)
def simple(p):
    e=list(zip(p,p[1:]))
    for i,(a,b) in enumerate(e):
        assert a!=b
        if i: assert cross(sub(p[i-1],a),sub(b,a)) or dot(sub(p[i-1],a),sub(b,a))<0
        for c,d in e[i+2:]:
            if any(max(a[j],b[j])<min(c[j],d[j]) or max(c[j],d[j])<min(a[j],b[j]) for j in (0,1)): continue
            assert cross(sub(b,a),sub(c,a))*cross(sub(b,a),sub(d,a))>0 or cross(sub(d,c),sub(a,c))*cross(sub(d,c),sub(b,c))>0, (i,a,b,c,d)

def winding(p,I,X,den):
    # Turn of chord AC -> BC -> BD, moving one endpoint at a time.
    i,j,k,l=I;A,B,C,D=X
    chain=[sub(C,A)]+[sub(C,mul(den,r)) for r in p[i+1:j+1]]+[sub(C,B)]+[sub(mul(den,r),B) for r in p[k+1:l+1]]+[sub(D,B)]
    assert chain[-1]==turn(chain[0])
    # Close by a straight segment that removes exactly the final quarter turn.
    w=0
    for a,b in zip(chain,chain[1:]+[chain[0]]):
        assert cross(a,b) or dot(a,b)>0
        if a[1]<=0<b[1] and cross(a,b)>0: w+=1
        if b[1]<=0<a[1] and cross(a,b)<0: w-=1
    return w

def determinant(v):
    a,b,c,d=v
    u=[a,mul(-1,b),c,mul(-1,d)]
    w=[sub(a,turn(a)),turn(b),(0,0),mul(-1,d)]
    m=tuple(zip(*(u+w))) # matrix rows extracted below
    mat=[m[0][:4],m[1][:4],m[0][4:],m[1][4:]]
    t=0
    for ix in permutations(range(4)):
        val=(-1)**sum(ix[i]>ix[j] for i,j in combinations(range(4),2))
        for i,j in enumerate(ix): val*=mat[i][j]
        t+=val
    return t

def enumerate_arc(p,scale):
    simple(p)
    assert p[0]==(64*scale,0) and p[-1]==(-64*scale,0)
    assert p[1]==(6*scale,0) and p[-2]==(-6*scale,0)
    assert all(dot(a,a)<=(6*scale)**2 for a in p[1:-1])
    V=[sub(y,x) for x,y in zip(p,p[1:])]
    n=len(V);found=[];count=0;sing=0
    # C and D are affine in the parameters along edges i and j of A and B.
    for i in range(n):
      for j in range(i,n):
        A,B=p[i],p[j];a,b=V[i],V[j]
        t=turn(sub(B,A))
        c0=add(B,t);d0=add(A,t)
        ca=mul(-1,turn(a));cb=add(b,turn(b))
        da=sub(a,turn(a));db=turn(b)
        C=[];D=[]
        for k in range(j,n):
            v=V[k]
            for arr,origin,U,W in [(C,c0,ca,cb),(D,d0,da,db)]:
                u,w,r=cross(U,v),cross(W,v),cross(sub(p[k],origin),v)
                # Exact rejection by the range of a linear function on the unit box.
                if min(u,0)+min(w,0)<=r<=max(u,0)+max(w,0):
                    arr.append((k,u,w,r))
        for k,g,h,r in C:
          if i==k: continue # no three vertices on a line
          for l,G,H,R in D:
            if l<k or j==l or l-i<=1: continue # one corner cannot hold a square
            count+=1
            den=g*H-h*G; s=r*H-h*R; t=g*R-r*G
            if not den:
                sing+=1
                if s or t: continue
                # All four distinct vertices cannot lie on one line.
                if all(cross(a,V[m])==0 and cross(a,sub(p[m],A))==0 for m in (j,k,l)):continue
                # One line in (s,t) remains. Test the entire closed parameter box.
                U,W,T=(g,h,r) if g or h else (G,H,R)
                assert U or W
                S0,T0=(Fraction(T,U),0) if U else (0,Fraction(T,W))
                low,high=None,None
                constraints=[(S0,W,1),(T0,-U,1)]
                for origin,M,N,vv,endpoint in ((c0,ca,cb,V[k],p[k]),(d0,da,db,V[l],p[l])):
                    a1=dot(vv,M);b1=dot(vv,N)
                    constraints.append((dot(vv,sub(origin,endpoint))+a1*S0+b1*T0,a1*W-b1*U,dot(vv,vv)))
                for off,dv,cap in constraints:
                    if not dv:
                        if off<0 or off>cap:break
                    else:
                        L,H0=sorted((-Fraction(off)/dv,Fraction(cap-off)/dv))
                        low=L if low==None else max(low,L)
                        high=H0 if high==None else min(high,H0)
                        if low>high:break
                else:raise ArithmeticError(('potential singular solution',i,j,k,l))
                continue
            if den<0: den,s,t=-den,-s,-t
            if not (0<=s<=den and 0<=t<=den):continue
            if i==j and s>=t:continue
            a0=add(mul(den,A),mul(s,a));b0=add(mul(den,B),mul(t,b))
            if a0==b0:continue
            shift=turn(sub(b0,a0));c=add(b0,shift);d=add(a0,shift)
            vc=V[k];vd=V[l]
            ck=sub(c,mul(den,p[k]));dl=sub(d,mul(den,p[l]))
            x,y=dot(ck,vc),dot(dl,vd);P,Q=den*dot(vc,vc),den*dot(vd,vd)
            if not (0<=x<=P and 0<=y<=Q): continue
            if k==l and x*Q>=y*P:continue
            if j==k and t*P>=x*den:continue
            assert cross(ck,vc)==cross(dl,vd)==0
            assert 0<s<den and 0<t<den and 0<x<P and 0<y<Q,('edge endpoint',i,j,k,l)
            I=(i,j,k,l)
            w=winding(p,I,(a0,b0,c,d),den)
            hsign=sign(determinant((a,b,vc,vd)))
            assert hsign
            size=Fraction(dot(shift,shift),den*den*scale*scale)
            marked=a0==(5*scale*den,0) and c==(0,scale*den)
            found.append((i,j,k,l,w,hsign,sign(dot(a0,c)),str(size),int(marked)))
    return n,count,sing,found

def main():
    data=json.loads(Path("arcs.json").read_text())
    with open('ordered.csv','w',newline='') as fp:
        out=csv.writer(fp)
        out.writerow(['fixture','A_edge','B_edge','C_edge','D_edge','turns','local_sign','dot_sign','side_squared','marked'])
        for label,p in data['arcs'].items():
            n,count,sing,rows=enumerate_arc([tuple(x) for x in p],data['unit'])
            print(label,n,'edges,',count,'systems after filters,',sing,'singular,',len(rows),'ordered arc squares')
            for w in sorted({r[4] for r in rows}):
                group=[r for r in rows if r[4]==w]
                print('   turns',w,'positive',sum(r[5]>0 for r in group),'negative',sum(r[5]<0 for r in group))
                assert sum(r[5] for r in group)==0
            print('  marked turns and signs',[(r[4],r[5]) for r in rows if r[-1]])
            assert [(r[4],r[5]) for r in rows if r[-1]]==[(int(label[1]),-int(label[3:]))]
            for row in rows:out.writerow([label,*row])
if __name__=='__main__':main()
