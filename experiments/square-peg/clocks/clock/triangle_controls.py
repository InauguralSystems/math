"""Exact maximum opposite-corner clock gaps on two families of triangles.

Run with Python 3.10+. Outputs go to this file's directory.
"""
import csv
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
ZERO = Q(0)
ONE = Q(1)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def scale(x, a):
    return x*a[0], x*a[1]


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1]


def norm2(a):
    return dot(a, a)


def lerp(a, b, t):
    return add(a, scale(t, sub(b, a)))


def cross(a, b):
    return a[0]*b[1] - a[1]*b[0]


def enumerate_squares(triangle):
    """For each possible base edge, intersect the triangle with the opposite side.
    Squared base length and twice-area make the interpolation fraction rational.
    """
    squares = {}
    for i in range(3):
        p, q, r = (triangle[(j+i) % 3] for j in range(3))
        u = sub(q, p)
        b2 = norm2(u)
        area2 = cross(u, sub(r, p))
        assert area2 > 0
        fraction_of_altitude = b2 / (b2+area2)
        w = lerp(p, r, fraction_of_altitude)
        v = lerp(q, r, fraction_of_altitude)
        a, b = [dot(sub(s, p), u)/b2 for s in (w, v)]
        if 0 <= a < b <= 1:
            sq = [lerp(p, q, a), lerp(p, q, b), v, w]
            edges = [sub(sq[(i+1) % 4], sq[i]) for i in range(4)]
            assert norm2(edges[0]) > 0
            assert len(set(map(norm2, edges))) == 1
            assert all(dot(edges[i-1], edges[i]) == 0 for i in range(4))
            squares[tuple(sorted(sq))] = sq
    return list(squares.values())


def knot_time(z, trace):
    """trace consists of (position, time) pairs ending at the starting position."""
    times = []
    for (a, t), (b, s) in zip(trace, trace[1:]):
        assert t < s
        v = sub(b, a)
        q = dot(sub(z, a), v) / norm2(v)
        if ZERO <= q < ONE and lerp(a, b, q) == z:
            times.append(t + (s-t)*q)
    assert len(times) == 1
    return times[0]


def report(triangle, trace):
    assert trace[0] == (triangle[0], ZERO)
    assert trace[-1] == (triangle[0], ONE)
    found = enumerate_squares(triangle)
    assert len(found) == 2
    gaps = []
    diam2 = []
    for square in found:
        t = [knot_time(v, trace) for v in square]
        assert len(set(t)) == 4
        diffs = [abs(t[i]-t[i+2]) for i in (0, 1)]
        gaps.append(max(min(d, ONE-d) for d in diffs))
        diam2.append(norm2(sub(square[0], square[2])))
    return max(gaps), max(diam2)


def fixed_image(delta):
    assert ZERO < delta <= Q(1, 8)
    a, b, c = (ZERO, ZERO), (ONE, ZERO), (ZERO, ONE)
    trace = [(a, ZERO), ((Q(1, 8), ZERO), delta/4),
             ((Q(1, 4), ZERO), ONE-3*delta/4), (b, ONE-delta/2),
             (c, ONE-delta/4), (a, ONE)]
    h, d2 = report((a, b, c), trace)
    assert h == 13*delta/24 and d2 == Q(1, 2)
    return h, d2


def thin_image(e):
    assert ZERO < e <= Q(1, 4)
    a, b, c = (ZERO, ZERO), (ONE, ZERO), (ONE, e)
    trace = [(a, ZERO), (b, ONE/(2+e)), (c, (1+e)/(2+e)), (a, ONE)]
    h, d2 = report((a, b, c), trace)
    assert h == e*(2+2*e+e*e)/((2+e)*(ONE+e+e*e))
    assert d2 == 2*(e/(ONE+e))**2
    return h, d2


def run():
    rows = []
    for n in range(1, 65):
        eps = Q(1, 2**(n+3))
        for k in [4, 12, 32, 0]:
            floor = Q(1, 2**k) if k else ZERO
            h, d2 = fixed_image(floor+eps)
            rows.append(('fixed_triangle', 'simple' if k else 'clock_singular',
                         n, floor, floor+eps, 2, h, float(h), d2, 13*floor/24))
        h, d2 = thin_image(eps)
        rows.append(('thin_triangle', 'retraced_segment', n, ZERO, eps, 2, h,
                     float(h), d2, ZERO))
    with (HERE/'triangle_controls.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(('family', 'limit_type', 'level', 'floor', 'delta_or_e',
                         'squares', 'H_max', 'H_max_decimal', 'D_max_squared',
                         'H_max_limit'))
        writer.writerows(rows)
    print(f'Passed {len(rows)} exact maximum-gap checks including both squares.')
    for family, kind, n, floor, _, _, h, _, _, limit in rows[-5:]:
        print(f'{family:15} {kind:17} floor={str(floor):12} '
              f'H({n})={float(h):.12g}, limit H={limit}')


if __name__ == '__main__':
    run()
