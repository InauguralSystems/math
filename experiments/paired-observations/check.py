"""Replay the paired-observation examples with Python 3.10+ and the standard library.

Use --csv for one row per prime on stdout. The normalized X column is rounded
for display. All identities, including the shifted control, use exact arithmetic.
"""

import argparse
import csv
from fractions import Fraction
from math import isqrt, sqrt
from statistics import correlation
import sys


def check_couplings():
    """Use counts out of 200, so the agreement probability is k/100 exactly."""
    for k in range(101):
        table = {(1, 1): k, (1, 2): 100 - k, (4, 1): 100 - k, (4, 2): k}
        rows = [[table[t, d] for d in (1, 2)] for t in (1, 4)]
        if any(sum(line) != 100 for line in [*rows, *zip(*rows)]):
            raise ValueError(f"Changed time or distance marginal at {k}%")
        # A predictor can pick the more frequent distance for each time.
        hits = sum(max(row) for row in rows)
        if Fraction(hits, 200) != max(Fraction(k, 100), 1 - Fraction(k, 100)):
            raise ValueError(f"Incorrect prediction accuracy at {k}%")
        direct = sum(n for (t, d), n in table.items() if d**2 == t)
        reverse = sum(n for (t, d), n in table.items() if d**2 * t == 4)
        if (direct, reverse) != (2 * k, 200 - 2 * k):
            raise ValueError(f"Incorrect pairing at {k}%")
        if all(n == 50 for n in table.values()) != (k == 50):
            raise ValueError(f"Incorrect independence verdict at {k}%")


def check_reverse_mirror():
    """Use square inputs to compare the matched and swapped synthetic runs exactly."""
    signs = (1, -1)
    for k in (1, 2, 10, 100, 1000):
        d = k * k
        x = 4 * d
        curves = [4 * d + 2 * a * isqrt(d) + 1 for a in signs]
        clocks = [Fraction(x, 4) - Fraction(a, 2) * isqrt(x // 4) for a in signs]

        def residuals(column):
            return [p + 4 * clock - 8 * d for p, clock in zip(curves, column)]

        matched = residuals(clocks)
        swapped = residuals(clocks[::-1])
        if matched != [1, 1] or swapped != [1 + 4 * k, 1 - 4 * k]:
            raise ValueError(f"Wrong mirror residuals at d={d}")
        if sum(matched) != sum(swapped) or min(abs(r / k) for r in swapped) < 3:
            raise ValueError(f"Swapped control lost its mean or separation at d={d}")

        # Compare direct interval intersection to the residual criterion.
        # At a = 1/2 and b = 1/8 the matched intervals just touch.
        for p in curves:
            for clock in clocks:
                a = Fraction(1, 2)
                for b in (Fraction(1, 16), Fraction(1, 8), Fraction(1, 4)):
                    lo = max(p - 4*d - a, 4*(d - clock - b))
                    hi = min(p - 4*d + a, 4*(d - clock + b))
                    if (lo <= hi) != (abs(p + 4*clock - 8*d) <= a + 4*b):
                        raise ValueError(f"Wrong compatibility boundary at d={d}, b={b}")


def tau_pairs():
    """Compute tau from the defining product without the prime-power recurrence.

    Jacobi's identity gives J = product (1-q^m)^3 as the sparse series below.
    Delta = q J^8. Form J^4 once, then extract only the requested coefficients
    of its square. No term above degree max(primes)^2 - 1 can contribute.
    """
    primes = [n for n in range(2, 300) if all(n % k for k in range(2, isqrt(n) + 1))]
    size = primes[-1] ** 2
    jacobi = [(k * (k + 1) // 2, (-1)**k * (2*k + 1))
              for k in range(isqrt(2 * size) + 1) if k * (k + 1) // 2 < size]
    a = [0] * size
    for j, coeff in jacobi:
        a[j] = coeff
    for _ in range(3):
        out = [0] * size
        for i, x in enumerate(a):
            if x == 0:
                continue
            for j, y in jacobi:
                if i + j >= size:
                    break
                out[i+j] += x * y
        a = out

    def tau(n):
        return sum(a[i] * a[n - 1 - i] for i in range(n))

    return [(p, tau(p), tau(p*p)) for p in primes]


def check_pairs():
    pairs = tau_pairs()
    if len(pairs) != 62 or pairs[:2] != [(2, -24, -1472), (3, 252, -113643)]:
        raise ValueError("Unexpected prime count or initial coefficients")
    rows = []
    squares = set()
    # Left shift the normalized Y column one place, wrapping the first to last.
    for (p, a, b), (q, _, c) in zip(pairs, pairs[1:] + pairs[:1]):
        x2 = Fraction(a*a, p**11)
        squares.add(x2)
        y = Fraction(b, p**11)
        shifted = Fraction(c, q**11)
        if y != x2 - 1:
            raise ValueError(f"Identity failed at p={p}")
        if shifted == x2 - 1:
            raise ValueError(f"Shifted control matched at p={p}, q={q}")
        rows.append((p, a, b, a / sqrt(p**11), y, q, shifted, y - x2 + 1, shifted - x2 + 1))
    # Distinct squares suffice to prove distinct X, even before rounding.
    if len(squares) != len(rows):
        raise ValueError("Some inputs have the same squared normalized value")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="emit the prime pairs and exact residuals")
    args = parser.parse_args()
    check_couplings()
    check_reverse_mirror()
    rows = check_pairs()
    if args.csv:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(["prime", "tau_p", "tau_p_squared", "x_approx", "y_exact",
                         "next_prime", "shifted_y_exact", "residual", "shifted_residual"])
        writer.writerows(rows)
        return
    r = correlation([row[3] for row in rows], [float(row[4]) for row in rows])
    print("Couplings: 101/101 passed, uniform marginals and optimal accuracy checked")
    print("Reverse mirror: 5 scales passed, swapped clocks preserve the mean but break cancellation")
    print(f"Primes below 300: {len(rows)}")
    print(f"Exact matches: {len(rows)}/{len(rows)} paired, 0/{len(rows)} shifted")
    print(f"Pearson r (paired): {r:.6f}")
    print(f"Distinct X: {len(rows)}, empirical H(Y|X) = 0 bits in both tables")


if __name__ == "__main__":
    main()
