#!/usr/bin/env python3
"""Exact polynomial and segment checks for a shrinking family of twisted rectangles."""
import argparse
from fractions import Fraction as F
from itertools import combinations, pairwise
import json


# A single module in units of 1/5, from the left seam to the right seam.
POINTS = tuple((F(x, 5), F(y, 5)) for x, y in [
    (-35, 0), (-24, -6), (-16, -4), (16, -4), (24, -6), (24, 6),
    (16, 4), (-16, 4), (-24, 6), (-25, 10), (25, 10), (35, 0)])
CENTER = (F(-4), F(-1))
RATIO = F(100, 101)
MAX_S = F(101, 100)
INNER2, OUTER2 = F(1, 100), F(16, 100)
DISK2 = F(1, 4)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def sub(p, q):
    return p[0]-q[0], p[1]-q[1]


def dot(p, q):
    return p[0]*q[0]+p[1]*q[1]


def det(p, q):
    return p[0]*q[1]-p[1]*q[0]


def norm2(v):
    return dot(v, v)


def orient(a, b, c):
    return det(sub(b, a), sub(c, a))


def on_segment(a, b, p):
    return orient(a, b, p) == 0 and dot(sub(p, a), sub(p, b)) <= 0


def intersects(a, b, c, d):
    if any(on_segment(x, y, z) for x, y, z in (
            (a, b, c), (a, b, d), (c, d, a), (c, d, b))):
        return True
    return (orient(a, b, c)*orient(a, b, d) < 0 and
            orient(c, d, a)*orient(c, d, b) < 0)


def distance2(p, a, b):
    v = sub(b, a)
    t = max(0, min(1, dot(sub(p, a), v)/norm2(v)))
    q = (a[0]+t*v[0], a[1]+t*v[1])
    return norm2(sub(p, q))


def geometry():
    edges = list(pairwise(POINTS))
    require(all(a != b for a, b in edges), "zero edge")
    for i, j in combinations(range(len(edges)), 2):
        a, b = edges[i]
        c, d = edges[j]
        if j == i+1:
            require(not on_segment(a, b, d) and not on_segment(c, d, a),
                    "adjacent backtrack")
        else:
            require(not intersects(a, b, c, d), "nonadjacent intersection")
    require(POINTS[0] == (-7, 0) and POINTS[-1] == (7, 0), "end seams")
    require(all(-7 < x < 7 and -F(3, 2) <= y <= 2 for x, y in POINTS[1:-1]),
            "module bounding box")
    require(-7 < CENTER[0]-F(1, 2) < CENTER[0]+F(1, 2) < 7 and
            -F(3, 2) <= CENTER[1]-F(1, 2) < CENTER[1]+F(1, 2) <= 2,
            "twist box")
    distances = [distance2(CENTER, a, b) for a, b in edges]
    require(distances[1] == 0 and all(d > DISK2 for i, d in enumerate(distances) if i != 1),
            "twist disk clearance")
    require(all(norm2(sub(z, CENTER)) > DISK2 for z in edges[1]), "twist disk ends")

    prefix = [F(0)]
    for a, b in edges:
        prefix.append(prefix[-1]+det(a, b)/2)
    require(prefix[-1] == -F(93, 25), "module signed integral")
    # Points are linear in s. Membership at both endpoints covers the interval.
    # The first point moves within the fixed inner disk by convexity.
    values = []
    for s in (F(1), MAX_S):
        x, z, w, y = corners = ((-4*s, -s), (4*s, s), (-4*s, s), (4*s, -s))
        labels = (1, 5, 7, 3)
        require(all(on_segment(*edges[i], p) for i, p in zip(labels, corners)),
                "corner on assigned segment")
        require(all(det(*edges[i]) == 0 for i in labels), "radial contact edges")
        require(norm2(sub(x, CENTER)) < INNER2, "X outside fixed inner disk")
        u, v = sub(x, z), sub(w, y)
        require(sub(x, w) == sub(y, z) and norm2(u) == norm2(v) == 68*s*s,
                "diagonal equations")
        require(dot(u, v) == 60*s*s and det(u, v) == -32*s*s,
                "clockwise angle")
        fx, fz, fw, fy = (prefix[i]+det(POINTS[i], p)/2 for i, p in zip(labels, corners))
        values.append(fw+fy-fx-fz)
    require(values == [F(128, 25)]*2, "untwisted B")
    require(RATIO*MAX_S == 1, "scale coverage")
    square = [(F(x, 5), F(y, 5)) for x, y in [(-4, -4), (4, -4), (4, 4), (-4, 4)]]
    require(all(on_segment(*edges[i], p) for i, p in zip((2, 2, 6, 6), square)),
            "untouched control square")
    lengths = sorted(norm2(sub(a, b)) for a, b in combinations(square, 2))
    require(lengths == [F(64, 25)]*4+[F(128, 25)]*2, "control square distances")
    require(F(7, 2)**2/2 < 17, "square bound")
    return dict(edge_clearances_squared=distances, signed_integral=prefix[-1],
                B_before=values[0], control_square=square,
                largest_designated_inner_distance_squared=17*(MAX_S-1)**2,
                module_square_J_bound=F(49, 8))


def twist_checks(B):
    # q(s)=(s-L)^2(U-s)^2 on [L,U]. Integrate in the shifted variable.
    L, U = INNER2, OUTER2
    h = U-L
    D = h**5/60
    require(D == F(81, 64000000), "twist coefficient")
    # The incoming correction is -int s q'(s)ds/2 = +D.
    incoming = -(sum(c*(h**(k+1)/F(k+1)+L*h**k/F(k))
                     for k, c in ((2, 2*h*h), (3, -6*h), (4, 4))))/2
    require(incoming == D, "incoming sign")
    q = lambda x: (x-L)**2*(U-x)**2
    i, j = (F(4, 100), F(6, 100)), (F(12, 100), F(14, 100))
    out = 2*j[0]-i[1], 2*j[1]-i[0]
    require(L < i[0] < i[1] < j[0] < j[1] < U < out[0] < out[1] < DISK2,
            "square intervals")
    require((j[1]-j[0])**2 < i[0]*out[0], "angle inequality")
    radians = B*min(abs(q(b)-q(a)) for a, b in (i, j))/D
    require(radians > 32, "need more than four turns, using pi < 4")
    return dict(D=D, inner_interval=i, middle_interval=j, reflected_interval=out,
                radians_lower_bound=radians)


def check(a=F(1), d=F(1), n=0):
    a, d = F(a), F(d)
    if a <= 0 or d <= 0 or type(n) is not int or n < 0:
        raise ValueError("Use a positive phase and starting scale and nonnegative module index")
    geo = geometry()
    checks = twist_checks(geo["B_before"])
    width = 14/(1-RATIO)
    deficit = -geo["signed_integral"]/(1-RATIO**2)
    tail_height = 2*deficit/width
    require(width == 1414 and 0 < tail_height < 2, "tail triangle")
    scale = d*RATIO**n
    k = (geo["B_before"]+a/scale**2)/checks["D"]
    phase = scale**2*(geo["B_before"]-k*checks["D"])
    require(phase == -a, "lifted phase")
    return dict(status="checked", geometry=geo, twist=checks, unit_width=width,
                unit_area_deficit=deficit, unit_tail_height=tail_height,
                module=n, scale=scale, k=k, B=phase,
                J_interval=(17*scale**2, 17*(scale*MAX_S)**2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a", default="1", type=F, help="desired positive lifted action at zero")
    parser.add_argument("--d", default="1", type=F, help="initial scale")
    parser.add_argument("--n", default=0, type=int, help="module index starting at zero")
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.a, args.d, args.n), default=str, indent=2))
    except ValueError as error:
        parser.error(str(error))
