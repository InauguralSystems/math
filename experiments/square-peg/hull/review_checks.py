"""Exact controls for the L13 review. Run with Python 3.10+ and assertions."""
from fractions import Fraction as F
from math import lcm
from itertools import combinations

import direct
import edge

if not __debug__:
    raise RuntimeError("Run without -O")

T = [(0, 0), (6, 0), (0, 8)]
O = (2, 4)
P, Q = (F(30, 11), F(48, 11)), (0, 3)
R, S = (F(45, 11), F(18, 11)), (F(15, 11), F(3, 11))
TILTED = [(F(x, 37), F(y, 37)) for x, y in [(72, 0), (168, 72), (96, 168), (0, 96)]]


def area(a, b, c):
    return direct.cross(direct.sub(b, a), direct.sub(c, a))


def squares(poly):
    n = len(poly)
    data = direct.polygon(dict(xy=poly, scale=1, times=[str(F(i, n)) for i in range(n)]))
    found, _, _ = direct.independent(data)
    return [[direct.add(poly[i], edge.mul(t, data[3][i][2])) for i, t in sol]
            for sol in sorted(found)]


def coverage(square, o):
    # Use all six pair distances and a convex-hull test independent of the disk bit.
    d = sorted(direct.norm2(direct.sub(a, b)) for a, b in combinations(square, 2))
    assert d[0] > 0 and d == [d[0]] * 4 + [2*d[0]] * 2
    # Use only for a square whose four vertices are already in positive order.
    signs = [area(a, b, o) for a, b in zip(square, square[1:] + square[:1])]
    return 1 if min(signs) > 0 else (0 if min(signs) == 0 else -1)


def depth(p):
    x, y = p
    return min(x, y, F(24-4*x-3*y, 5))


def triangle():
    assert depth(O) == F(4, 5) and depth(P) == depth(Q) == 0
    assert area(P, Q, O) == 0 and direct.dot(direct.sub(P, O), direct.sub(Q, O)) < 0
    v = direct.left(direct.sub(Q, P))
    assert (direct.add(P, v), direct.add(Q, v)) == (R, S)
    assert (depth(R), depth(S)) == (F(6, 11), F(3, 11))
    # Clear the positive denominator D=4+3t. Each identity is quadratic
    # or lower, so agreement at three distinct rational t proves it identically.
    for t in map(F, (0, 1, 2)):
        D, X, p = 4 + 3*t, 12 + 6*t, 4 - 2*t
        assert 4*X + 3*(p*D + t*X) == 24*D
        assert D*p - X == 2*(2-3*t)*(1+t)
        assert (3-4*t)*X - 5*(D*p-X) == 2*(2-t)*(4-3*t)
    found = squares(T)
    assert len(found) == 2
    assert [sq for sq in found if coverage(sq, O) == 1] == [TILTED]
    assert all(depth(p) == 0 for p in TILTED)
    assert direct.norm2(direct.sub(*TILTED[:2])) == F(120, 37)**2
    assert edge.observe(T, O)[:2] == (1, 0)
    print("Triangle: depths 6/11 and 3/11, two inscribed squares, one covers O.")


def seam():
    tri = [(0, 0), (25, 0), (10, 15)]
    found = squares(tri)
    assert len(found) == 3
    # Cross one interior side along its perpendicular. Keep integer reader inputs.
    observed = []
    for i in (-1, 0, 1):
        o = (F(175, 22) + i*F(75, 11000), F(225, 22) - i*F(75, 11000))
        assert all(area(a, b, o) > 0 for a, b in zip(tri, tri[1:]+tri[:1]))
        status = [coverage(q, o) for q in found]
        k = lcm(o[0].denominator, o[1].denominator)
        try:
            inside, w, hits = edge.observe([edge.mul(k, p) for p in tri],
                                           tuple(int(k*x) for x in o))
        except edge.Singular as exc:
            assert i == 0 and status.count(0) == 1 and str(exc) == "point on boundary"
            observed.append("on edge")
        else:
            assert i != 0 and 0 not in status and inside == 1
            assert (inside ^ w) == status.count(1) % 2
            observed.append((status.count(1), w, sum(a[3] for a in hits)))
    assert observed == [(1, 0, 2), "on edge", (2, 1, 1)]
    print("Edge crossing (open covers, W, marked contacts):", observed)


def continuous_family():
    square = [(-1,-1), (1,-1), (1,1), (-1,1)]
    try:
        squares(square)
    except ValueError as exc:
        assert "Continuous positive square family" in str(exc)
    else:
        raise AssertionError("A continuum was treated as a finite list")
    assert edge.observe(square, (0,0))[:2] == (1,0)
    # For every -1<t<1, the four quarter-turns of (1,t) give a centered square.
    for t in (F(-2,3), F(0), F(3,5)):
        vertices = [(1,t), (-t,1), (-1,-t), (t,-1)]
        assert all(max(abs(x),abs(y)) == 1 for x,y in vertices)
        assert coverage(vertices, (0,0)) == 1
    print("Square boundary: continuous family rejected by the finite enumerator.")


def circle():
    # The unit circle has an inscribed diamond containing the observer and a
    # through-chord whose translated endpoints have equal positive clearance.
    o = (0, F(4,5))
    assert coverage([(1,0),(0,1),(-1,0),(0,-1)], o) == 1
    a, b = (F(3,5), F(4,5)), (F(-3,5), F(4,5))
    assert direct.norm2(a) == direct.norm2(b) == 1
    assert edge.mul(F(1,2), direct.add(a,b)) == o
    v = direct.left(direct.sub(b,a))
    assert direct.norm2(direct.add(a,v)) == direct.norm2(direct.add(b,v)) == F(13,25)
    print("Circle: equal interior depths and coverage coexist.")


def tube():
    # Same seven vertices as Envelope_Check.py, in units of 1/203000.
    scale = 203000
    poly = [(-609000,0),(852600,0),(852600,88015),(406000,407015),
            (166572,336595),(0,406000),(-609000,152250)]
    o = (scale, 194880)
    distances = []
    for a, b in zip(poly, poly[1:] + poly[:1]):
        v = direct.sub(b,a)
        t = min(1, max(0, F(direct.dot(direct.sub(o,a),v), direct.norm2(v))))
        delta = direct.sub(o, direct.add(a,edge.mul(t,v)))
        distances.append(F(direct.norm2(delta),scale**2))
    d2 = min(distances)
    assert d2 == F(436941641,841000000)
    assert d2 > (F(18,25) + F(3,4000))**2  # sqrt(2)/2000 < 3/4000
    found = squares(poly)
    assert len(found) == 1 and coverage(found[0], o) == 1
    assert direct.norm2(direct.sub(*found[0][:2])) == (scale*F(1203,725))**2
    assert edge.observe(poly, o)[:2] == (1,0)
    print("Seven sides: d² =", d2, "and tube clearance > 18/25.")


def notch():
    # Integer scaling by 20. The polygon is nonconvex, so the direct oracle's
    # boundary order need not match geometric order. Use the horizontal bounds.
    poly = [(-400,-62),(400,-58),(400,16),(-300,23),
            (-300,37),(400,44),(400,58),(-400,62)]
    found = squares(poly)
    assert len(found) == 11
    # Ten squares miss x=0, the last one lies strictly above the observer.
    away = [sq for sq in found if min(x for x,y in sq) <= 0 <= max(x for x,y in sq)]
    assert len(away) == 1 and min(y for x,y in away[0]) > 0
    inside, w, hits = edge.observe(poly, (0,0))
    assert (inside, w, sum(h[-1] for h in hits)) == (1,1,7)
    # At m=0 the three different choices of upper edge give eligible chords.
    for q in (1, 2, 3):
        dx = -q - 3
        assert -3 + F(dx,200) < -3 < 1 - F(dx,100)
        assert (q < 1 - F(dx,100)) or (2 + F(dx,100) < q < 3 - F(dx,200))
    print("Notch: 11 squares, none covers O, seven marked triple contacts.")


if __name__ == "__main__":
    for test in (triangle, seam, continuous_family, circle, tube, notch):
        test()
