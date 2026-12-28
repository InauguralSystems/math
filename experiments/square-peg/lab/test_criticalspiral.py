"""Outward rational enclosures for the first spiral rates in A316."""
from fractions import Fraction as Q
from math import factorial
import unittest


class I:
    """Closed intervals. All divisions here have positive denominators."""
    scale = 10**24

    def __init__(self, a, b=None):
        if isinstance(a, I):
            self.lo, self.hi = a.lo, a.hi
            return
        if b is None:
            b = a
        self.lo = Q(Q(a)*self.scale // 1, self.scale)
        self.hi = -Q(-Q(b)*self.scale // 1, self.scale)
        assert self.lo <= self.hi

    def __add__(self, b):
        b = I(b)
        return I(self.lo+b.lo, self.hi+b.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, b):
        return self + (-I(b))

    def __rsub__(self, b):
        return I(b) - self

    def __mul__(self, b):
        b = I(b)
        products = [x*y for x in (self.lo, self.hi) for y in (b.lo, b.hi)]
        return I(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, b):
        b = I(b)
        assert b.lo > 0
        return self * I(1/b.hi, 1/b.lo)

    def inside(self, lo, hi):
        return Q(lo) < self.lo and self.hi < Q(hi)


def odd_series(t, sign):
    # atan or atanh. The absolute tail is at most 4/(3*2^65) < 10^-18.
    assert max(abs(t.lo), abs(t.hi)) <= Q(1, 2)
    a = sign*t*t
    s = I(0)
    for j in range(31, -1, -1):
        s = a*s + Q(1, 2*j+1)
    return t*s + I("-1e-18", "1e-18")


PI = 16*odd_series(I(1)/5, -1) - 4*odd_series(I(1)/239, -1)
LOG2 = 2*odd_series(I(1)/3, 1)


def log(x):
    assert x.lo > 0
    k = 0
    while x.lo < Q(1, 2):
        x = 2*x
        k += 1
    return 2*odd_series((x-1)/(x+1), 1) - k*LOG2


def atan(t):
    # Only positive slopes occur at the probes.
    assert t.lo > 0
    if t.lo > 1:
        return PI/2 - atan(I(1)/t)
    if t.hi > Q(1, 2):
        return PI/4 + odd_series((t-1)/(t+1), -1)
    return odd_series(t, -1)


def exp_neg(t):
    assert t.inside(0, ".4")
    a = I(1)
    for j in range(17, 0, -1):
        a = 1 - t*a/j
    err = Q(2, 5)**18/factorial(18)
    return a + I(-err, err)


def coords(t, w):
    assert t.inside(0, "1.1")
    # Taylor through degree 24 with Lagrange remainder.
    x, y = I(0), I(0)
    for j in range(24, -1, -1):
        x, y = Q(1, factorial(j))-t*y, t*x
    err = Q(11, 10)**25/factorial(25)
    r = exp_neg(t/w)
    c, s = r*(x+I(-err, err)), r*(y+I(-err, err))
    return (1-s, 1-c), (c-s, 1-c-s), (c, -s)


def norm2(z):
    x, y = z
    return x*x + y*y


def phase_b(t, w):
    b = coords(t, w)[0]
    x, y = b
    assert min(x.lo, y.lo) > 0
    return (atan(y/x)-w*log(norm2(b))/2)/PI


def phase_c(t, w):
    c = coords(t, w)[1]
    x, y = c
    assert y.hi < 0
    if x.lo > 0:
        arg = -atan(-y/x)
    else:
        assert x.hi < 0
        arg = atan((-y)/(-x)) - PI
    return (arg-w*log(norm2(c))/2)/PI


class FirstSpiralRate(unittest.TestCase):
    def root(self, n, w, lo, hi, left=False):
        a, b = I(lo), I(hi)
        if left:
            assert b.hi < PI.lo/4
            a, b = b, a
        else:
            assert a.lo > PI.hi/4
        self.assertGreater(phase_b(a, w).lo, n)
        self.assertLess(phase_b(b, w).hi, n)
        return I(lo, hi)

    def test_fold_and_ends(self):
        for n, fold, at_fold, left, at_left, right, at_right in [
            (1, ("4.3278", "4.3279"), ("1.86", "1.87"), (".55356", ".55357"),
             ("1.35", "1.37"), ("1.04898", "1.04899"), (".93", ".95")),
            (2, ("8.0881", "8.0882"), ("2.74", "2.76"), (".52945", ".52946"),
             ("2.29", "2.32"), ("1.06252", "1.06253"), ("1.99", "1.999"))]:
            a, b = fold
            self.assertLess(phase_b(PI/4, I(a)).hi, n)
            self.assertGreater(phase_b(PI/4, I(b)).lo, n)
            c = coords(PI/4, I(a, b))[1]
            self.assertTrue((-I(1)/2-I(a, b)*log(norm2(c))/(2*PI)).inside(*at_fold))
            w = I(5*n)
            self.assertLess(phase_b(I("1.07"), w).hi, n)
            for endpoints, bounds, is_left in [(left, at_left, True), (right, at_right, False)]:
                t = self.root(n, w, *endpoints, left=is_left)
                self.assertTrue(phase_c(t, w).inside(*bounds))

    def test_first_rates(self):
        for n, profiles, radii in [
            (1, [("4.90775668", "1.03114188801", "1.03114188802"),
                 ("4.90775669", "1.03114189003", "1.03114189004")],
             (658, 300, 810)),
            (2, [("9.97260961", "1.06070641327", "1.06070641328"),
                 ("9.97260962", "1.06070641393", "1.06070641394")],
             (600, 411, 899))]:
            for sign, (rate, lo, hi) in zip((1, -1), profiles):
                w = I(rate)
                t = self.root(n, w, lo, hi)
                self.assertGreater((sign*(phase_c(t, w)-n)).lo, 0)
            w = I(profiles[0][0], profiles[1][0])
            t = self.root(n, w, Q(profiles[0][1])-Q("1e-7"), Q(profiles[1][2])+Q("1e-7"))
            for p, a in zip(coords(t, w), radii):
                self.assertTrue(norm2(p).inside(Q(a*a, 10**6), Q((a+1)**2, 10**6)))
