from local import *
from fractions import Fraction as Q
def square(p,I):
    i,j,k,l=I
    A,B=p[i],p[j];a,b,c,d=[sub(p[h+1],p[h]) for h in I]
    t=turn(sub(B,A))
    c0=add(B,t);d0=add(A,t)
    ca=mul(-1,turn(a));cb=add(b,turn(b))
    da=sub(a,turn(a));db=turn(b)
    g,h,r=cross(ca,c),cross(cb,c),cross(sub(p[k],c0),c)
    G,H,R=cross(da,d),cross(db,d),cross(sub(p[l],d0),d)
    den=g*H-h*G; s=Q(r*H-h*R,den); t=Q(g*R-r*G,den)
    A=add(A,mul(s,a));B=add(B,mul(t,b))
    return (A,B,add(B,turn(sub(B,A))),add(A,turn(sub(B,A))))
def data():
    src=json.loads(Path('arcs.json').read_text());u=src['unit']
    series=[]
    for i in (-1,0,1):
        p=list(map(tuple,src['arcs']['k0q-1']))
        for (a,b),j in zip(((i,-i),(2*i,0),(i,i)),(8,19,35)):
            for t in (j,j+1):p[t]=add(p[t],(a,b))
        _,_,_,group=enumerate_arc(p,u)
        roots=[]
        for row in group:
            Qs=square(p,row[:4])
            A,B,C,D=Qs
            val=dot(A,C)/u**2
            assert dot(sub(B,A),sub(B,A))/u**2==Q(row[7]) and sign(val)==row[6]
            roots.append(dict(points=[[float(x/u),float(y/u)]for x,y in Qs],val=float(val),side=float(Q(row[7]))**.5))
        series.append(dict(points=[[x/u,y/u] for x,y in p],roots=roots))
    return series
if __name__=='__main__':print(data()[-1]['roots'])
