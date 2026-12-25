"""Finite regression controls for Comb.md. All coordinates are rational.

Replay with python3 -I comb_check.py. The checks sample joins and chords.
They do not establish the continuous coverage claim in the note.
"""
from fractions import Fraction as F
from itertools import product

H = 10_000
B = 6_000
h = F(1, 10**8)
half = F(1, 2)
c = F(1, 10)
eps = F(1, 10**24)
scale = h.denominator
far = 10**30


def wall(u):
    return h * (B - min(u, H - u))


def boundary():
    """The actual polygon, counterclockwise. Rescale vertices to integers."""
    points = [(wall(0), 0)]
    for x in range(1, 12):
        points.extend([(x-h*B, 0), (x, B), (x+h*B, 0)])
    points.extend([(12-wall(u), u) for u in (0, H//2, H)])
    for j in reversed(range(12)):
        x = j + half
        points.extend([(x+h*B, H), (x, H-B), (x-h*B, H)])
    points.extend([(wall(u), u) for u in (H, H//2)])
    vertices = [(int(x*scale), y*scale) for x, y in points]
    assert all(X == x*scale and Y == y*scale
               for (X, Y), (x, y) in zip(vertices, points))
    return list(zip(vertices, vertices[1:] + vertices[:1]))


edges = boundary()


def locate(point):
    """Exact horizontal ray crossing. Return 1 inside, 0 on an edge, -1 outside."""
    x, y = point
    dx, dy = x.denominator, y.denominator
    X, Y = x.numerator * scale, y.numerator * scale
    inside = False
    for (a, b), (u, v) in edges:
        if not min(b, v)*dy <= Y <= max(b, v)*dy:
            continue
        area = (u-a)*(Y-b*dy)*dx - (v-b)*(X-a*dx)*dy
        if area == 0 and min(a, u)*dx <= X <= max(a, u)*dx:
            return 0
        if (b*dy > Y) != (v*dy > Y) and (area > 0) == (v > b):
            inside = not inside
    return 1 if inside else -1


def audit_polygon():
    def orient(a, b, q):
        return (b[0]-a[0])*(q[1]-a[1]) - (b[1]-a[1])*(q[0]-a[0])

    assert len(edges) == 75
    a = (6-1000*h)/(1+h)
    assert all(locate((6+i*a, H//2+j*a)) == 0 for i, j in product((-1, 1), repeat=2))
    assert sum(orient((0, 0), a, b) for a, b in edges) > 0
    for i, (a, b) in enumerate(edges):
        assert orient(a, b, edges[i-1][0]) != 0
        for j, (u, v) in enumerate(edges[:i]):
            if i-j in (1, len(edges)-1):
                continue
            # Strict separation by a coordinate or by one supporting line.
            assert (any(max(a[k], b[k]) < min(u[k], v[k]) or
                        max(u[k], v[k]) < min(a[k], b[k]) for k in (0, 1))
                    or orient(a, b, u)*orient(a, b, v) > 0
                    or orient(u, v, a)*orient(u, v, b) > 0)
    for a, b in edges:
        assert locate(tuple(F(x+y, 2*scale) for x, y in zip(a, b))) == 0
    for j in range(1, 12):
        assert locate((j, B-eps)) == -1 and locate((j, B+eps)) == 1
    for j in range(12):
        assert locate((j+half, H-B+eps)) == -1 and locate((j+half, H-B-eps)) == 1


def frame(z, P, Q):
    dx, dy = Q[0]-P[0], Q[1]-P[1]
    X, Y = z[0]-P[0], z[1]-P[1]
    den = dx*dx + dy*dy
    assert den > 0
    return F(X*dx + Y*dy, den), F(Y*dx - X*dy, den)


def check_observer(x, y, right, top):
    # Construct in the lower left, but check all incidences on the original
    # polygon. A reflection reverses the square orientation, so swap P and Q.
    def original(X, Y):
        return (12-X if right else X, H-Y if top else Y)

    z = original(x, y)
    assert locate(z) == 1, z
    p = 7 + (half if top else 0)
    samples = 0

    def check(P, Q):
        nonlocal samples
        r, T = frame((x, y), P, Q)
        A, D = original(*P), original(*Q)
        if right != top:
            A, D = D, A
        assert frame(z, A, D) == (1-r if right != top else r, T)
        assert locate(A) == locate(D) == 0, (z, A, D)
        dx, dy = D[0]-A[0], D[1]-A[1]
        for a, b in (A, D):
            corner = (a-dy, b+dx)
            assert locate(corner) == 1, (z, A, D, corner)
        samples += 1
        return r, T

    def tail(r, T):
        sigma = 1 if T < 0 else -1
        assert abs(T) >= 100
        for t in (T, 2*T, far*T):
            v = (p + sigma*h*(B-y) - x) / (t*(1+h*h))
            u = y - v*(r-sigma*h*t)
            P = (p + sigma*h*(B-u), u)
            Q = (P[0]-sigma*h*v, u+v)
            assert check(P, Q) == (r, t)

    if y <= 1000:
        slots = ([0] + [j+half for j in range(12)] + [12]
                 if top else list(range(13)))
        a, b = next((a, b) for a, b in zip(slots, slots[1:])
                    if a+h*(B-y) < x < b-h*(B-y))
        center, width = F(a+b, 2), b-a-2*h*B
        for factor in (eps, half, F(1)):
            halfwidth = factor*width/2
            start = check((center-halfwidth, 0), (center+halfwidth, 0))
            assert start[1] > 0

        # At u=y the normalized straight base passes exactly through z.
        end = (y+100*width)/(1-200*h)
        for u in (0, y/2, y, (y+end)/2, end):
            w = check((a+h*(B-u), u), (b-h*(B-u), u))
            if u == 0:
                assert w == start
            if u == y:
                assert 0 < w[0] < 1 and w[1] == 0
        r0, t0 = w
        assert 0 < r0 < 1 and t0 == -100
        for f in (F(0), eps, half, 1-eps, F(1)):
            r = r0 + (2-r0)*f
            t = 100+f
            v = (x-p-r-h*(B-y-t))/(t*(1+h*h))
            u = y-v*r+t*(1-h*v)
            w = check((p+h*(B-u), u), (p+1+h*(B-u-v), u+v))
            assert w == (r, -t)
            if not f:
                assert w == (r0, t0)
        assert w == (2, -101)
        tail(*w)

    if y >= 1000:
        def bridge(u):
            return check((wall(u), u), (p+h*(B-u+c), u-c))

        low, high = bridge(y-800), bridge(y+800)
        assert low[1] >= 100 and high[1] <= -100
        tail(*low)
        tail(*high)
        # Rational bracket avoids solving for a hit across the wall kink.
        left, right_end = bridge(y), bridge(y+(x-wall(y))/60)
        assert left[1] > 0 > right_end[1]
        assert 0 < left[0] < 1 and 0 < right_end[0] < 1
        for u in (y-400, y+400, F(5000)):
            if y-800 < u < y+800:
                bridge(u)
    return samples


def observers(top):
    # Coordinates before reflecting back. With top=True the lower slits
    # have half-integer axes and the upper tips have integer axes.
    a = half if top else 1
    for y in (eps, F(500), 1000-eps, F(1000), 1000+eps, F(3999),
              F(4000), 5000-eps, F(5000)):
        yield wall(y)+eps, y
        yield a-h*(B-y)-eps, y
        yield a+h*(B-y)+eps, y
        yield F(21, 4), y
    for j in range(1, 6):
        t = j if top else j-half
        yield t, 4000-eps
        for sign in (-1, 1):
            yield t+sign*eps, F(4000)
            yield t+sign*2*h*eps, 4000+eps
    for j in range(1, 6):
        axis = j+a
        if axis < 6:
            for sign in (-1, 1):
                yield axis + sign*(h*(B-eps)+eps), eps
    # x=6 lies on a bottom slit for the original orientation.
    if top:
        yield F(6), F(2000)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    audit_polygon()
    count = chords = 0
    for right, top in product((False, True), repeat=2):
        for x, y in observers(top):
            chords += check_observer(x, y, right, top)
            count += 1
    print(f"Comb finite controls passed for {count} observer cases and {chords} chords.")


if __name__ == "__main__":
    main()
