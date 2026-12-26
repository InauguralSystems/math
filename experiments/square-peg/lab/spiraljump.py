#!/usr/bin/env python3
"""Numerical examples of transverse local square crossings on paired spiral arms."""
import argparse
import cmath
import json
from math import atan2, log, log1p, pi, remainder, tau


OMEGA = pi/(2*log(2))
K = abs(1+1j*OMEGA)
DIRECTION = (1+1j*OMEGA)/K
# Along this exact ray (pi/4 + Im ell)/(log(sqrt(2)) + Re ell) is constant.


def _expm1(z):
    """Avoid subtracting two nearly equal numbers for a small complex argument."""
    return 2*cmath.sinh(z/2)*cmath.exp(z/2)


def _phase(z):
    return cmath.phase(z)-OMEGA*log(abs(z))


def _small(t):
    return -(1-1j)*_expm1(t*DIRECTION)


def _offset(t):
    """Delta - pi/2 without a first-order cancellation on the kernel line."""
    # (2 exp(ell)-1)exp(-2 ell) = 1 - (1-exp(-ell))^2.
    # The removed factor exp(2 ell) has phase zero.
    u = -_expm1(-t*DIRECTION)**2
    return atan2(u.imag, 1+u.real)-OMEGA*log1p(2*u.real+abs(u)**2)/2


def _root(f, a, b):
    """Bisection in floating point. The initial endpoint signs must be strict."""
    fa, fb = f(a), f(b)
    if not a < b or not fa*fb < 0:
        raise ValueError("no sign change on the proposed bracket")
    for _ in range(100):
        t = (a+b)/2
        if t in (a, b):
            return min((a, b), key=lambda u: abs(f(u)))
        value = f(t)
        if not value:
            return t
        if (value > 0) == (fa > 0):
            a, fa = t, value
        else:
            b = t
    raise ArithmeticError("bisection did not converge")


def _arm(r, phase=0):
    return r*cmath.exp(1j*(phase+OMEGA*log(r)))


def _points(t):
    e = cmath.exp(t*DIRECTION)
    return 1j*(2*e-1), _small(t), 1+0j, (1+1j)*e


def _order(vertices, delta):
    """Sufficient inequalities for the clock and lifted angles on radius-two arms."""
    v, s, q, r = vertices
    if not 0 < abs(s) < abs(q) == 1 < abs(v) < abs(r) < 2:
        raise ArithmeticError("unexpected radii")
    # Close each successive arc by a straight chord. VS misses R by radius.
    # At radii >= 1 the incoming VS points stay above the real axis and
    # the chord stays left of Q, so VS misses the rightward ray from Q.
    if not 0 < delta < delta+OMEGA*log(abs(v)) < pi or max(v.real, s.real) >= 0:
        raise ArithmeticError("incoming arc or chord")
    # SQ stays in the unit disk, excluding V and R. QR lies in the right
    # half-plane, excluding V and S. RV, closed using the circular arc at
    # radius 2, stays above the real axis, excluding Q and S.
    if not (0 < OMEGA*log(abs(r)) < OMEGA*log(2) < pi-delta
            and min(v.imag, r.imag) > 0 > s.imag):
        raise ArithmeticError("outgoing arc or closure")
    return [-abs(v), abs(s), abs(q), abs(r)]


def _jacobian(vertices, delta_rate):
    """S,Q phase rows in columns p,t. The base clock gap is held fixed."""
    v, s, q, r = vertices
    vp = -(1+1j*OMEGA)*v/abs(v)
    rp = (1+1j*OMEGA)*r/abs(r)
    vt = 1j*delta_rate*v  # R_t=0 since omega is constant on this ray.

    def df(z, velocity):
        relative = velocity/z
        return relative.imag-OMEGA*relative.real

    a = df(s, (1+1j)*vp-1j*rp)
    b = df(s, (1+1j)*vt)
    c = df(q, 1j*vp+(1-1j)*rp)
    d = df(q, 1j*vt)
    determinant = a*d-b*c
    # Each outgoing phase gradient points left, with norm K/|Z|.
    return [[a, b], [c, d]], determinant, determinant*abs(s)*abs(q)/(K*K)


def _sample(k, details):
    residual = lambda t: _phase(_small(t))-tau*k
    bracket = (1e-8, 1e-3)
    t = _root(residual, *bracket)
    offset = _offset(t)
    delta = pi/2+offset
    vertices = _points(t)
    v, s, q, r = vertices
    clocks = _order(vertices, delta)
    gap = clocks[-1]-clocks[0]
    # Rebuild all four vertices on their prescribed arms independently
    # before checking the square. The algebraic shape alone is automatic.
    V, S, Q, R = (_arm(-clocks[0], delta), _arm(clocks[1]),
                  _arm(clocks[2]), _arm(clocks[0]+gap))
    error = max(abs(V-1j*(R-V)-S), abs(R-1j*(R-V)-Q))
    phase_error = max(abs(_phase(v)-delta), abs(residual(t)), abs(_phase(r)))
    if max(error, phase_error) >= 1e-12:
        raise ArithmeticError("square or arm residual too large")

    e = cmath.exp(t*DIRECTION)
    delta_rate = -2*K*e.imag/abs(2*e-1)**2
    phase_rate = -K*e.imag/abs(_expm1(t*DIRECTION))**2
    matrix, phase_det, distance_det = _jacobian(vertices, delta_rate)
    if not (delta_rate < 0 and phase_rate < 0 and distance_det > 0):
        raise ArithmeticError("unexpected transverse sign")

    # Compare only the second solution of the phase-gap equation in this
    # bracket. This diagnostic makes no global claim about other squares.
    other = _root(lambda u: _offset(u)-offset, -2*t, -t/2)
    other_phase = _phase(_small(other))
    differences = [remainder(other_phase-psi, tau) for psi in (0, delta)]
    if min(map(abs, differences)) <= 1 or abs(_offset(other)-offset) > 1e-12*abs(offset):
        raise ArithmeticError("opposite branch check failed")

    row = dict(k=k, t=t, delta=delta, delta_offset=offset, fixed_gap=gap,
               square_error=error, phase_error=phase_error, phase_rate=phase_rate,
               delta_rate=delta_rate, phase_determinant=phase_det,
               signed_distance_determinant=distance_det, local_sign=1,
               other_t=other, other_phase_differences=differences)
    if details:
        row.update(bracket=bracket, bracket_values=[residual(x) for x in bracket],
                   clocks=clocks, vertices=[[z.real, z.imag] for z in vertices],
                   phase_jacobian=matrix, other_offset_error=_offset(other)-offset)
    return row


def check(details=False):
    return dict(status="Experimental", omega=OMEGA,
                scope="Local crossings only. Other squares and total counts are untested.",
                rows=[_sample(k, details) for k in (3, 4, 5)])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--details", action="store_true")
    print(json.dumps(check(parser.parse_args().details), indent=2))
