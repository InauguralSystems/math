#!/usr/bin/env python3
"""Proof draft A49 / L72. Check constants and place interleaved spirals on a line."""
import argparse
from fractions import Fraction as F
from itertools import combinations
import json
from math import ceil, factorial
import sys

from search import _number


def exp_lower(x, degree):
    """Partial exponential series at an exact nonnegative argument."""
    if x < 0 or degree < 0:
        raise ValueError("nonnegative argument and degree required")
    return sum(F(x)**i/factorial(i) for i in range(degree+1))


def constants():
    """Numerical inequalities used in §§2–5, independent of the turn count."""
    pi_lo, pi_hi = F("3.14"), F(22, 7)
    # h0 < exp(-700) < 10^-100. Use the coarser common bound h < 10^-6.
    h = F(1, 10**6)
    err = F("0.01")
    clock_gap = 2-pi_hi/2-err
    # L >= 50000, k = exp(-L). Then L*k^.98 <= 6/(.98^3 L^2).
    L = 50000
    bound = 6/(F("0.98")**3*L**2)
    # Bound the derivatives of the two terminal graphs with u <= 14k.
    cos_lo = 1-(14*h)**2/2
    x_lo, x_hi = F("0.99"), F("1.01")
    checks = {
        "initial_height": (exp_lower(2, 4) >= 7 and exp_lower(7, 2) > 10
                           and F(3, 10**100) < h),
        "opposite_rays": ((1+h)/2 < F("0.51") and exp_lower(F(1, 2), 2) > F(3, 2)
                          and pi_lo > F(5, 2) and 4*h < 1),
        # arcsin(2h) <= pi*h and min angular spacing is pi/2.
        "large_angles": 2*pi_hi*h < err and clock_gap > F("0.4"),
        "large_height_dominance": (exp_lower(F("0.4"), 2) > F("1.4")
                                   and 3**5*h**2 < 1),
        "small_angles": 2*pi_hi < 7 and 7*h < err and 2-7*h > F("1.9"),
        "sixth_power_drop": exp_lower(F("1.9"), 4) > 6,
        # exp(-z)*z decreases for z >= 700, and exp(700) > 10^100.
        "leading_slope": (F(700, 10**100) < F("0.001")
                          and cos_lo-7*h*F("0.001") > x_lo
                          and F("0.001")+7*h*(1+h) < x_lo*err),
        # If u<h/5, compare the side upper bound to (h-h^6)/sqrt(2).
        "side_comparison": (3*h**5 < F(1, 2)
                            and 3*h**5+(1+h)/5 < F(2, 3)*(1-h**5)
                            and 60*h**4 < 1),
        "terminal_log": 100*exp_lower(2*pi_lo, 10) > L,
        "terminal_height": (14*bound < F(1, 2) and 2*bound < F("0.001")
                            and 2-14*h > F("1.9")),
        "terminal_derivatives": (cos_lo > x_lo and 1+2*h+F("0.001")*14*h < x_hi
                                 and F("0.001")+14*h*(1+2*h) < F("0.005")
                                 and F("0.005") < err*x_lo),
        "terminal_slope_separation": (cos_lo*L/2-14*(1+2*h) > 10*x_hi
                                      and 6*bound < x_lo and 2*h**5 < 1),
    }
    return dict(checks=checks, all_passed=all(checks.values()),
                large_clock_gap_lower=clock_gap, terminal_L_k_power_bound=bound)


def module(raw):
    """The shape is fixed. Optionally solve for the full V area target in units of pi."""
    if not isinstance(raw, dict) or raw.keys()-{"center", "scale", "turns", "target_over_pi"}:
        raise ValueError("use center, scale, turns and target_over_pi for each module")
    center, scale = _number(raw.get("center")), _number(raw.get("scale"))
    if scale <= 0:
        raise ValueError("scale must be positive")
    target = required = None
    if "target_over_pi" in raw:
        target = _number(raw["target_over_pi"])
        if target <= 0:
            raise ValueError("target_over_pi must be positive")
        required = ceil(target/scale**2)
    turns = raw.get("turns", required)
    if type(turns) is not int or turns < 1:
        raise ValueError("give positive integer turns or a positive target_over_pi")
    # A deliberately rounded enclosure, containing all scaled heights and abscissas.
    radius = F(101, 100)*scale
    lower = scale**2*turns
    return dict(center=center, scale=scale, turns=turns, disk_radius_upper=radius,
                x_enclosure=[center-radius, center+radius],
                area_magnitude_over_pi_lower=lower,
                interior_area_magnitude_over_pi_lower=scale**2*(turns-2) if turns >= 3 else None,
                target_over_pi=target, sufficient_turns=required,
                target_met=target is None or lower >= target)


def check(data):
    if not isinstance(data, dict) or data.keys()-{"modules", "status"}:
        raise ValueError("expected modules and optional status")
    if data.get("status", "Proof draft") != "Proof draft":
        raise ValueError("status must be 'Proof draft'")
    raw = data.get("modules")
    if not isinstance(raw, list) or not raw:
        raise ValueError("give a nonempty list of modules")
    rows = list(map(module, raw))
    tests = constants()
    worst = None
    for (i, a), (j, b) in combinations(enumerate(rows), 2):
        r, s = a["disk_radius_upper"], b["disk_radius_upper"]
        horizontal = abs(a["center"]-b["center"])-r-s
        vertical = 2*max(r, s)
        margin = horizontal-vertical
        if worst is None or margin < worst["margin"]:
            worst = dict(indices=[i, j], horizontal_lower=horizontal,
                         vertical_upper=vertical, margin=margin)
    separated = worst is None or worst["margin"] > 0
    targets = all(row["target_met"] for row in rows)
    ok = tests["all_passed"] and separated
    return dict(test="A49", lemma="L72", proof="Proof draft",
                status="certified" if ok and targets else "inconclusive",
                constants=tests, modules=rows, worst_pair=worst,
                separated=separated, targets_met=targets, square_free_with_straight_parts=ok)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        out = check(data)
        result = json.dumps(out, indent=2, default=str)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(result)
    return 0 if out["status"] == "certified" else 1


if __name__ == "__main__":
    sys.exit(main())
