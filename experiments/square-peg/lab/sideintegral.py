#!/usr/bin/env python3
"""Certify a lower bound on the largest shorter rectangle side m (L300).

    python3 -B sideintegral.py examples/box.json --bits 32 --min-ratio 3/10
    python3 -B sideintegral.py ../observer/curves.json
    echo '{"xy":[[0,0],[3,0],[0,1]]}' | python3 -B sideintegral.py -

Accept rational Jordan polygons under polygon or xy, singly or in an array.
The certificate brackets the squared inverse bound in notes/sideintegral.md
(6), normalized by D^2. Only its lower end bounds the actual m^2/D^2.
The elementary comparison is (A/(2D))^2. A false threshold flag is inconclusive.
Use replay(data, report["certificate"]) to check the bound without bisection.
"""

import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json
from pathlib import Path
import sys

from components import _polygon
from search import _number


def _geometry(data):
    closed, scale, _ = _polygon(data, None)
    area2 = abs(sum(x*v-y*u for (x, y), (u, v) in pairwise(closed)))
    diam2 = max((x-u)**2+(y-v)**2 for (x, y), (u, v) in combinations(closed[:-1], 2))
    return F(area2, 2*scale**2), F(diam2, scale**2)


def _series(q):
    """Enclose T(q) = 2 integral_0^1 sqrt(1-q t^2) dt, 0 < q <= 1/2."""
    # Integrate the binomial series. The first omitted term after the
    # constant 2 is -q/3. Each successive magnitude ratio is < q, so
    # twice the first omitted magnitude bounds the full negative tail.
    upper, term, k = F(2), q/3, 1
    while True:
        yield upper-2*term, upper
        upper -= term
        term *= q*F((2*k-1)*(2*k+1), (2*k+2)*(2*k+3))
        k += 1


def _compare(q, alpha, error=0):
    # G(q) = asin(sqrt(q)) + sqrt(q(1-q)) - q = sqrt(q) T(q) - q.
    # Both sides are positive before squaring. Series bounds are strict.
    target = (alpha+q)**2
    for terms, (low, high) in enumerate(_series(q), 1):
        if q*high**2 <= target:
            return -1, terms
        if q*low**2 >= target:
            return 1, terms
        if high-low <= error:
            return 0, terms


def _bracket(alpha, bits):
    if type(bits) is not int or bits < 1:
        raise ValueError("bits must be a positive integer")
    # G(q) < 2 sqrt(q) - q, so the inverse exceeds alpha^2/4 and
    # then ((alpha+alpha^2/4)/2)^2. Also G(q) > sqrt(q) by concavity
    # in sqrt(q) and pi/4 > 1/sqrt(2). Polygons have alpha < pi/4.
    lo = ((alpha+alpha**2/4)/2)**2
    hi = min(alpha**2, F(1, 2))
    for _ in range(bits):
        mid, radius = (lo+hi)/2, (hi-lo)/4
        sign, _ = _compare(mid, alpha, radius**2)
        if sign < 0:
            lo = mid
        elif sign > 0:
            hi = mid
        else:
            # G'(q) = (1-2q)/(sqrt(q(1-q))+q) >= 1-2q. Hence a
            # displacement r changes G by >= r^2 anywhere in the range.
            # The unresolved midpoint differs from alpha by < radius^2.
            lo, hi = mid-radius, mid+radius
    # Both endpoints are strict. Record enough terms to check both.
    terms = max(_compare(x, alpha)[1] for x in (lo, hi))
    return dict(inverse_ratio_squared=[lo, hi], bits=bits, terms=terms)


def measure(data, *, bits=32, min_ratio=None):
    """The bracket width is at most (A/D^2)^2 * 2^(-bits)."""
    area, diam2 = _geometry(data)
    proof = _bracket(area/diam2, bits)
    low = proof["inverse_ratio_squared"][0]
    result = dict(area=area, diameter_squared=diam2,
                  elementary_lower_squared=area**2/(4*diam2),
                  shorter_side_squared_lower=low*diam2, certificate=proof)
    if min_ratio is not None:
        threshold = _number(min_ratio)
        if threshold < 0:
            raise ValueError("min-ratio must be nonnegative")
        result.update(min_ratio=threshold, certifies_ratio=low >= threshold**2)
    return result


def replay(data, certificate):
    """Verify the two endpoint signs and precision, returning the m^2 bound."""
    area, diam2 = _geometry(data)
    alpha = area/diam2
    if not isinstance(certificate, dict):
        raise ValueError("expected a certificate object")
    bits, terms = certificate.get("bits"), certificate.get("terms")
    interval = certificate.get("inverse_ratio_squared")
    if (any(type(n) is not int or n < 1 for n in (bits, terms)) or
            not isinstance(interval, (tuple, list)) or len(interval) != 2):
        raise ValueError("invalid certificate fields")
    lo, hi = map(_number, interval)
    if not (alpha**2/4 < lo < hi <= F(1, 2) and (hi-lo)*2**bits <= alpha**2):
        raise ValueError("invalid bracket or precision")
    left, right = _series(lo), _series(hi)
    for _ in range(terms):
        _, upper = next(left)
        lower, _ = next(right)
    if lo*upper**2 > (alpha+lo)**2 or hi*lower**2 < (alpha+hi)**2:
        raise ValueError("series bounds do not certify both endpoints")
    return lo*diam2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", help="polygon JSON file or - for stdin")
    parser.add_argument("--bits", type=int, default=32, help="bisection steps (default 32)")
    parser.add_argument("--min-ratio", help="test m/D >= this nonnegative rational")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        data = json.loads(raw, parse_float=F)
        options = dict(bits=args.bits, min_ratio=args.min_ratio)
        if isinstance(data, list):
            result = [dict(measure(item, **options), id=item.get("id", i))
                      for i, item in enumerate(data)]
        else:
            result = measure(data, **options)
        print(json.dumps(result, default=str))
    except (OSError, ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
