#!/usr/bin/env python3
"""Rational bounds for the fold and bridge estimates in A301, §§2 and 7."""
from fractions import Fraction as F
from math import factorial


def require(ok, step):
    if not ok:
        raise ArithmeticError(step)


def atan_bounds(x):
    # Alternating series. Sum through the negative term, add the next term.
    require(0 < x < 1, "arctan series domain")
    lower = sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(12))
    return lower, lower + x**25/25


def log_bounds(x):
    # log(x) = 2 atanh(y). Bound denominators of the tail by the first.
    require(x > 1, "log domain")
    y = (x-1)/(x+1)
    lower = 2*sum(y**(2*k+1)/(2*k+1) for k in range(8))
    return lower, lower + 2*y**17/(17*(1-y*y))


def fold():
    p = lambda u: u**3 + u**2 + u - 1
    q = lambda u: u/(1-u)
    a, b = F(".54368901269207"), F(".54368901269208")
    require(p(a) < 0 < p(b), "positive root of the cubic")
    lo, hi = F(".54368"), F(".54370")
    require(lo < a < b < hi, "coarse root interval")
    require(q(hi)**13*(2*hi-1) < 1 < q(lo)**14*(2*lo-1), "open sector of W")
    require(F(".64532")**2 < 2*(1-b)**2 < 2*(1-a)**2 < F(".64533")**2, "X")
    require(F(".76889")**2 < 2*a*a < 2*b*b < F(".76890")**2, "Z")
    require(F(".08737") < 2*a-1 < 2*b-1 < F(".08738"), "W")
    require(0 < (2*b-1)/(2*b) < (2*b-1)/(2*(1-b)) < F(".10"), "response ratios")
    # Machin's identity for pi. Bound the increasing functions at the endpoints.
    l5, r5 = atan_bounds(F(1, 5))
    l239, r239 = atan_bounds(F(1, 239))
    pi_lo, pi_hi = 16*l5-4*r239, 16*r5-4*l239
    w_lo = pi_lo/(2*log_bounds(q(b))[1])
    w_hi = pi_hi/(2*log_bounds(q(a))[0])
    require(F("8.96558665") < w_lo < w_hi < F("8.96558675"), "omega_0")
    return pi_lo, pi_hi


def segments(pi_lo, pi_hi):
    require(pi_hi < F("8.9")*log_bounds(F("1.43"))[0], "spiral competitor")
    d, theta, m = F(".44"), F(".46"), F("1.79")
    require(1/(1-d) < m and d*m < F(".8"), "endpoint ratio and increment")
    require(theta-theta**3/6 > d, "angle bound")
    require(theta+9*log_bounds(m)[1]+F(".02") < 3*pi_lo, "exclude extra turns")
    x = (pi_lo-theta-F(".02"))/9
    require(x > 0 and sum(x**k/factorial(k) for k in range(4)) > F("1.34"),
            "lower endpoint ratio")
    require(F("1.34")*(1-theta**2/2) > F("1.19"), "real part")
    require(F(".8") - F("8.9")*F(".19") < -F(".2")*m**2, "phase derivative")
    require(F(".09")*m < F(".17") < F(".63"), "other vertices beyond trims")


if __name__ == "__main__":
    segments(*fold())
    print("A301 Proof draft. Fold radii, omega_0, sector and bridge bounds passed.")
