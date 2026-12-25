#!/usr/bin/env python3
"""A22 / L45. Status: Proof draft. Check rational snapshots of nested ellipses."""
import argparse
from fractions import Fraction as F
from itertools import pairwise
import json
import sys


def number(x):
    if isinstance(x, bool) or not isinstance(x, (int, float, str, F)):
        raise ValueError("expected a rational number")
    try:
        return F(str(x)) if isinstance(x, float) else F(x)
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"invalid rational number {x!r}") from exc


def pair(x):
    if not isinstance(x, (list, tuple)) or len(x) != 2:
        raise ValueError("expected a pair of coordinates")
    return tuple(map(number, x))


def snapshot(obj):
    if not isinstance(obj, dict):
        raise ValueError("expected a snapshot with center and L")
    rows = obj.get("L")
    if not isinstance(rows, (list, tuple)) or len(rows) != 2:
        raise ValueError("L must be a 2 by 2 matrix")
    (a, b), (c, d) = map(pair, rows)
    if b != c or a <= 0 or a*d <= b*b:
        raise ValueError("L must be symmetric positive definite")
    return pair(obj.get("center")), (a, b, d)


def det(L):
    a, b, d = L
    return a*d - b*b


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def trim(p):
    while p and not p[-1]:
        p.pop()
    return p


def root_counts(coeffs):
    """Counts of distinct real roots and roots of odd multiplicity. Nonzero input."""
    p = trim(list(map(F, coeffs)))
    if not p:
        raise ValueError("zero polynomial has no finite root count")
    counts = []
    while len(p) > 1:
        chain = [p, [i*p[i] for i in range(1, len(p))]]
        while True:
            r, d = chain[-2][:], chain[-1]
            while len(r) >= len(d):
                scale = r[-1] / d[-1]
                for i in range(len(d)):
                    r[i-len(d)] -= scale*d[i]
                trim(r)
            if not r:
                break
            chain.append([-x for x in r])

        def changes(side):
            signs = [f[-1]*side**(len(f)-1) > 0 for f in chain]
            return sum(a != b for a, b in pairwise(signs))

        counts.append(changes(-1) - changes(1))
        # The final polynomial is a gcd with the derivative. Each root loses
        # one unit of multiplicity. Alternating counts cancel even multiplicities.
        p = chain[-1]
    odd = sum(counts[::2]) - sum(counts[1::2])
    return (counts[0] if counts else 0), odd


def inclusion(inner, outer):
    """Pull the inner boundary back through the outer map and clear denominators."""
    c, (a, b, d) = inner
    e, L = outer
    u, v, w = L
    x, y = sub(c, e)
    q2 = det(L)**2
    p = [q2, F(0), 2*q2, F(0), q2]
    # Coefficients of (c-e)(1+t²) + L_inner (1-t², 2t).
    vectors = [(x+a, y+b), (2*b, 2*d), (x-a, y-b)]
    for row in ((w, -v), (-v, u)):  # adjugate of L_outer
        values = [row[0]*s + row[1]*t for s, t in vectors]
        for i, z in enumerate(values):
            for j, r in enumerate(values):
                p[i+j] -= z*r
    f = trim(p[:])
    roots, odd = root_counts(f) if f else (None, None)
    inside = not f or (len(f) % 2 == 1 and f[-1] > 0 and odd == 0)
    return {"coefficients": p, "distinct_real_roots": roots, "odd_real_roots": odd,
            "at_infinity": p[4], "included": inside,
            "strict": inside and p[4] > 0 and roots == 0}


def normalized_bounds(frames, delta):
    # L0^{-1} differs from the paper's normalizing map by a fixed rotation.
    c0, L0 = frames[0]
    a, b, d = L0
    q = det(L0)

    def normalize(x, y):
        return (d*x-b*y)/q, (a*y-b*x)/q

    def psd(T):
        return T[0] >= 0 and T[2] >= 0 and det(T) >= 0

    prev_c, prev_m = (0, 0), (1, 0, 1)
    vx = vy = trace = F(0)
    ordered = True
    for c, (a1, b1, d1) in frames:
        center = normalize(*sub(c, c0))
        x, y = normalize(a1, b1)
        z, w = normalize(b1, d1)
        m = x*x+z*z, x*y+z*w, y*y+w*w  # M = (L0^-1 L)(L0^-1 L)^T
        step = sub(m, prev_m)
        ordered &= psd(step)
        trace += step[0] + step[2]
        vx += abs(center[0]-prev_c[0])
        vy += abs(center[1]-prev_c[1])
        prev_c, prev_m = center, m
    limit = (1+delta)**2
    spectral = ordered and psd(sub((limit, 0, limit), prev_m))
    return {"center_coordinate_variations": [vx, vy], "ordered": ordered,
            "spectral_bounds": spectral, "matrix_variation_upper": trace,
            "total_variation_upper": vx+vy+trace, "limit": 8*delta,
            "verified": spectral and max(vx, vy) <= delta and trace <= 6*delta}


def check(data):
    if not isinstance(data, dict) or not isinstance(data.get("snapshots"), list):
        raise ValueError("expected an object containing snapshots")
    frames = list(map(snapshot, data["snapshots"]))
    if len(frames) < 2:
        raise ValueError("give at least two snapshots")
    lam, delta = number(data.get("lambda")), number(data.get("delta"))
    if lam <= 1 or not 0 < delta < 1:
        raise ValueError("require lambda > 1 and 0 < delta < 1")
    areas = [det(L) for _, L in frames]
    ratios = [lam*(a+d)**2 >= (1+lam)**2*(a*d-b*b) for _, (a, b, d) in frames]
    steps = [inclusion(i, o) for i, o in pairwise(frames)]
    nested = all(step["included"] for step in steps)
    growth = max(areas)/min(areas)
    bounds = normalized_bounds(frames, delta) if nested and growth <= 1+delta else None
    return {"test": "A22", "lemma": "L45", "status": "Proof draft",
            "q": areas, "aspect_ok": ratios, "inclusions": steps, "nested": nested,
            "area_ratio": growth, "growth_ok": growth <= 1+delta, "bounds": bounds,
            "verified": all(ratios) and bounds is not None and bounds["verified"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", help="JSON input file or - for standard input")
    args = parser.parse_args()
    try:
        if args.file == "-":
            data = json.load(sys.stdin, parse_float=F)
        else:
            with open(args.file, encoding="utf-8") as stream:
                data = json.load(stream, parse_float=F)
        result = check(data)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, default=str))
    return 0 if result["verified"] else 1


if __name__ == "__main__":
    sys.exit(main())
