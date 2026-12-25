from fractions import Fraction as F
from itertools import product
from tent import tents
from direct import add,sub,left,cross
v=tents(1,True)
def mult(k,x):return k*x[0],k*x[1]
def cut(P,f):
 if not P:return []
 out=[]
 for x,y in zip(P,P[1:]+P[:1]):
    a,b=f(x),f(y)
    if a>=0:out.append(x)
    if a*b<0:out.append(add(x,mult(a/(a-b),sub(y,x))))
 return out
def slack(q,j):
 x,y=q
 return x+3,F(21,5)-x,y,(2+F(j,200)-y)*(12+5*j)+5*(x-2*j),(2+F(j,200)-y)*(12-5*j)-5*(x-2*j)
def rng(P,f):
 vals=[]
 for x,y in zip(P,P[1:]+P[:1]):
    a=f(x);b=f(y);c=f(mult(F(1,2),add(x,y)))
    vals.append((a,x))
    k=2*(a+b-2*c)
    if k:
        z=(k+a-b)/(2*k)
        if 0<z<1:
            u=add(x,mult(z,sub(y,x)))
            vals.append((f(u),u))
 return min(vals),max(vals)
def go(O,angle,delta):
 assert angle==180
 sq=[add(O,(x*delta,y*delta)) for x,y in product((-1,1),repeat=2)]
 def rot(x):
    return mult(-1,x) if angle==180 else sub(left(x),x)
 hit=[];N=0
 for i,j,b,c in product(range(7),range(7),range(2),range(2)):
    p=v[i];d=v[j];u=sub(v[(i+1)%7],p);w=sub(v[(j+1)%7],d)
    def AD(z):return add(p,mult(z[0],u)),add(d,mult(z[1],w))
    def G(z):
        a,h=AD(z);s=left(sub(a,h))
        return slack(add(a,s),b)+slack(add(h,s),c)
    def f(z,O):
        a,h=AD(z)
        return cross(rot(sub(a,O)),sub(h,O))
    k=cross(w,sub(d,O))
    vals=[cross(w,sub(d,y)) for y in sq]
    if min(vals)*max(vals)<=0: return None,[-1]
    P=[(F(0),F(0)),(F(1),F(0)),(F(1),F(1)),(F(0),F(1))]
    best=max(sq,key=lambda e:k*cross(w,e))
    P=cut(P,lambda z:k*cross(w,rot(sub(AD(z)[0],best))))
    for l in range(10):
        P=cut(P,lambda z:G(z)[l])
        if not P:break
    if not P:continue
    N+=1
    R=[rng(P,lambda z:f(z,p0)) for p0 in sq]
    a,r=min(p[0] for p in R); h,s=max(p[1] for p in R)
    if a<=0<=h:
        hit.append(((i,j,b,c),a,h,r,s,AD(r),AD(s)))
 return N,hit
