"""An independent test of the two-arc sufficient condition. Units of 0.01."""
from direct import polygon, independent,Q,add
base=[(-420,-3),(-284,9),(-153,-7),(32,5),(-45,8),(221,10),(419,-6)]
top=[(-300,100),(-243,181),(-282,233),(-92,261),(-150,315),(0,400),(130,301),(76,203),(251,274),(239,171),(300,100)]
assert min(y for x,y in top)==100 and max(y for x,y in top)==400
assert all(abs(y)<=10 for x,y in base)
assert all(abs(x)<=300 for x,y in top)
# Linear interpolation between knots certifies the low and high ranges.
for i,(x,y) in enumerate(top):
    if i<=5: assert x<=-300+3*(y-100)
    if i>=5: assert x>=300-3*(y-100)
    assert abs(x)<=2*(400-y)
xy=base+list(reversed(top))
data=polygon(dict(scale=100,xy=xy,times=[str(Q(i,len(xy))) for i in range(len(xy))]))
sols,_,_=independent(data)
matches=0
for root in sorted(sols):
    assert all(0<t<1 for i,t in root)
    kinds=['floor' if i<len(base)-1 else 'right' if len(base)<=i<len(base)+5 else 'left' if len(base)+5<=i<len(xy)-1 else 'wall' for i,t in root]
    if sorted(kinds)!=['floor','floor','left','right']: continue
    pts=[add(data[0][i],tuple(v*t for v in data[3][i][2])) for i,t in root]
    a=pts[kinds.index('left')]; b=pts[kinds.index('right')]
    assert b[0]-a[0]>=90
    dx,dy=b[0]-a[0],b[1]-a[1]
    assert {add(p,(dy,-dx)) for p in (a,b)}==set(pts[:2])
    print('Matched',[(round(float(x/100),6),round(float(y/100),6)) for x,y in pts])
    matches+=1
print('Total squares',len(sols),'matching the two arcs',matches)
assert matches%2==1
