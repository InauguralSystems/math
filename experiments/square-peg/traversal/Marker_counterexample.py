"""A Jordan polygon on which every pair of boundary markers fails the test.

Run with Python 3 and assertions enabled. Only integer arithmetic is used.
Each original edge has time length 1/30. The failure is independent of clock.
"""
if not __debug__:
    raise SystemExit("Run without -O")

def layer(r, h, a, b):
    return [(r, a), (r, h), (h, r), (-h, r), (-r, h),
            (-r, -h), (-h, -r), (h, -r), (r, -h), (r, b)]

polygon = layer(12,5,0,-2) + layer(11,5,2,-2)[::-1] + layer(10,4,2,0)

def sub(a,b):
    return a[0]-b[0], a[1]-b[1]

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def side(a,b,p):
    return det(sub(b,a),sub(p,a))

def norm2(a):
    return a[0]**2 + a[1]**2

def separate(a,b,c,d):
    return side(a,b,c)*side(a,b,d)>0

def verify_polygon():
    edges=list(zip(polygon, polygon[1:]+polygon[:1]))
    winding=0
    for i,(a,b) in enumerate(edges):
        # No degenerate edges or overlaps of consecutive edges.
        assert a!=b and side(a,b,edges[(i+1)%len(edges)][1])!=0
        # Each supporting line or edge bounding box misses the radius-9 disk.
        assert det(a,b)**2>81*norm2(sub(a,b)) or any(
            min(a[k],b[k])>9 or max(a[k],b[k])< -9 for k in range(2))
        if a[1]<=0<b[1] and det(a,b)>0:
            winding+=1
        if b[1]<=0<a[1] and det(a,b)<0:
            winding-=1
        for j,(c,d) in enumerate(edges):
            if 1<j-i<len(edges)-1:
                assert separate(a,b,c,d) or separate(c,d,a,b) or any(
                    max(a[k],b[k])<min(c[k],d[k]) or
                    max(c[k],d[k])<min(a[k],b[k]) for k in range(2))
    assert winding==1
    return edges

def inside(p,q):
    x,y=p
    u,v=q
    # All coordinates in this test are doubled.
    return max(norm2((x+y-v,y+u-x)), norm2((u+y-v,v+u-x))) < 18**2

def verify_markers():
    mesh=[]
    for (x,y),(u,v) in verify_polygon():
        mesh.extend([(2*x,2*y),(x+u,y+v)])
    n=len(mesh)
    gaps=[]
    for i,v in enumerate(mesh):
        # For every A in this closed half-edge find points C,D in cyclic
        # order A,C,D with C->A and A->D both strictly eligible.
        ends=[v,mesh[(i+1)%n]]
        choices=[(j,mesh[(i+j)%n]) for j in range(2,n)]
        c=min(j for j,p in choices if all(inside(p,a) for a in ends))
        d=max(j for j,p in choices if all(inside(a,p) for a in ends))
        assert c<d
        # Both completions are affine in A. The disk is convex, so the
        # four endpoint tests also cover every point in the half-edge.
        gaps.append(d-c)
    assert n==60 and min(gaps)==10
    print("Simple counterclockwise polygon. The closed radius-9 disk is interior.")
    print("All 60 closed half-edges covered. Minimum d-c = 10 mesh steps.")
    print("With equal edge times, f(A)+h(A) >= 1+10/60 = 7/6 for every A.")


def check_fixed_gap(N):
    """Over each piece, R,S track straight segments. One whole segment
    must miss every boundary edge and have winding zero at its start.
    Split further if the exterior witness changes between corners.
    """
    # Q follows P by 1-1/N equal-edge period. Integer parameter grid with N subdivisions.
    m=len(polygon)
    period=m*N
    def pos(i):
        j,t=divmod(i%period,N)
        x,y=polygon[j];u,v=polygon[(j+1)%m]
        return ((N-t)*x+t*u,(N-t)*y+t*v)
    def complete(i):
        x,y=pos(i)
        u,v=pos(i-m)
        return (x+y-v,y+u-x),(u+y-v,v+u-x)
    es=[(pos(i*N),pos((i+1)*N)) for i in range(m)]
    def outside(a,b):
        for c,d in es:
            if not (separate(a,b,c,d) or separate(c,d,a,b) or any(max(a[k],b[k])<min(c[k],d[k]) or max(c[k],d[k])<min(a[k],b[k]) for k in range(2))):
                return False
        w=sum(int(c[1]<=a[1]<d[1] and side(c,d,a)>0)-int(d[1]<=a[1]<c[1] and side(c,d,a)<0) for c,d in es)
        return w==0
    breaks=sorted(set([i*N for i in range(m+1)]+[(i*N+m)%period for i in range(m)]))
    count=0
    pending=list(zip(breaks,breaks[1:]))
    while pending:
        lo,hi=pending.pop()
        count+=1
        if any(outside(a,b) for a,b in zip(complete(lo),complete(hi))):
            continue
        t=(lo+hi)//2
        assert t>lo,(lo,hi,N)
        pending.extend([(lo,t),(t,hi)])
    print("Blocked constant gap (N-1)/N with N =",N,"verified over",count,"boxes including parents.")

if __name__=="__main__":
    verify_markers()
    check_fixed_gap(600)
