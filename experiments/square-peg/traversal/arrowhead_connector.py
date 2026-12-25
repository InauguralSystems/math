"""A fixed circular connector misses a whole box. Exact finite bounds.

Run with Python 3.10+ and assertions enabled. See Connector_criterion.md.
The original arrowhead feasibility cells are reused, without their angle cut.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arrowhead_certificate import CASES, corners, det, dot, pos, sub, vertices


def endpoints(edge, interval, error):
    (x, y), (X, Y) = [pos(edge, t) for t in interval]
    return list(product((min(x, X)-error, max(x, X)+error),
                        (min(y, Y)-8-error, max(y, Y)-8+error)))


def exclude(case, tri, error, counts, budget=48):
    # Both det and the target expression are bilinear. Their extrema on a
    # product of two rectangles are attained among the 16 vertex pairs.
    rect = [(min(v), max(v)) for v in zip(*tri)]
    A, D = [endpoints(edge, side, error) for edge, side in zip(case[:2], rect)]
    vals = [(det(a, d), 4*dot(a, d)-15*det(a, d)) for a, d in product(A, D)]
    if max(h for h, _ in vals) <= 0:
        counts["orientation"] += 1
    elif min(f for _, f in vals) > 0:
        counts["above"] += 1
    elif max(f for _, f in vals) < 0:
        counts["below"] += 1
    else:
        assert budget, ("inconclusive", case, rect)
        i, j = max(((0, 1), (0, 2), (1, 2)),
                   key=lambda pair: sum((x-y)**2 for x, y in zip(tri[pair[0]], tri[pair[1]])))
        assert tri[i] != tri[j], ("inconclusive", case, tri)
        mid = tuple((x+y)/2 for x, y in zip(tri[i], tri[j]))
        for endpoint in (i, j):
            child = list(tri)
            child[endpoint] = mid
            exclude(case, child, error, counts, budget-1)


def fan(vs):
    # Fan from the leftmost lowest vertex. The other slopes are ordered
    # increasingly, with a vertical edge last. Include degenerate cells.
    a = min(vs)
    if len(vs) <= 2:
        yield a, a, vs[-1]
        return
    def slope(v):
        dx, dy = v[0]-a[0], v[1]-a[1]
        return (0, dy/dx) if dx else (1, 0)
    b = sorted(set(vs)-{a}, key=slope)
    for u, v in zip(b, b[1:]):
        yield a, u, v


def verify(epsilon, eta):
    assert 0 <= epsilon and 0 <= eta and 13*(epsilon+eta) < 4
    counts = Counter()
    for case in CASES:
        vs = vertices(case, epsilon, angle=False)
        if not vs:
            counts["empty"] += 1
            continue
        for tri in fan(vs):
            exclude(case, tri, epsilon+eta, counts)
    print(f"Error {epsilon}, observer radius {eta}, 64 cases, terminal counts {dict(counts)}")


def controls():
    # P=D and Q=A at opposite edges. The straight connector hits (0,8).
    A, U, V, D = corners((3, 2, -1, 1), (F(1, 3), F(2, 3)))
    assert D == (F(1, 3), 8) and A == (-F(1, 3), 8)
    for x, y in (U, V):
        assert 0 < abs(x) < 1 and 6*(1-abs(x)) < y < 12*(1-abs(x))
    # Synthetic hit at s=1/2. It must not be rejected by flipping the
    # orientation or the cotangent sign. These are vectors from the observer.
    P = (F(1), F(0))
    Q = (F(15), F(-4))
    assert det(Q, P) > 0 and 4*dot(Q, P) == 15*det(Q, P)
    dx, dy = sub(Q, P)
    # K(1/2)=1/(-14+4i), so the hit requires Q-P = (14-4i) P.
    assert (dx, dy) == (14*P[0]+4*P[1], 14*P[1]-4*P[0])


if __name__ == "__main__":
    controls()
    verify(F(1, 2000), F(1, 1000))
