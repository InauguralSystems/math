#!/usr/bin/env python3
"""Proof draft A138. Rational bounds for the sharp hull-turn obstruction."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import sys


def check(data, details=False):
    if not isinstance(data, dict) or not isinstance(data.get("k"), (int, str)):
        raise ValueError("give k as a rational string")
    k = F(data["k"])
    if not F(".99") < k < 1:
        raise ValueError("require 0.99 < k < 1")
    rho = (1/k-1)/30
    m, peak = 1+10*rho, 1+20*rho
    a, e, R = 1-F(".005")*(1-k), F(".04"), 40
    h0, W = 1-F(".01")/k, 2*R-2*k+F(".01")
    eps, delta = F(".001"), F("1e-14")*rho
    h, lip = 9*delta, 6*delta
    w = F(".55")*eps*h  # upper bound, since center length is below 3
    l = 1-w             # lower bound
    margins = {}

    def require(group, **values):
        for key, value in values.items():
            if value <= 0:
                raise ArithmeticError(f"{group}: {key} failed")
        margins[group] = values

    require("initial lines", cut=peak-m-3*rho,
            cut_length=(3-peak)**2-1-peak**2,
            lower_slab=(1-3*rho)*(1-k*peak)-(1-k)/4,
            width=F("1e-5")*(1-k)-w, normal_tube=rho/6-2*eps*h,
            h_ratio=F("1e-13")-h/rho, derivative=F("1e-13")-lip)
    drift = F("2.2")*eps**2
    ratio = drift*lip
    err = (drift**2/2+eps*(1+ratio)*drift)*h/rho
    phase = 40*drift/(1-ratio)
    speed = eps*(lip+72)
    rel = (speed*drift+err)/(F("1.1")*eps)
    require("pair", speed=F(".073")-speed, increasing=F(".001")-drift*(lip+160),
            phase=F(".0001")-phase, ratio=F("1e-15")-ratio,
            frame=F("1e-10")*eps**2-err, lag=F(".001")-rel,
            projected=F(".002")*(1-ratio)-F("1.1")*eps*(1+rel),
            signed_slope=F(".1")-8*phase-(2*rel+err/eps**2)/(1-rel))
    # A phase difference in [1/5,2] gives a lag in
    # [h(t)/(200+lip), h(t)/20] by monotonicity and the derivative bound.
    lag_hi = F(1, 20)
    frame = (lag_hi**2/2+eps*lag_hi)*h/rho
    require("prefix triangles", short=1/(200+lip)-frame-F(".004"),
            long=F(".053")-lag_hi-frame,
            normal=F(".001")-frame/eps-lag_hi*lip,
            shallow=F(".25")*F(".004")-frame/eps-lag_hi*lip,
            steep=F(".179")-3*F(".053"))
    d = 2*w+a*k
    require("opening", turn=l-k-2*w, first=1-a-3*w/m, left=1-6*w,
            right=k-d, left_slope=a*l-k, right_product=k-d*(w+a*k),
            pause=a*k-e, pause_end=3-d,
            vertical=e*(l-k)-k*k*(1-a), last=k-e*(3+e))
    # The semicircle is compared to a chord of length 1.5 in arclength.
    # Use alternating Taylor bounds for sin(.2) and cos(.2).
    t, length = F(".2"), F("1.5")
    sin_lo, sin_hi = t-t**3/6, t
    cos_lo, cos_hi = 1-t*t/2, 1-t*t/2+t**4/24
    rlo = (R-k)*sin_lo
    rhi = (R-k)*sin_hi+e*(1-cos_lo)
    nlo = (R-k)*(1-cos_hi)-e*sin_hi
    require("bend", chord_lag=length*(1-(length/R)**2/2)-k,
            chord_height=e-length**2/(2*R),
            first_lag=3*cos_lo+e-2, first_upper=12-(R-k-m)*sin_hi-3-e,
            first_slope=k*m-e*12, step_lower=rlo-7, step_upper=8-rhi,
            step_height=nlo-F(".7"), step_slope=k*nlo-e*8,
            final_lag=R-k+e-38, final_upper=44-(R-k+4-h0+e),
            final_slope=k*(R-k-e)-e*44)
    require("closing", inner_radius=R**2-(R-k)**2-e**2,
            x_max=(W-R+k)**2-(R-k)**2-e**2, y_top=h0-e,
            y_bottom=4-h0-k, vertical=k-e, left=W-F(".01")-e,
            x_right=k-F(".01"), square=2-w-1-a*k)
    result = dict(status="Proof draft", k=k, radius=rho, width_upper=w,
                  max_turn_tangent=1/k, positive_margins=sum(map(len, margins.values())),
                  square_down=[(-k, 2), (-k, 2+k), (0, 2+k), (0, 2)])
    if details:
        result["margins"] = margins
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    try:
        print(json.dumps(check(json.loads(args.input.read_text()), args.details),
                         default=str, indent=2))
    except (ValueError, OSError, ArithmeticError) as exc:
        print(f"turnbarrier: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
