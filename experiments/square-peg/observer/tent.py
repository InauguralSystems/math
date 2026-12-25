"""Exact controls for the incenter counterexample, separate from protocol.md."""
from direct import Q,polygon,norm2,sub

from math import sqrt,lcm

def tents(n,small=False):
    m=Q(12,5) if small else Q(4*n)
    e=Q(1,200) if small else 1/(100*m**5)
    h=[2+j*e for j in range(n+1)]
    s=[Q(0)]
    for j in range(n):s.append(s[-1]+h[j])
    def z(j,x):
        return h[j]+min((x-s[j])/(m+j),(s[j]-x)/(m-j))
    def g(x):return max(z(i,x) for i in range(n+1))
    left=Q(-3) if small else Q(-2*n)
    right=Q(21,5) if small else s[n]+3
    knots=[left,s[0]]
    for j in range(n):
        a=m-j
        b=m+j+1
        x=(b*s[j]+a*s[j+1]-a*b*e)/(a+b)
        assert s[j]<x<s[j+1] and z(j,x)==z(j+1,x)==g(x)
        knots.extend([x,s[j+1]])
    knots.append(right)
    for i,(u,v) in enumerate(zip(knots,knots[1:])):
        assert z(i//2,u)==g(u)>0 and z(i//2,v)==g(v)>0
    return [(left,Q(0)),(right,Q(0))]+[(x,g(x)) for x in reversed(knots)]

def audit(n,small=False):
    pts=tents(n,small)
    scale=lcm(*(q.denominator for p in pts for q in p))
    xy=[tuple(int(x*scale) for x in p) for p in pts]
    data=polygon(dict(scale=scale,xy=xy,times=[str(Q(i,len(xy))) for i in range(len(xy))]))
    # Singular systems corresponding to continuum families are rejected.
    from direct import independent
    sols,_,_=independent(data)
    assert len(sols)==1
    ext=[]
    for root in sorted(sols):
        ps=[tuple((x+t*d)/scale for x,d in zip(xy[i],data[3][i][2])) for i,t in root]
        assert set(ps)==compare(n,small)
        mx,my=tuple(sum(c)/4 for c in zip(*ps))
        r2=norm2(sub(ps[0],(mx,my)))
        if small:
            assert norm2(sub((mx,my),(0,Q(24,25))))>r2
            print('  square',ps)
        else:
            assert all(abs(x)>n-1 for x,y in ps)
            assert mx**2>r2
        ext.append((min(abs(x) for x,y in ps),float(abs(mx))-sqrt(float(r2))))
    assert ext
    print('n',n,'edges',len(xy),'squares',len(ext),'min |x| at vertices',float(min(t[0] for t in ext)),'min horizontal disk clearance',min(t[1] for t in ext))
    return data

def compare(n,small=False):
    # Compare exact coordinates, not just the horizontal clearances in the log.
    m=Q(12,5) if small else Q(4*n)
    e=Q(1,200) if small else 1/(100*m**5)
    d=(2+n*e)/(2*m+1)
    a=2*n+Q(n*(n-1),2)*e-(m+n)*d
    side=2*m*d
    return {(a,Q(0)),(a+side,Q(0)),(a,side),(a+side,side)}

if __name__=='__main__':
    print(tents(1,True))
    data=audit(1,True)
    from reader import observe
    for x in [0,1]:
        q=data[2]
        assert q%25==0
        bit,w,h=observe(data[0],(x*q,(24*q)//25))
        print('Probe',x,'at y=24/25','inside',bit,'W',w,'total',len(h),'marked',sum(t[3] for t in h))
        assert bit==1 and w==1-x
    for n in (4,8,16,32,64):
        audit(n)

