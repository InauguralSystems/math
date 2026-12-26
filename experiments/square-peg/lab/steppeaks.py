#!/usr/bin/env python3
"""C36. Rational bounds for the two families of boxes in notes/steppeaks.md."""

import argparse
from fractions import Fraction as F
import json

A = F(1, 1000)
RADIUS = F(1, 10000)
FREQUENCY = 10_000_000
CASES = (
    (1, 2, F(1, 10), F(2, 5)),
    (2, 8, F(3, 10), F(1, 5)),
)
D_MIN = F(9, 10)
TARGETS = (F(3, 2), F(15, 2))


def _require(condition, message):
    if not condition:
        raise ValueError(message)


def _case(low, high, k, c0, radius):
    """Check all B in the closed range and every point of the corresponding cubes."""
    _require(0 < c0 < 1 and c0*c0 + D_MIN**2 < 1, "center sine")
    h_lo, h_hi = low + 2, high + 2
    d_lo, d_hi = k*h_lo, k*h_hi
    _require(d_lo > radius and d_hi + radius < 4, "box d")
    _require((1 + c0*k)*h_hi + radius < 12, "box s")
    _require((D_MIN - k*(1 + c0))*h_lo > radius, "box z")

    # C-C0 has numerator error (z-z0)-(s-s0)-(1+2C0)(d-d0)
    # over 2d. Once C and C0 are below 1/2 and D,D0 exceed 9/10,
    # |D-D0| <= |C-C0| follows by factoring D^2-D0^2.
    c_error = (3 + 2*c0)*radius/(2*(d_lo - radius))
    _require(c_error < F(1, 1000), "cosine error")
    c_min, c_max = c0 - c_error, c0 + c_error
    _require(0 < c_min and c_max < F(1, 2)
             and c_max*c_max + D_MIN**2 < 1, "angle bounds")
    h_error = (3*radius/2 + h_hi*c_error)/D_MIN
    _require(h_error < F(12, 1000), "height error")
    ch_error = c_max*h_error + h_hi*c_error
    dd_error = radius + d_hi*c_error
    _require(ch_error < F(15, 1000) and dd_error < F(4, 1000),
             "product errors")

    # U0 and W0 are separately affine in B and D0. Evaluate the corners
    # of the enlarged rectangle rather than sampling square roots.
    upper, lower = [], []
    for b in (low, high):
        for sine in (D_MIN, F(1)):
            upper.append(b + (c0 - sine*k)*(b + 2))
            lower.append(2 + (c0 + sine*k)*(b + 2))
    heights = ((2, 2, h_error),
               (min(upper), max(upper), ch_error + dd_error),
               (min(lower), max(lower), h_error + ch_error + dd_error))
    for lo, hi, error in heights:
        _require(lo >= F(8, 5) and hi <= F(73, 10), "center heights")
        _require(TARGETS[0] < lo - error and hi + error < TARGETS[1],
                 "height margin")

    # Positive signs used to exclude the vertical cuts at V, S, Q and R.
    # At V the vertical combination has ordinate -D(d^2+H^2).
    h_min, d_min = h_lo - h_error, d_lo - radius
    _require(h_min > 0 and d_min > 0 and D_MIN*(d_min**2 + h_min**2) > 0,
             "vertical combination at V")
    _require(c_min*d_min + D_MIN*h_min > 0 and (1 + 2*c_min)*d_min > 0,
             "rightward rays at S")
    _require(c_min*h_min + D_MIN*d_min > 0 and (1 + 2*c_min)*h_min > 0,
             "upward rays at Q")
    _require(D_MIN*h_min > c_max*(d_hi + radius), "leftward rays at R")
    return {"B": [low, high], "center_U": [min(upper), max(upper)],
            "center_W": [min(lower), max(lower)]}


def check(frequency=FREQUENCY, radius=RADIUS):
    """Check the estimates at one frequency and rational cube radius."""
    _require(type(frequency) is int and frequency > 0, "positive integer frequency")
    _require(isinstance(radius, (int, str, F)) and not isinstance(radius, bool),
             "use an exact rational radius")
    radius = F(radius)
    _require(radius > 0, "positive radius")
    _require(CASES[0][0] == 1 and CASES[0][1] == CASES[1][0] and CASES[1][1] == 8,
             "coverage of B")
    boxes = [_case(*case, radius) for case in CASES]
    u_min, u_max = 1 - 12*A, 1 + 4*A
    _require(0 < u_min and u_max/2 < 1, "graph domain")
    _require(u_max < TARGETS[0] and 8*u_min > TARGETS[1], "face signs")
    phase = 2*radius*frequency*A/u_max
    _require(phase >= F(3, 2), "insufficient phase span")
    _require(0 < 1 - 16*A and 8*(1 - 4*A) > 2, "square heights")
    drop = frequency*2*A/(1 - 2*A) - F(1, 2)
    _require(drop > 1, "insufficient phase drop for square")
    return {"status": "Proof draft", "id": "C36", "frequency": frequency,
            "radius": radius, "boxes": boxes, "height_bounds": TARGETS,
            "trough_max": u_max, "peak_min": 8*u_min,
            "phase_span_min": phase, "square_phase_drop_min": drop}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frequency", type=int, default=FREQUENCY)
    parser.add_argument("--radius", default=str(RADIUS))
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.frequency, args.radius), default=str, indent=2))
    except (ValueError, ZeroDivisionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
