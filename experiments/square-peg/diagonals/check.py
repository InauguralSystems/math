"""Directed interval checks for a 30 degree tip and a moving reference.
No external packages. All proof comparisons use integers.
"""
from math import factorial

if not __debug__:
    raise RuntimeError("Please run without -O to enable certificate checks.")

S = 10**48


class I:
    """Closed interval [lo/S, hi/S] with directed rounding."""
    def __init__(self, lo, hi=None):
        if hi is None:
            lo = hi = lo * S
        assert isinstance(lo, int) and isinstance(hi, int) and lo <= hi
        self.lo, self.hi = lo, hi

    def __neg__(x):
        return I(-x.hi, -x.lo)

    def __add__(x, y):
        if isinstance(y, int):
            y = I(y)
        return I(x.lo + y.lo, x.hi + y.hi)

    __radd__ = __add__

    def __sub__(x, y):
        return x + (-y)

    def __rsub__(x, y):
        return -x + y

    def __mul__(x, y):
        if isinstance(y, int):
            y = I(y)
        e = (x.lo*y.lo, x.hi*y.lo, x.lo*y.hi, x.hi*y.hi)
        return I(min(e)//S, -((-max(e))//S))

    __rmul__ = __mul__

    def __truediv__(x, y):
        if isinstance(y, int):
            assert y > 0
            return I(x.lo//y, -((-x.hi)//y))
        assert y.lo > 0
        return x * I(S*S//y.hi, -((-S*S)//y.lo))

    def in_open(self, lower, upper):
        assert lower.hi < self.lo <= self.hi < upper.lo


def root_floor(n, k):
    assert n >= 0 and k > 0
    lo, hi = 0, n+1
    while hi-lo > 1:
        m = (lo+hi)//2
        if m**k <= n:
            lo = m
        else:
            hi = m
    assert lo**k <= n < (lo+1)**k
    return lo


def root(x, k):
    return I(root_floor(x.lo*S**(k-1), k), root_floor(x.hi*S**(k-1), k)+1)


def trig(x):
    # Cosine through degree 44, sine through degree 45.
    # Both remainders are less than 1/S on [-1,1].
    assert -S <= x.lo <= x.hi <= S and factorial(45) > S
    w = -x*x
    c, s = I(1), I(1)
    for k in range(22, 0, -1):
        c = 1 + w*c / ((2*k)*(2*k-1))
        s = 1 + w*s / ((2*k+1)*(2*k))
    return c + I(-1,1), x*s + I(-1,1)


def coordinates(t):
    c, s = trig(t)
    c6, s6 = trig(6*t)
    r6 = I(1)
    for _ in range(11):
        r6 = r6*c6
    r = root(r6, 6)
    # The upper arc has coordinates (-X,Y). m is dY/d(-X).
    tangent = 11*s6/c6
    dx = tangent*c + s
    assert dx.lo > 0
    return r*c, r*s, (c - tangent*s)/dx


def point(n):
    assert S % 10**16 == 0
    return n*(S//10**16)


def interval(n, high=None):
    return I(point(n), point(n if high is None else high))


def tip():
    # Angle a, lower and upper bracket on b for the same height, sign of width-height.
    table = [(1002836956218100, 1253121076895106, 1253121076895107, 1),
             (1002836956218200, 1253121076895005, 1253121076895006, -1)]
    a = interval(table[0][0], table[1][0])
    b = interval(table[1][1], table[0][2])
    assert a.hi < b.lo
    Xl,Yl,ml = coordinates(a)
    Xr,Yr,mr = coordinates(b)
    ml.in_open(I(3)/100, I(4)/100)
    mr.in_open(-I(3)/100, -I(2)/100)
    assert (ml-mr).hi < 2*S
    print("Verified upper slopes in (0.03,0.04) and (-0.03,-0.02)")
    for at,lo,hi,sign in table:
        X,Y,_ = coordinates(interval(at))
        assert coordinates(interval(lo))[1].lo > Y.hi
        assert coordinates(interval(hi))[1].hi < Y.lo
        residual = X - coordinates(interval(lo,hi))[0] - 2*Y
        assert (sign*residual).lo > 0
        print("Verified equal-height bracket and width residual sign",sign)
    (2*Yl).in_open(I(140526854895)/10**12, I(140526854896)/10**12)
    Xl.in_open(I(698296235860)/10**12,I(698296235861)/10**12)
    Xr.in_open(I(557769380965)/10**12,I(557769380966)/10**12)
    print("One transverse square. Side in (0.140526854895, 0.140526854896)")


def triangle():
    # Triangle vertices (0,2), (+/-sqrt(3),-1), with inradius one.
    rt = root(I(3), 2)
    side = 12 - 6*rt
    c = 1 - side/2
    R2 = side*side/2
    for num,den,expected in [(0,1,3),(1,1,2),(3,2,0)]:
        y = I(num)/den
        diff = [(y+c)*(y+c)-R2] + [y*y-y*c+c*c-R2]*2
        assert all(d.hi < 0 or d.lo > 0 for d in diff)
        assert sum(d.hi < 0 for d in diff) == expected
        print("Equilateral triangle   y =",str(num)+"/"+str(den),"  disks containing point =",expected)


def controls():
    # Cusp control and the two offset decisions on the eccentric ellipse.
    sqrt2 = root(I(2),2)
    assert (I(1)/2+sqrt2).lo > 3*S//2 and (I(1)/2-sqrt2).hi < -S//2
    # At delta=1/16, tan(pi/32) < 1/9 by pi/32 < 0.1, sin x <= x, cos x >= 1-x^2/2.
    assert 9*10*2 < 199
    # At delta=1/4, tan(pi/8) = sqrt(2)-1.
    assert (9*(root(I(2),2)-1)).lo > S
    print("Cusp and both ellipse offset inequalities verified")


if __name__ == "__main__":
    tip()
    triangle()
    controls()
