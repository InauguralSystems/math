#!/usr/bin/env python3
"""Exact verification for every integer m >= 135 using Python's standard library.

Run python3 verify_hub.py with assertions enabled. No network or data files needed.

The 16-gon family, its threshold and the proposed exact maximum are due to
Olli Paloviita. Source for the embedded coordinates (MIT, see HUB_LICENSE.txt)
https://github.com/ollipal/small-inscribed-squares/blob/e8e9a04dcba9a978d3e21f02bdb0f468d1412f54/data/hub16.txt
Source data Git blob 68ac53809b63eb82b26fa8767e5a1799151af71b.
The enumeration and finite-difference verification below are independent.

An inscribed square here has positive side length and four boundary vertices.
Neither containment nor any matching of polygon order to square order is imposed.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import sqrt

# Each row gives a vertex (x*m + dx, y*m + dy) in polygon traversal order.
HUB = (
    (-8,  0,   -4,  15),
    ( 0,  0,   15,  15),
    ( 0,  0, -128, -21),
    (-6,  0,   39,  -2),
    (-6, -6,    6,  16),
    ( 0, -6,   39,  13),
    ( 0,  0,   12, -95),
    ( 0,  0,   41, -12),
    ( 0, -7,   55,   4),
    ( 6, -8,   49,  -3),
    ( 6,  0,   38,  14),
    ( 0,  0,   71,  11),
    ( 0,  0,  -10, 101),
    ( 0,  6,   25,   6),
    (-7,  6,   -3, -10),
    (-8,  3,    5,  -3),
)
N = len(HUB)
M = 135
MAX_SQUARED = Fraction(3988088116, 1551**2)


def vertices(m):
    return [(x*m + dx, y*m + dy) for x, y, dx, dy in HUB]


def sign(values):
    """Prove a strict sign or identity on an integer tail. None is inconclusive.

    For a start s, supply p(s), ..., p(s+d) with d an upper bound on deg p.
    The first elements of the successive difference rows are the coefficients
    in p(s+n) = sum_k binom(n,k) Delta^k p(s). Each binomial is nonnegative
    for integer n >= 0, and binom(n,0) = 1. Mixed signs are never rounded.
    """
    row = list(values)
    coeff = []
    while row:
        coeff.append(row[0])
        row = [b-a for a, b in zip(row, row[1:])]
    if all(x == 0 for x in coeff):
        return 0
    if coeff[0] > 0 and min(coeff) >= 0:
        return 1
    if coeff[0] < 0 and max(coeff) <= 0:
        return -1
    return None


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def cross(a, b):
    return a[0]*b[1] - a[1]*b[0]


def orient(a, b, c):
    return cross(sub(b, a), sub(c, a))


def verify_polygon(start=M):
    # Orientations and cross products of affine vectors have degree <= 2.
    polygons = [vertices(start+k) for k in range(3)]

    def same_side(i, j, k, l):
        def side(h):
            return sign(orient(p[i], p[j], p[h]) for p in polygons)
        first = side(k)
        return first in (-1, 1) and first == side(l)

    for i, j in combinations(range(N), 2):
        b, d = (i+1) % N, (j+1) % N
        det_sign = sign(cross(sub(p[b], p[i]), sub(p[d], p[j])) for p in polygons)
        # Also excludes zero-length edges and overlapping adjacent edges.
        assert det_sign in (-1, 1), ("parallel edge test", i, j)
        if len({i, b, j, d}) == 4:
            assert same_side(i, b, j, d) or same_side(j, d, i, b), (i, j)

    # The whole closed axis-aligned square of half-width 2m about O=(-3m,-3m)
    # misses every edge. Both endpoints lie strictly beyond one common wall.
    # Linear values are positive at start with nonnegative slope, so this fact
    # also holds at every real m >= start, allowing continuous winding transport.
    for i in range(N):
        def beyond(axis, direction):
            for j in (i, (i+1) % N):
                slope = direction * (HUB[j][axis]+3) - 2
                offset = direction * HUB[j][axis+2]
                if slope < 0 or slope*start + offset <= 0:
                    return False
            return True
        assert any(beyond(k, s) for k in (0, 1) for s in (-1, 1)), i

    # Count signed crossings of the rightward ray at the initial m.
    p = polygons[0]
    o = (-3*start, -3*start)
    winding = 0
    for a, b in zip(p, p[1:]+p[:1]):
        if a[1] <= o[1] < b[1] and orient(a, b, o) > 0:
            winding += 1
        if b[1] <= o[1] < a[1] and orient(a, b, o) < 0:
            winding -= 1
    assert winding == 1
    # The inner square is connected and disjoint from the polygon. Thus the
    # winding and containment hold on the entire inner square at each integer m.


def column(j, point):
    """Contribution of point j to the real and imaginary parts of two equations.

    P0 + P2 - P1 - P3 = 0,  P3 - P0 - i(P1 - P0) = 0.
    These equations describe counterclockwise squares, including collapse.
    """
    x, y = point
    return ((x, y, -x-y, x-y), (-x, -y, y, -x),
            (x, y, 0, 0), (-x, -y, x, y))[j]


def determinant(A, B, C, D):
    """4 by 4 determinant expanded by 2 by 2 minors."""
    a, b, c, d = A
    e, f, g, h = B
    i, j, k, l = C
    m, n, o, p = D
    return ((a*f-b*e)*(k*p-l*o) - (a*g-c*e)*(j*p-l*n)
            + (a*h-d*e)*(j*o-k*n) + (b*g-c*f)*(i*p-l*m)
            - (b*h-d*f)*(i*o-k*m) + (c*h-d*g)*(i*n-j*m))


def table(m):
    p = vertices(m)
    edges = list(zip(p, p[1:]+p[:1]))
    return [[(column(j, a), column(j, sub(b, a))) for a, b in edges]
            for j in range(4)]


def cramer(tbl, edges):
    # The unknowns are four edge fractions t_j in the CLOSED interval [0, 1].
    offsets, cols = zip(*(tbl[j][edge] for j, edge in enumerate(edges)))
    rhs = tuple(-sum(row) for row in zip(*offsets))
    den = determinant(*cols)
    nums = tuple(determinant(*(cols[:j]+(rhs,)+cols[j+1:])) for j in range(4))
    return den, nums


def check_bound(edges, tables):
    # Each coordinate of D*P_j has degree <= 5. Thus the cleared squared
    # length comparison has degree <= 10 and needs eleven values.
    polys = []
    first_points = None
    for k, tbl in enumerate(tables):
        p = vertices(M+k)
        den, nums = cramer(tbl, edges)
        scaled = []
        for e, num in zip(edges, nums):
            a, b = p[e], p[(e+1) % N]
            scaled.append(tuple(den*x + num*(y-x) for x, y in zip(a, b)))
        side = sub(scaled[1], scaled[0])
        assert sub(scaled[3], scaled[0]) == (-side[1], side[0])
        assert sub(scaled[2], scaled[3]) == side
        length_num = sum(x*x for x in side)
        polys.append(MAX_SQUARED.numerator * den**2 -
                     MAX_SQUARED.denominator * length_num)
        if edges == (0, 6, 11, 11):
            pts = tuple(tuple(Fraction(x, den) for x in a) for a in scaled)
            if first_points is None:
                first_points = pts
            # Equality at >= 6 consecutive arguments proves each coordinate
            # constant by its cleared degree bound of five.
            assert pts == first_points
    result = sign(polys)
    assert result in (0, 1), ("size comparison inconclusive", edges)
    return result == 0


def enumerate_squares():
    # Four edge labels in positive geometric order, repeated labels allowed.
    # A line holds at most two corners of a nondegenerate square. Two edges
    # carrying all four would either be parallel (opposite sides), or cross
    # in their relative interiors (diagonals). Both are excluded above.
    # Cyclic relabeling preserves the square. With >= 3 distinct labels, each
    # orbit has four different tuples. We keep its lexicographic minimum.
    tables = [table(M+k) for k in range(11)]
    counts = Counter()
    hits, biggest = [], []
    for edges in product(range(N), repeat=4):
        if len(set(edges)) < 3:
            continue
        if any(edges[j:]+edges[:j] < edges for j in range(1, 4)):
            continue
        # Affine columns give degree <= 4 for D, N_j and D-N_j.
        ds, ns = zip(*(cramer(tbl, edges) for tbl in tables[:5]))
        sd = sign(ds)
        tests = [sign(v) for v in zip(*ns)]
        tests += [sign(sub(ds, v)) for v in zip(*ns)]
        # A solution requires N_j = D*t_j by determinant multilinearity,
        # including when D=0. Thus all N_j and D-N_j must have the weak
        # sign of D, and all must vanish if D=0.
        if sd in (-1, 1) and -sd in tests:
            counts["outside"] += 1
            continue
        if 1 in tests and -1 in tests:
            counts["opposed"] += 1
            continue
        # Nothing uncertain or on an edge endpoint is silently omitted.
        # Here every surviving square is strictly inside each assigned edge.
        # With >= 3 distinct edges on a simple polygon it cannot be collapsed.
        assert sd in (-1, 1) and all(value == sd for value in tests), edges
        counts["inside"] += 1
        hits.append(edges)
        if check_bound(edges, tables):
            biggest.append(edges)
    assert counts == {"outside": 15912, "opposed": 41, "inside": 7}, counts
    assert biggest == [(0, 6, 11, 11)], biggest
    return counts, hits, biggest


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions are enabled.")
    verify_polygon()
    print("Simple polygon containing the closed radius-2m disk about (-3m,-3m).")
    counts, hits, biggest = enumerate_squares()
    print("Edge tuples after reductions:", sum(counts.values()))
    print("Rejected by box sign:", counts["outside"])
    print("Rejected by opposed signs:", counts["opposed"])
    print("Seven square orbits, zero-based edge tuples:", hits)
    print("Maximizing tuple:", biggest[0])
    print("Exact maximum squared side:", MAX_SQUARED)
    print("Maximum side (decimal display only):", sqrt(MAX_SQUARED))
    print("All certificates passed for every integer m >=", M)
