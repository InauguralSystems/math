#!/usr/bin/env python3
"""Exact controls for side recovery at fixed offsets. No numerical root finding.

A Gaussian rational is a pair of Fractions. Polynomial lists are in ascending
order. The annulus is 1/10 < |z| < 3/4. Only the listed inputs are certified.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

ZERO, ONE, I = (F(0), F(0)), (F(1), F(0)), (F(0), F(1))
UNITS = (ONE, I, (-1, 0), (0, -1))


def add(*terms):
    return sum((z[0] for z in terms), F(0)), sum((z[1] for z in terms), F(0))


def scale(z, k):
    return z[0]*k, z[1]*k


def mul(p, q):
    a, b = p
    x, y = q
    return a*x-b*y, a*y+b*x


def norm2(z):
    return z[0]**2+z[1]**2


def div(p, q):
    return scale(mul(p, (q[0], -q[1])), F(1)/norm2(q))


def convolution(u, v):
    c = [ZERO]*(len(u)+len(v)-1)
    for j, a in enumerate(u):
        if a != ZERO:
            for k, b in enumerate(v):
                if b != ZERO:
                    c[j+k] = add(c[j+k], mul(a, b))
    return c


def recover(p, q, side):
    """Return monic side polynomial for all roots of monic real p.

    Caller must first remove the center and all roots outside the annulus.
    q is the other residual. A common root has its multiplicity in p.
    """
    if not p or p[-1] != 1:
        raise ValueError("expected a monic polynomial")
    n = len(p)-1
    if not n:
        return [ONE]

    # Newton sums of powers of z over p's roots, repeated by multiplicity.
    sums = [F(n)]
    for j in range(1, n*max(len(q)-1, len(side)-1)+1):
        total = j*p[n-j] if j <= n else 0
        sums.append(-total-sum(p[n-k]*sums[j-k] for k in range(1, min(j, n+1))))

    # Evaluate each contour trace of (q + t*side)^j without factoring p.
    powers = [[ONE]]
    moments = [None]
    for j in range(1, n+1):
        powers = [convolution(v, q) for v in powers]+[convolution(powers[-1], side)]
        moments.append([scale(add(*(scale(c, sums[k]) for k, c in enumerate(v))),
                              comb(j, a)) for a, v in enumerate(powers)])

    # Signed elementary polynomials E_j in t give chi(t,w) = sum E_j w^(n-j).
    elementary = [[ONE]]
    for j in range(1, n+1):
        terms = [convolution(moments[k], elementary[j-k]) for k in range(1, j+1)]
        elementary.append([scale(add(*col), F(-1, j)) for col in zip(*terms)])

    # At w=tX take the lowest nonzero t coefficient and normalize it.
    for d in range(n+1):
        coeff = [elementary[n-j][d-j] for j in range(d+1)]
        if any(c != ZERO for c in coeff):
            return [div(c, coeff[-1]) for c in coeff]
    raise ArithmeticError("missing monic term")


def cases():
    """Quarter-clock controls for f(z)=z+z^2 phi(z)/20."""
    a, b = F(1, 4), F(1, 16)
    return {
        "shared": [-b, 0, 0, 0, 1],
        "split": [-b, F(1, 100), 0, 0, 1],
        "mixed": [a*b, -b, 0, 0, -a, 1],
        "repeated": [b*b, 0, 0, 0, -2*b, 0, 0, 0, 1],
        "boundary": [-1, 0, 0, 0, 1],
    }


def control(name):
    phi = cases()[name]
    eps = F(1, 20)
    assert eps*sum((j+2)*abs(v) for j, v in enumerate(phi)) < 1
    # Rouche on the two cuts for the shared and split quartics. The
    # mixed polynomial adds z-1/4. The repeated one squares the quartic.
    lo, hi = F(1, 10), F(3, 4)
    assert lo**4+lo/100 < F(1, 16) < hi**4-hi/100 and lo < F(1, 4) < hi
    side, other = [ZERO], [ZERO]
    for j, c in enumerate([F(1)]+[eps*x for x in phi], 1):
        a, b, d = (scale(UNITS[(k*j) % 4], c) for k in (1, 2, 3))
        chord = add(a, (-c, 0))
        p = add(d, (-c, 0), mul((0, -1), chord))
        q = add(b, (-c, 0), mul((-1, -1), chord))
        if j == 1:  # The linear map has zero residuals identically.
            assert p == q == ZERO
        else:
            assert p == scale((-2, 2), c)
            assert q == mul(scale((2, 2), c), UNITS[(j-2) % 4])
        side.append(chord)
        other.append(q)
    # Here the two residuals have factors phi(z), phi(iz). For the
    # boundary example, both factors are z^4-1 with all roots outside.
    if name == "boundary":
        assert phi == [-1, 0, 0, 0, 1] and hi < 1 and add(*side) == (-1, 1)
        phi = [1]
    return len(phi)-1, recover(phi, other, side)


def nonquarter():
    """Normalized residuals for f(z)=z/(1-z/2), returning root and side."""
    u = F(8, 17), F(15, 17)
    assert norm2(u) == 1 and u != I
    for v, target in [((u[0], -u[1]), I), ((-1, 0), (1, 1))]:
        # Numerator (v-1)(1-uz/2)-target*(u-1)(1-vz/2).
        x, y = add(v, (-1, 0)), mul(target, add(u, (-1, 0)))
        c = add(x, scale(y, -1))
        m = scale(add(mul(y, v), scale(mul(x, u), -1)), F(1, 2))
        assert norm2(v) == 1 and c != ZERO and m != ZERO
        root = div(scale(c, -1), m)
        assert root == (F(1, 2), 0)  # Both denominator poles have modulus 2.
    return root, div(mul(root, add(u, (-1, 0))),
                     mul(add(ONE, scale(u, F(-1, 4))), (F(3, 4), 0)))


def modes(points):
    return [scale(add(*(mul(UNITS[(-k*j) % 4], p) for j, p in enumerate(points))),
                  F(1, 4)) for k in range(4)]


def boundary(support):
    """Squared side and penalty for all four independent draws, B=2."""
    for points in product(support, repeat=4):
        _, u, v, w = modes(points)
        yield 2*norm2(u), 1-(norm2(v)+norm2(w))/4


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the exact checks.")
    for label in cases():
        n, coeff = control(label)
        assert all(im == 0 for re, im in coeff)
        print(label, "counts", n, n, "joint marks", len(coeff)-1,
              "coefficients", [str(re) for re, im in coeff])
    print("Nonquarter side squared", norm2(nonquarter()[1]))
    for label, points in [("square", UNITS), ("line", [(F(k, 3), 0) for k in (-3, -1, 1, 3)])]:
        print(label, "limiting squared side", max(x for x, y in boundary(points) if y == 1))
