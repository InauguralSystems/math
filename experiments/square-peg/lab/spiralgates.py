#!/usr/bin/env python3
"""Rational phase bounds for a triple on one logarithmic spiral arm."""
from fractions import Fraction as F
import json
from math import ceil, factorial, floor

from spiralcut import _atan, _log_ratio, _verify


RATE = F("2.266"), F("2.267")
TIME = F(".429"), F(".432")


def _out(lo, hi, scale=100000):
    return F(floor(lo*scale), scale), F(ceil(hi*scale), scale)


def _pi():
    a, b = _atan(F(1, 5))
    c, d = _atan(F(1, 239))
    return 16*a-4*d, 16*b-4*c


def _exp(t):
    # For 0 <= t <= 1 the tail starting at term 12 is at most twice it.
    lo = sum(t**j/factorial(j) for j in range(12))
    return lo, lo+2*t**12/factorial(12)


def _trig(t, odd):
    # Alternating lower and upper sums for cosine (0) and sine (1).
    lo = sum((-1)**j*t**(2*j+odd)/factorial(2*j+odd) for j in range(6))
    return lo, lo+t**(12+odd)/factorial(12+odd)


def _box(a, b):
    """Bound x and y on the full product of the time and rate intervals."""
    alpha, beta = a*RATE[0], b*RATE[1]
    if not (0 < a <= b < 1 and 0 < alpha <= beta < 1):
        raise ValueError("Taylor or monotonicity range")
    u, v = _exp(a)[0], _exp(b)[1]
    x = _out(u*_trig(beta, 0)[0], v*_trig(alpha, 0)[1])
    y = _out(u*_trig(alpha, 1)[0], v*_trig(beta, 1)[1])
    if not 0 < x[0] <= x[1] < 1 < y[0] <= y[1]:
        raise ArithmeticError("X must lie in quadrant III and W in quadrant II")
    return x, y


def _phase_x(box, pi):
    # X = -u-iv, arg X = -pi + atan(v/u), |X| < 1.
    (xl, xh), (yl, yh) = box
    u, U, v, V = yl-1, yh-1, 1-xh, 1-xl
    lo = -pi[1]+_atan(v/U)[0]+RATE[0]*_log_ratio(F(1), U*U+V*V)[0]
    hi = -pi[0]+_atan(V/u)[1]+RATE[1]*_log_ratio(F(1), u*u+v*v)[1]
    return _out(lo, hi)


def _phase_w(box, pi):
    # W = -u+iv, arg W = pi/2 + atan(u/v), |W| > 1.
    (xl, xh), (yl, yh) = box
    u, U, v, V = yl-xh, yh-xl, xl+yl-1, xh+yh-1
    lo = pi[0]/2+_atan(u/V)[0]-RATE[1]*_log_ratio(U*U+V*V, F(1))[1]
    hi = pi[1]/2+_atan(U/v)[1]-RATE[0]*_log_ratio(u*u+v*v, F(1))[0]
    return _out(lo, hi)


def check():
    pi = _pi()
    c, d = _log_ratio(F(2), F(1))
    star = _out(pi[0]/(4*d), pi[1]/(4*c), 10**8)
    _verify(star, *RATE, "kernel rate")
    a, b = TIME
    x, y = _box(a, b)
    start, end = [_phase_x(_box(t, t), pi) for t in TIME]
    _verify(start, "0", ".1", "initial X phase")
    _verify(end, "-.1", "0", "final X phase")
    # Each strip includes both boundary times and the entire rate interval.
    step = (b-a)/4
    ranges = [_phase_w(_box(a+j*step, a+(j+1)*step), pi) for j in range(4)]
    phase = min(lo for lo, hi in ranges), max(hi for lo, hi in ranges)
    _verify(phase, "1.46", "1.52", "W phase")
    return dict(status="Proof draft", rate=RATE, time=TIME, kernel_rate=star,
                x=x, y=y, F_X_start=start, F_X_end=end, F_W=phase)


if __name__ == "__main__":
    print(json.dumps(check(), default=str, indent=2))
