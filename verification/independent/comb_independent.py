"""Independent exact replay of the comb construction in
experiments/square-peg/traversal/Comb.md.

Written from the text of the note alone. It shares no code with comb_check.py.
All arithmetic is rational. The run samples observers and readings, so it can
refute the construction and it tests the stated inequalities at many points.
It is a finite control. It does not prove the claim for all observers.

For each sampled observer z and reading r + it the script rebuilds the witness
chord (P, Q) from the note's formulas and checks, exactly,

  * P and Q lie on the polygon and are distinct,
  * R = P + i(Q - P) and S = Q + i(Q - P) are strictly inside,
  * (z - P)/(Q - P) equals r + it,
  * the joins of the piecewise graph agree where the note says they do.

Run from anywhere with: python3 -I comb_independent.py
"""
from fractions import Fraction as F
import random

h = F(1, 10**8)
B = F(6000)
H = F(10000)
INT = [F(p) for p in range(1, 12)]
HALF = [F(2 * k + 1, 2) for k in range(12)]


def A(u):
    """Abscissa of the left outside wall at height u."""
    return h * (B - min(u, H - u))


def polygon(bottom, top):
    """Counterclockwise vertex list for the given bottom and top notch centers."""
    v = [(h * B, F(0))]
    for p in sorted(bottom):
        v += [(p - h * B, F(0)), (p, B), (p + h * B, F(0))]
    v += [(12 - h * B, F(0)), (12 - A(F(5000)), F(5000)), (12 - h * B, H)]
    for p in sorted(top, reverse=True):
        v += [(p + h * B, H), (p, H - B), (p - h * B, H)]
    v += [(h * B, H), (A(F(5000)), F(5000))]
    return v


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def on_segment(p, a, b):
    return (cross(a, b, p) == 0
            and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1]))


def on_boundary(p, V):
    n = len(V)
    return any(on_segment(p, V[i], V[(i + 1) % n]) for i in range(n))


def strictly_inside(p, V):
    """Exact. False on the boundary, otherwise the even-odd rule with a ray to +x."""
    n = len(V)
    inside = False
    for i in range(n):
        a, b = V[i], V[(i + 1) % n]
        if on_segment(p, a, b):
            return False
        if (a[1] > p[1]) != (b[1] > p[1]):
            xint = a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if xint > p[0]:
                inside = not inside
    return inside


def segments_meet(a, b, c, d):
    d1, d2, d3, d4 = cross(a, b, c), cross(a, b, d), cross(c, d, a), cross(c, d, b)
    if d1 * d2 < 0 and d3 * d4 < 0:
        return True
    return (on_segment(c, a, b) or on_segment(d, a, b)
            or on_segment(a, c, d) or on_segment(b, c, d))


def check_simple(V):
    n = len(V)
    for i in range(n):
        for j in range(i + 1, n):
            if j == i + 1 or (i == 0 and j == n - 1):
                continue  # adjacent edges share exactly one vertex
            assert not segments_meet(V[i], V[(i + 1) % n], V[j], V[(j + 1) % n]), (i, j)
    for i in range(n):  # adjacent edges are not collinear overlaps
        assert cross(V[i - 1], V[i], V[(i + 1) % n]) != 0, i
    twice_area = sum(V[i][0] * V[(i + 1) % n][1] - V[(i + 1) % n][0] * V[i][1]
                     for i in range(n))
    assert twice_area > 0, "polygon is not counterclockwise"


def corners(P, Q):
    dx, dy = Q[0] - P[0], Q[1] - P[1]
    return (P[0] - dy, P[1] + dx), (Q[0] - dy, Q[1] + dx)


def reading(z, P, Q):
    """(Re, Im) of (z - P)/(Q - P)."""
    dx, dy = Q[0] - P[0], Q[1] - P[1]
    ex, ey = z[0] - P[0], z[1] - P[1]
    n = dx * dx + dy * dy
    return ((ex * dx + ey * dy) / n, (ey * dx - ex * dy) / n)


STATS = {}


def verify(z, P, Q, r, t, V, tag):
    assert P != Q, tag
    assert on_boundary(P, V), (tag, "P is off the boundary", z, t)
    assert on_boundary(Q, V), (tag, "Q is off the boundary", z, t)
    R, S = corners(P, Q)
    assert strictly_inside(R, V), (tag, "R is not strictly inside", z, t)
    assert strictly_inside(S, V), (tag, "S is not strictly inside", z, t)
    assert reading(z, P, Q) == (r, t), (tag, "reading mismatch", z, t)
    STATS[tag] = STATS.get(tag, 0) + 1


def sloping(z, r, t, p, sigma, k):
    """The boxed witness formula on sloping walls."""
    x, y = z
    v = (p + sigma * h * (B - y + k * t) + k * r - x) / (t * (1 + h * h))
    u = y - v * r - k * t + sigma * h * v * t
    assert 0 < u < B and 0 < u + v < B, ("heights", z, r, t)
    P = (p + sigma * h * (B - u), u)
    Q = (p + k + sigma * h * (B - u - v), u + v)
    return P, Q


def channel_of(z, bottom):
    x, y = z
    cs = sorted(bottom + [F(0), F(12)])
    found = [(a, b) for a, b in zip(cs, cs[1:])
             if a + h * (B - y) < x < b - h * (B - y)]
    assert len(found) == 1, ("channel", z)
    return found[0]


def lower_witness(z, t, bottom, p, V):
    """Observers with 0 < y <= 1000. Verifies a strict chord and returns r(t)."""
    x, y = z
    a, b = channel_of(z, bottom)
    left = lambda u: a + h * (B - u)
    right = lambda u: b - h * (B - u)
    t0 = y / (right(F(0)) - left(F(0)))

    def channel(tt):
        u = (y - tt * (b - a - 2 * h * B)) / (1 + 2 * h * tt)
        assert 0 <= u <= 1100, ("height range", z, tt, u)
        return (left(u), u), (right(u), u), (x - left(u)) / (right(u) - left(u))

    if t >= t0:
        mid, half = (a + b) / 2, y / (2 * t)
        P, Q = (mid - half, F(0)), (mid + half, F(0))
        r = (x - P[0]) / (y / t)
        verify(z, P, Q, r, t, V, "lower/floor")
        if t == t0:
            assert channel(t0)[2] == r, "join at t0"
        return r
    if t >= -100:
        P, Q, r = channel(t)
        verify(z, P, Q, r, t, V, "lower/channel")
        if t == 0:
            assert 0 < r < 1
        return r
    r0 = channel(F(-100))[2]
    assert 0 < r0 < 1, ("r0", z)
    if t >= -101:
        r = r0 + (2 - r0) * (-100 - t)
        P, Q = sloping(z, r, t, p, +1, 1)
        verify(z, P, Q, r, t, V, "lower/k=1")
        return r
    r = F(2)
    P, Q = sloping(z, r, t, p, +1, 0)
    verify(z, P, Q, r, t, V, "lower/case2")
    return r


def middle_family(z, u, p, V):
    P = (A(u), u)
    Q = (p + h * (B - u + F(1, 10)), u - F(1, 10))
    r, t = reading(z, P, Q)
    verify(z, P, Q, r, t, V, "middle/family")
    return r, t


def middle_check(z, p, V, rng, n_u=24, n_ext=10):
    """Observers with 1000 <= y <= 5000."""
    x, y = z
    us = sorted([y - 800, y + 800, y]
                + [y + F(rng.randint(-800 * 10**6, 800 * 10**6), 10**6) for _ in range(n_u)])
    previous = None
    first = last = None
    for u in us:
        r, t = middle_family(z, u, p, V)
        assert abs(r) < 3, ("|r| < 3", z, u)
        assert previous is None or t < previous, ("t is not decreasing", z, u)
        previous = t
        first = t if first is None else first
        last = t
    assert first > 100 and last < -100, ("endpoint readings", z)
    lo, hi = y - 800, y + 800          # bracket t = 0 and test 0 < r < 1 there
    for _ in range(60):
        mid = (lo + hi) / 2
        if middle_family(z, mid, p, V)[1] > 0:
            lo = mid
        else:
            hi = mid
    for u in (lo, hi):
        assert 0 < middle_family(z, u, p, V)[0] < 1, ("r(0)", z)
    for _ in range(n_ext):             # extension, case 1
        r = F(rng.randint(-3 * 10**6, 3 * 10**6), 10**6)
        for t in (F(100), F(-100), F(rng.randint(100, 10**6)), -F(rng.randint(100, 10**6)),
                  F(10)**rng.randint(3, 30), -F(10)**rng.randint(3, 30)):
            P, Q = sloping(z, r, t, p, -1 if t > 0 else 1, 0)
            verify(z, P, Q, r, t, V, "middle/case1")


def random_interior(V, rng, ylo, yhi):
    while True:
        z = (F(rng.randint(1, 6 * 10**9), 10**9),
             F(rng.randint(int(ylo * 10**6) + 1, int(yhi * 10**6)), 10**6))
        if strictly_inside(z, V):
            return z


def run(name, bottom, top, p, seed):
    """One normal form: observers with x <= 6 and y <= 5000 after reflection."""
    rng = random.Random(seed)
    V = polygon(bottom, top)
    assert len(V) == 75
    check_simple(V)
    tiny = F(1, 10**24)
    cs = sorted(bottom + [F(0), F(12)])

    lower = [random_interior(V, rng, F(0), F(1000)) for _ in range(60)]
    for a, b in zip(cs, cs[1:]):
        if a >= 6:
            break
        for y in (tiny, F(1, 3), F(500), F(1000)):
            wl, wr = a + h * (B - y), b - h * (B - y)
            for x in (wl + tiny, (wl + wr) / 2, wr - tiny):
                if x <= 6 and strictly_inside((x, y), V):
                    lower.append((x, y))
    for z in lower:
        x, y = z
        assert p - x >= 1
        a, b = channel_of(z, bottom)
        t0 = y / ((b - h * B) - (a + h * B))
        ts = [F(0), F(-100), F(-101), F(-100) - F(1, 2), F(-100) - F(1, 10**9),
              F(-101) - F(1, 10**9), -F(10)**6, -F(10)**20, F(10)**6, F(10)**20,
              F(1, 10**6), -F(1, 10**6), t0, 2 * t0, 1000 * t0, t0 * F(999, 1000)]
        ts += [F(rng.randint(-10**8, 10**8), 10**6) for _ in range(12)]
        ts += [F(rng.randint(-10**9, -100 * 10**6), 10**6) for _ in range(6)]
        for t in ts:
            lower_witness(z, t, bottom, p, V)

    middle = [random_interior(V, rng, F(1000), F(5000)) for _ in range(40)]
    for y in (F(1000), F(2500), F(3999), F(4000), F(4500), F(5000)):
        for x in (A(y) + tiny, F(1, 4), F(3) + F(1, 7), F(6) - F(1, 3), F(6)):
            if strictly_inside((x, y), V):
                middle.append((x, y))
    for c in sorted(bottom + top):     # observers hugging notch walls in the overlap band
        if c < 6:
            for y in (F(4200), F(4999)):
                for side in (-1, 1):
                    x = c + side * (h * B + tiny)
                    if x <= 6 and strictly_inside((x, y), V):
                        middle.append((x, y))
    for z in middle:
        assert p - z[0] >= 1
        middle_check(z, p, V, rng)
    print(f"{name}: simple counterclockwise 75-gon, "
          f"{len(lower)} lower observers, {len(middle)} middle observers")
    return V, len(lower) + len(middle)


if __name__ == "__main__":
    V1, n1 = run("integer bottom centers", INT, HALF, F(7), seed=20261225)
    V2, n2 = run("half-integer bottom centers", HALF, INT, F(15, 2), seed=777)

    a = (6 - 1000 * h) / (1 + h)       # the explicit inscribed square of the note
    square = [(6 + sx * a, 5000 + sy * a) for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    assert all(on_boundary(q, V1) for q in square)
    assert square[0][0] - square[1][0] == square[0][1] - square[3][1] == 2 * a

    total = sum(STATS.values())
    assert (n1 + n2, total) == (491, 41879), (n1 + n2, total)
    print("explicit square on the boundary, side", float(2 * a))
    print(f"{total} strict chords verified at {n1 + n2} observers")
    for tag in sorted(STATS):
        print(f"  {tag}: {STATS[tag]}")
    print("Finite control only. No proof status changed.")
