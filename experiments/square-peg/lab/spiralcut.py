#!/usr/bin/env python3
"""Rational bounds for the spiral family in notes/spiralcut.md."""
from fractions import Fraction as F
import json


def _atan(x):
    """Alternating lower and upper sums for 0 <= x < 1."""
    if not 0 <= x < 1:
        raise ValueError("arctangent argument outside [0,1)")
    low = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(32))
    return low, low+x**65/65


def _log_ratio(a, b):
    """Bound log(sqrt(a/b)) for squared radii a >= b > 0."""
    if not a >= b > 0:
        raise ValueError("squared radii out of order")
    t = (a-b)/(a+b)
    low = sum(t**(2*j+1)/(2*j+1) for j in range(16))
    return low, low+t**33/(33*(1-t*t))


def _angles(h):
    # Machin's formula for pi, then principal arguments in the four quadrants.
    a, b = _atan(F(1, 5))
    c, d = _atan(F(1, 239))
    lo, hi = 16*a-4*d, 16*b-4*c
    u, v = _atan(F(3, 10)/h)
    x, y = _atan(F(7, 10)/h)
    e, f = _atan((F(24, 25)-h)/F(".58"))
    j, k = _atan((F(24, 25)-h)/F(".98"))
    return dict(V=(lo/2+u, hi/2+v), R=(lo/2-y, hi/2-x),
                S=(-hi+e, -lo+f), Q=(-k, -j))


def _squares(h):
    y = h-F(24, 25)
    return dict(V=F(".30")**2+h*h, R=F(".70")**2+h*h,
                S=F(".58")**2+y*y, Q=F(".98")**2+y*y)


def _rates(h):
    angles, radii = _angles(h), _squares(h)

    def rate(p, q):
        a, b = angles[p]
        c, d = angles[q]
        lo, hi = _log_ratio(radii[q], radii[p])
        return (c-b)/hi, (d-a)/lo

    return rate("S", "Q"), rate("Q", "R")


def _verify(bounds, lower, upper, label):
    a, b = bounds
    if not F(lower) < a <= b < F(upper):
        raise ArithmeticError(f"enclosure failed at {label}")


def check():
    low, high = F(".920"), F(".923")
    radii = dict(V=(".967", ".971"), S=(".581", ".582"),
                 Q=(".980", ".981"), R=("1.155", "1.159"))
    angles = dict(V=("1.885", "1.887"), S=("-3.078", "-3.072"),
                  Q=("-.041", "-.037"), R=(".920", ".922"))
    # Each radius and each chosen angle is monotone in h on this interval.
    for h, bracket in [(low, ("-.051", "-.050")), (high, (".048", ".049"))]:
        phi = _angles(h)
        for k, z in _squares(h).items():
            a, b = map(F, radii[k])
            _verify((z, z), a*a, b*b, "squared radius "+k)
            _verify(phi[k], *angles[k], "argument "+k)
        (a, b), (c, d) = _rates(h)
        _verify((a-d, b-c), *bracket, "rate difference")
    # Outward bounds using the printed radius and angle intervals.
    lower = F("3.031")/_log_ratio(F(".981")**2, F(".581")**2)[1]
    upper = F("3.041")/_log_ratio(F(".980")**2, F(".582")**2)[0]
    _verify((lower, upper), "5.78", "5.84", "common rate")
    u, v = F("5.78"), F("5.84")
    gap_lo = F(".963")+u*_log_ratio(F("1.155")**2, F(".971")**2)[0]
    gap_hi = F(".967")+v*_log_ratio(F("1.159")**2, F(".967")**2)[1]
    _verify((gap_lo, gap_hi), "1.95", "2.05", "closing arc")
    azimuth = F("1.887")+v*_log_ratio(F(".981")**2, F(".967")**2)[1]
    _verify((F("1.885"), azimuth), "1.88", "2", "incoming arm at Q radius")
    first = -24*high**2/25+32*low/25+F(126, 625)
    difference = 48*low/25+48*u/125-F(57, 25)
    if first <= F(".55") or difference <= F("1.70"):
        raise ArithmeticError("Jacobian factors")
    return dict(status="Proof draft", height=[".920", ".923"],
                rate_difference=[["-.051", "-.050"], [".048", ".049"]],
                radii=radii, angles=angles, rate=["5.78", "5.84"],
                phase_gap=["1.95", "2.05"], local_degree=1)


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
