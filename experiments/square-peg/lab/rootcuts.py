"""Proof draft A153. Rational polynomials and Sturm cuts in the open unit interval."""
from fractions import Fraction as F


class Poly(tuple):
    """Coefficients in increasing order. The empty tuple represents zero."""

    def __new__(cls, values=()):
        terms = [v if isinstance(v, F) else F(v) for v in values]
        while terms and not terms[-1]:
            terms.pop()
        return tuple.__new__(cls, terms)

    def __call__(self, x):
        y = F(0)
        for term in reversed(self):
            y = y*x+term
        return y

    def __neg__(self):
        return Poly(-x for x in self)

    def __add__(self, other):
        other = _poly(other)
        out = list(self)
        out.extend([F(0)]*(len(other)-len(out)))
        for i, term in enumerate(other):
            out[i] += term
        return Poly(out)

    __radd__ = __add__

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return -self+other

    def __mul__(self, other):
        if not isinstance(other, Poly):
            return Poly(x*other for x in self)
        if not (self and other):
            return Poly()
        out = [F(0)]*(len(self)+len(other)-1)
        for i, c in enumerate(self):
            for j, d in enumerate(other):
                out[i+j] += c*d
        return Poly(out)

    __rmul__ = __mul__

    def __truediv__(self, z):
        return Poly(x/z for x in self)

    def derivative(self):
        return Poly(i*self[i] for i in range(1, len(self)))

    def divide(self, other):
        if not other:
            raise ZeroDivisionError("polynomial division by zero")
        q = [F(0)]*(len(self)-len(other)+1)
        r = list(self)
        for i in reversed(range(len(q))):
            a = r[-1]/other[-1]
            q[i] = a
            for j, b in enumerate(other):
                r[i+j] -= a*b
            r.pop()
        return Poly(q), Poly(r)


X = Poly([0, 1])


def _poly(v):
    return v if isinstance(v, Poly) else Poly([v])


def gcd(a, b):
    while b:
        a, b = b, a.divide(b)[1]
    return a/a[-1] if a else a


def _sturm(p):
    chain = [p, p.derivative()]
    while chain[-1]:
        r = -chain[-2].divide(chain[-1])[1]
        chain.append(r/abs(r[-1]) if r else r)
    return chain[:-1]


def _changes(chain, x):
    signs = [z > 0 for p in chain if (z := p(x))]
    return sum(a != b for a, b in zip(signs, signs[1:]))


class Cut:
    """Unique simple root of a square-free polynomial strictly inside (lo, hi)."""

    def __init__(self, p, lo, hi):
        self.p, self.lo, self.hi = p, lo, hi
        self.left_positive = p(lo) > 0

    def refine(self):
        if self.lo == self.hi:
            return
        mid = (self.lo+self.hi)/2
        val = self.p(mid)
        if not val:
            self.lo = self.hi = mid
        elif (val > 0) == self.left_positive:
            self.lo = mid
        else:
            self.hi = mid

    def sign(self, q):
        """Exact sign of q at the cut, detecting shared roots before refinement."""
        q = _poly(q)
        tested = False
        while self.lo != self.hi:
            # Interval enclosure on a nonnegative argument.
            low = high = F(0)
            for c in reversed(q):
                low = c+low*(self.lo if low >= 0 else self.hi)
                high = c+high*(self.hi if high >= 0 else self.lo)
            if low > 0:
                return 1
            if high < 0:
                return -1
            if not tested:
                common = gcd(self.p, q)
                if len(common) > 1 and common(self.lo)*common(self.hi) < 0:
                    return 0
                tested = True
            self.refine()
        val = q(self.lo)
        return (val > 0)-(val < 0)


def cuts(p):
    """Isolate distinct roots in (0,1). No multiplicity assumption on the input."""
    if not p:
        raise ValueError("identically zero equation")
    while p and not p[0]:
        p = Poly(p[1:])
    while not p(F(1)):
        p = p.divide(X-1)[0]
    if len(p) < 2:
        return
    p = p.divide(gcd(p, p.derivative()))[0]
    chain = _sturm(p)
    todo = [(F(0), F(1), _changes(chain, F(0)), _changes(chain, F(1)))]
    while todo:
        lo, hi, a, b = todo.pop()
        if a == b:
            continue
        if a-b == 1:
            yield Cut(p, lo, hi)
            continue
        mid = (lo+hi)/2
        while not p(mid):
            mid = (lo+mid)/2
        d = _changes(chain, mid)
        todo.extend([(mid, hi, d, b), (lo, mid, a, d)])
