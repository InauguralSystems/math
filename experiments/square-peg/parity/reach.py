"""Lower bound on chord distance for the original spiral, on the whole domain."""
from loop_certificate import arc,Q,U,T
from functools import lru_cache
point=lru_cache(None)(arc)
def check():
    assert T.b<7*U
    def box(n,j,h):
        assert h<21
        m=2**(h+1)
        t=Q(2*n+1,m)
        s=Q(1,4)+Q(2*j+1,4*m)
        x,y=point(t);u,v=point(t+s)
        dist2=(x-u)*(x-u)+(y-v)*(y-v)
        # Each point moves by at most 7 times the change to its time.
        if Q(dist2.a,U)>(Q(1,5)+Q(7*9,4*m))**2:
            return 1,h
        v=[box(2*n+a,2*j+b,h+1) for a in range(2) for b in range(2)]
        return sum(k for k,d in v),max(d for k,d in v)
    n,h=box(0,0,0)
    print('All chord lengths for gaps in [1/4,1/2] exceed 1/5 with',n,'boxes and maximum depth',h)
    return n,h

if __name__=='__main__':check()
