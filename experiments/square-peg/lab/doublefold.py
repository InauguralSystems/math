#!/usr/bin/env python3
"""Exact bracket and sector tests for the simultaneous spiral folds."""
from fractions import Fraction as F
import json
from math import ceil, floor


BRACKET = F("1.2116"), F("1.2117")


def _polynomial(q):
    return q**19-q**16-q**15+1


def _plus(q):
    return q/(1+q)


def _minus(q):
    return 1/(1+q**19)


def _fold(bounds, speed):
    # x, x/(1-x)^2 and 1/(1-x) are positive. The last two are
    # -E_tt/(omega*(1+omega^2)) and -E_Delta respectively.
    lo, hi = bounds
    if not (0 < lo <= hi < F(1, 2) or F(1, 2) < lo <= hi < 1):
        raise ArithmeticError("fold leaves a regular argument chart")
    # Partial derivative of log |W| in the clean spiral clock, decreasing
    # on each side of x=1/2. It must stay away from zero.
    if not (speed[0] < 2*hi/(2*hi-1) <= 2*lo/(2*lo-1) < speed[1]
            and speed[0]*speed[1] > 0):
        raise ArithmeticError("radial speed")
    scale = 10**6
    rounded = F(floor(lo*scale), scale), F(ceil(hi*scale), scale)
    return dict(x=rounded, log_radius_speed=speed)


def check():
    a, b = BRACKET
    if not (1 < a < b and _polynomial(a) < 0 < _polynomial(b)):
        raise ArithmeticError("root bracket")
    plus = _fold((_plus(a), _plus(b)), (F(11), F(12)))
    minus = _fold((_minus(b), _minus(a)), (F("-.06"), F("-.05")))

    # Positive factors q, x_+, 2x_+-1 and 1-2x_- increase in q.
    # These five margins remove the logarithms from the sector tests.
    margins = dict(
        W_plus_upper=a**25*(2*_plus(a)-1)**2-1,
        W_plus_lower=1-b**11*(2*_plus(b)-1),
        Delta_upper=2*a**3*_plus(a)**2-1,
        Delta_lower=1-2*b**2*_plus(b)**2,
        W_minus_upper=a*(1-2*_minus(a))**2-1,
    )
    if min(margins.values()) <= F(1, 16):
        raise ArithmeticError("phase margin")
    return dict(status="Proof draft", q=BRACKET, plus=plus, minus=minus,
                algebraic_margin_gt=F(1, 16), phase_unit="pi/2",
                sectors=dict(W_plus=[0, F(3, 2)], Delta=[F(3, 2), 2],
                             W_minus=[3, F(7, 2)]))


if __name__ == "__main__":
    print(json.dumps(check(), default=str, indent=2))
