#!/usr/bin/env python3
"""Proof draft A35 (L58). Exact radial integrals and sector areas for polynomial maps."""
from fractions import Fraction as F
from itertools import product
import argparse
import json
from pathlib import Path
import sys

from endpoint import point
from search import _number


def mul(z, w):
    x, y = z
    u, v = w
    return x*u-y*v, x*v+y*u


def conj(z):
    return z[0], -z[1]


def norm2(z):
    return z[0]**2+z[1]**2


def scale(a, z):
    return a*z[0], a*z[1]


def polynomial(data):
    if not isinstance(data, dict):
        raise ValueError("expected a polynomial map")
    raw = data.get("coefficients")
    if not isinstance(raw, list) or len(raw) < 2:
        raise ValueError("coefficients must start with a constant and a linear term")
    a = [point(z) for z in raw]
    # Bound the nonlinear difference quotient on the closed disk.
    tail = sum(n*(abs(x)+abs(y)) for n, (x, y) in enumerate(a[2:], 2))
    if not norm2(a[1]) or tail**2 >= norm2(a[1]):
        raise ValueError("the linear coefficient must dominate the weighted coefficient tail")
    return a


def quarter(k):
    return ((1, 0), (0, 1), (-1, 0), (0, -1))[k % 4]


def radial(a, r, q):
    """Integrate half the determinant of G and dG along the qth coordinate ray."""
    b = [(n, mul(z, quarter(q*n))) for n, z in enumerate(a) if n]
    return sum(n*mul(conj(x), y)[1]*r**(m+n)/(2*(m+n))
               for (m, x), (n, y) in product(b, repeat=2))


def sector(a, r, q):
    """Compare area and boundary integral as rational pairs u + pi*v."""
    arc = area = pi_arc = pi_area = F(0)
    terms = list(enumerate(a[1:], 1))
    for (m, x), (n, y) in product(terms, repeat=2):
        z = scale(r**(m+n), mul(conj(x), y))
        if m == n:
            pi_arc += n*z[0]*q/4
            pi_area += m*n*z[0]*q/(2*(m+n))
        else:
            c, s = quarter((n-m)*q)
            real = (z[0]*s+z[1]*(c-1))/(n-m)
            arc += n*real/2
            area += m*n*real/(m+n)
    start, end = radial(a, r, 0), radial(a, r, q)
    return dict(quarters=q, start=start, end=end, arc=[arc, pi_arc],
                area=[area, pi_area], verified=(start+arc-end, pi_arc) == (area, pi_area))


def check(data):
    a = polynomial(data)
    r = _number(data.get("radius", 1))
    if not 0 < r <= 1:
        raise ValueError("radius must be in (0,1]")
    rows = [sector(a, r, q) for q in range(1, 5)]
    return dict(test="A35", lemma="L58", status="Proof draft", radius=r,
                origin=a[0], sectors=rows, verified=all(row["verified"] for row in rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file or - for stdin")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text()
        out = check(json.loads(raw, parse_float=F))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(out, indent=2, default=str))
    return 0 if out["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
