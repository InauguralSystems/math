#!/usr/bin/env python3
"""Rational bounds for reflected L72 pairs and adjoining intervals of action/size.

Run python3 -B spiralpairs.py --bands 5. Each row after the seed N is
one band. The proof bounds apply to every subsequent row by induction.
"""
import argparse
from fractions import Fraction as F
import json
from math import ceil, floor, isqrt

MIN_N = 10000
GROWTH = F(51, 50)
U = (F(1, 4), F(1, 2))
TOL = F(1, 10000)
EPS = F(1, 10**8)
PERIOD_LO, PERIOD_HI = 6, 8  # 3 < pi < 4
ERROR = 50
TARGET = 93


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def out(iv, grid=10**6):
    a, b = iv
    return F(floor(grid*a), grid), F(ceil(grid*b), grid)


def sqrt_bounds(x, grid=10**8):
    if x < 0 or type(grid) is not int or grid < 1:
        raise ValueError("Use a nonnegative radicand and a positive integer grid")
    n = isqrt((x.numerator*grid**2)//x.denominator)
    a = F(n, grid)
    return a, a if a*a == x else F(n+1, grid)


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def mul(x, y):
    values = [a*b for a in x for b in y]
    return min(values), max(values)


def scale(c, iv):
    return mul((c, c), iv)


def perturb(x, e):
    return x[0]-e, x[1]+e


def circle_comparison():
    """Bound the deviations of y and dy/du from the signed unit semicircles."""
    # f=exp(-z), |f'|=z exp(-z), z=100 exp(t)>=100. Both decrease in z.
    require(F(100, 2**100) < EPS, "insufficient exponential bound")
    m = sqrt_bounds(1-U[1]**2)[0]
    # x' = f' cos(t)-y. Hence |x'|>=m-EPS on the relevant two quadrants
    # whenever x belongs to U. Each quadrant crosses U once.
    dx = m-EPS
    require(dx > 0, "graph projection")
    # |y|^2=(1+f)^2-u^2, y'=( (1+f) f'/x' - u ) / y.
    ey = (2*EPS+EPS**2)/(2*m)
    es = (1+EPS)*EPS/(dx*m)+U[1]*ey/(m*m)
    require(max(ey, es) < TOL, "semicircle comparison")
    return dict(f_and_abs_fprime_upper=EPS, abs_dx_dt_lower=dx,
                height_error_upper=out((0, ey), 10**9)[1],
                slope_error_upper=out((0, es), 10**9)[1])


def box(lo, hi):
    """One interval enclosure, including correlated endpoints conservatively."""
    lo, hi = F(lo), F(hi)
    if not U[0] <= lo <= hi <= U[1]:
        raise ValueError("Use a subinterval of [1/4,1/2]")
    v = sqrt_bounds(1-hi**2)[0], sqrt_bounds(1-lo**2)[1]
    w = lo/v[1], hi/v[0]
    yW, yX = perturb(v, TOL), perturb(scale(-1, v), TOL)
    a, b = perturb(scale(-1, w), TOL), perturb(w, TOL)
    h = scale(F(1, 2), add(yW, scale(-1, yX)))
    hp = scale(F(1, 2), add(a, scale(-1, b)))
    d = 10-hi, 10-lo
    j = add(mul(d, d), mul(h, h))
    jp = scale(2, add(scale(-1, d), mul(h, hp)))
    angular = add(mul(d, hp), h)
    det = add(mul(d, add(a, scale(-1, b))), scale(2, mul(h, mul(a, b))))
    require(0 < h[0] <= h[1] < d[0] and 0 < j[0] <= j[1] < 97,
            "rectangle size")
    require(max(angular[1], jp[1], det[1]) < 0, "transversality or monotonicity")
    # Integrate the positive decreasing derivative of atan.
    t = h[0]/d[1]
    require(2*t/(1+t*t) > F(1, 10), "angle lower bound")
    require(2*h[1]/d[0] < F(1, 4), "angle bound")
    return {name: out(iv) for name, iv in dict(
        u=(lo, hi), y_W=yW, y_X=yX, a=a, b=b, h=h, d=d, h_prime=hp, J=j,
        J_prime=jp, d_h_prime_plus_h=angular, determinant=det).items()}


def band_bounds(left, right, ratio, error=ERROR):
    """All N >= 10000. Use R/(2*pi*N) so no estimate compares 3N with 4N."""
    q0, q1 = ratio
    require(1 < q0 <= q1 and error >= 0, "ratio or phase bound")
    # J R/(2*pi*N)=1-((B+2*pi*N)+J beta)/(2*pi*N).
    e = (error+F(97, 4))/(PERIOD_LO*MIN_N)
    require(e < 1, "relative error too large")
    rleft = (1-e)/left[1], (1+e)/left[0]
    rright = (1-e)/right[1], (1+e)/right[0]
    prev = F(1, TARGET)/q1, F(1, TARGET)/q0
    now = F(1, TARGET)
    require(rleft[1] < prev[0] <= prev[1] < now < rright[0],
            "target ratios do not lie strictly between endpoint values")
    low = TARGET*(1-e), TARGET*(1+e)
    high = TARGET*q0*(1-e), TARGET*q1*(1+e)
    require(F(185, 2) < low[0] <= low[1] < F(187, 2), "lower scale J bounds")
    require(F(189, 2) < high[0] <= high[1] < F(191, 2), "upper scale J bounds")
    return dict(N_over_previous=ratio, relative_error=e, R_left_normalized=rleft,
                previous_target_normalized=prev, current_target_normalized=now,
                R_right_normalized=rright, lower_scale_J=low, upper_scale_J=high,
                next_scale_squared_ratio=(low[0]/high[1], low[1]/high[0]))


def chain(seed, bands):
    if type(seed) is not int or seed < MIN_N or type(bands) is not int or bands < 1:
        raise ValueError("Use an integer seed >= 10000 and a positive integer band count")
    result = [seed]
    for _ in range(bands):
        result.append(ceil(GROWTH*result[-1]))
    return result


def check(seed=MIN_N, bands=5):
    ns = chain(seed, bands)
    comparison = circle_comparison()
    full = box(*U)
    left, right = (box(x, x)["J"] for x in U)
    # The reflection T(x,y)=(20-x,y) gives f_R(TP)=-f_L(P)+10y+const.
    # Thus B= -integral_{t_W}^{t_X} (1+f)^2 dt -20h.
    # The missing length is 2*pi+acos_W+acos_X < 3*pi. Since
    # exp(t)>=1+t for t>=0, integral (2f+f²) <= 3 exp(-100)/100.
    phase_error = F(3*PERIOD_HI, 2)+20*full["h"][1]+3*EPS/100
    require(phase_error < ERROR < PERIOD_LO*MIN_N, "phase sign")
    # ceil(51*n/50) is at least 51*n/50 and strictly below 51*n/50+1.
    ratio = GROWTH, GROWTH+F(1, MIN_N)
    results = band_bounds(left, right, ratio)
    return dict(
        status="verified rational inequalities", integers=ns,
        analytic_inputs=[
            "3 < pi < 4, exp(1)>2, exp(t)>=1+t, and x/(1+x^2)<atan(x)<x for x>0.",
            "U(t)=(1+f(t)) exp(i t), f=exp(-100 exp(t)); graphs on [2pi,5pi/2] "
            "and [2pi N-pi/2,2pi N]. Reflect across x=10 and reverse traversal.",
            "With y_W'=a, y_X'=b, H=2h, B=-integral (1+f)^2 dt -20h. "
            "The integral is from t_W to t_X. Differentiation gives "
            "B'=-2(d h'+h)=-J beta', so R'=B J'/J^2>0.",
            "The intermediate value theorem and monotonicity give unique roots. "
            "Square exclusion of the L72 modules is separate."
        ],
        comparison=comparison, full_interval=full,
        J_at_one_quarter=left, J_at_one_half=right,
        beta_lower=F(1, 10), beta_upper=F(1, 4), abs_B_plus_two_pi_N_upper=phase_error,
        ratio_test=results,
        usage=[
            "The first integer is the seed. Each subsequent N forms a band with "
            "its predecessor. All bounds hold for the infinite continuation.",
            "Use R=-B/J-beta. Normalized R means R/(2*pi*N). "
            "Solve R=2*pi*N/93 at the lower scale, R=2*pi*Nprev/93 at the upper.",
            "To join bands, multiply the previous spatial scale squared by "
            "J_lower(previous)/J_upper(next). Both physical J and action J*R "
            "then match at the common endpoint."
        ])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=MIN_N)
    parser.add_argument("--bands", type=int, default=5, help="number of successor bands to print")
    options = parser.parse_args()
    try:
        print(json.dumps(check(options.seed, options.bands), default=str, indent=2))
    except ValueError as exc:
        parser.error(str(exc))
