#!/usr/bin/env python3
"""Proof draft A37 / L60. Exact harmonic conjugates and signed radial integrals."""
import argparse
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
import sys

from geodesics import mul, conj, norm2, scale, polynomial, quarter, radial
from search import _number


def plus(z, w):
    return z[0]+w[0], z[1]+w[1]


def power(z, k):
    value = (1, 0)
    for _ in range(k):
        value = mul(value, z)
    return value


def coefficients(a, r):
    """For each mode k, evaluate Im(c_k exp(ik theta)) via its complex c_k."""
    zero = (F(0), F(0))
    modes = {}
    for m, n in combinations(range(1, len(a)), 2):
        k = n-m
        row = modes.setdefault(k, {name: zero for name in ("V", "T", "kernel", "correction")})
        z = mul(conj(a[m]), a[n])
        weights = dict(V=2*r**k,
                       T=F(k, 2*(m+n))*r**(m+n),
                       kernel=2*r**k*(1-r**(2*m)),
                       correction=F(4*m, m+n)*r**(m+n))
        for name, c in weights.items():
            row[name] = plus(row[name], scale(c, z))
    return modes


def value(modes, key, direction):
    return sum((mul(row[key], power(direction, k))[1] for k, row in modes.items()), F(0))


def truncation(a, n):
    """Compare the boundary conjugate Fourier sum and the truncated map."""
    full = coefficients(a, F(1))
    partial = coefficients(a[:n+1], F(1))
    bound = F(0)
    for k, row in full.items():
        if k <= n:
            v = partial[k]["V"] if k in partial else (0, 0)
            # The l1 norm of each coefficient bounds its modulus.
            bound += sum(abs(x-y) for x, y in zip(row["V"], v))
    e = [j*norm2(z) for j, z in enumerate(a)]
    total, tail = sum(e), sum(e[n+1:])
    # l1 <= sqrt(2)*l2, and 2 sqrt(2)(1+sqrt(2)) < 7 in A37 (4).
    return dict(degree=n, energy=total, tail=tail, coefficient_bound=bound,
                verified=bound**2 <= 49*total*tail)


def check(data):
    a = polynomial(data)
    r = _number(data.get("radius", 1))
    n = data.get("degree", len(a)-1)
    if not 0 <= r <= 1 or type(n) is not int or not 1 <= n < len(a):
        raise ValueError("require radius in [0,1] and integer degree from 1 to map degree")
    modes = coefficients(a, r)
    algebra = all(row["V"] == plus(scale(4, row["T"]), plus(row["kernel"], row["correction"]))
                  for row in modes.values())
    rays = [value(modes, "T", quarter(j)) for j in range(4)]
    matches = rays == [radial(a, r, j) for j in range(4)]
    cut = truncation(a, n)
    return dict(test="A37", lemma="L60", status="Proof draft", radius=r,
                modes=modes, radial=rays, cutoff=cut,
                verified=algebra and matches and cut["verified"])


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
