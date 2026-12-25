"""Rational certificates for the narrow arrowhead. Python 3.10+, no dependencies.

Run with 'python3 arrowhead_certificate.py'. The accompanying notes explain
why these finite checks cover continuous parameter sets. This program proves
no claim about all Jordan curves. It does not import the exploratory script.
"""
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter

if not __debug__:
    raise SystemExit("Assertions must be enabled.")

POLY = ((-1, 0), (0, 6), (1, 0), (0, 12))
CASES = list(product(range(4), range(4), (-1, 1), (-1, 1)))


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def dot(a, b):
    return a[0]*b[0] + a[1]*b[1]


def det(a, b):
    return a[0]*b[1] - a[1]*b[0]


def pos(k, t):
    x, y = POLY[k]
    u, v = POLY[(k+1) % 4]
    return x+(u-x)*t, y+(v-y)*t


def corners(case, z):
    i, j, _, _ = case
    a, d = pos(i, z[0]), pos(j, z[1])
    x, y = sub(a, d)
    return a, (a[0]-y, a[1]+x), (d[0]-y, d[1]+x), d


def constraints(case, z, eps=F(0), angle=False):
    i, j, left, right = case
    u, v = z
    a, b, c, d = corners(case, z)
    values = [u, 1-u, v, 1-v]
    # The closed domain is a union of two triangles. A reference corner
    # can be at most 4 eps from one of them for a registered redraw.
    for sign, (x, y) in ((left, b), (right, c)):
        X = sign*x
        values.extend((X+4*eps, y-6*(1-X)+28*eps, 12*(1-X)-y+52*eps))
    if angle and (i, j) == (3, 2):
        # At O=(0,8), det(A-O,D-O)>0 implies width>2/3 for this pair.
        values.append(d[0]-a[0]-F(2, 3))
    return values


def vertices(case, eps=F(0), angle=False):
    # Each constraint is m*u+n*v >= c. The feasible set is bounded.
    rows = [constraints(case, z, eps, angle) for z in ((0,0),(1,0),(0,1))]
    lines = [(s-r, t-r, -r) for r,s,t in zip(*rows)]
    out = set()
    for (a,b,c), (p,q,r) in combinations(lines, 2):
        den = a*q-b*p
        if den:
            z = F(c*q-b*r, den), F(a*r-c*p, den)
            if all(m*z[0]+n*z[1] >= h for m,n,h in lines):
                out.add(z)
    return sorted(out)


def arc(k, t):
    # Coefficients of sqrt(37) and sqrt(145) from the start vertex.
    return (k+t, 0) if k < 2 else (2, k-2+t)


def negative(pair):
    # Sign of a*sqrt(37)+b*sqrt(145) by exact comparison.
    a, b = pair
    if a == 0 or b == 0 or a*b > 0:
        return a+b < 0
    return 37*a*a > 145*b*b if a < 0 else 37*a*a < 145*b*b


def gap_excluded(case, vs, lo, hi):
    i, j, _, _ = case
    gaps = [sub(arc(i,u), arc(j,v)) for u,v in vs]
    # Raw differences lie in [-1,1] turns. A wrapped target has two lifts.
    for add_turns in (0, 1):
        l, h = 2*(lo-add_turns), 2*(hi-add_turns)
        below = all(negative(sub(g,(l,l))) for g in gaps)
        above = all(negative(sub((h,h),g)) for g in gaps)
        if not (below or above):
            return False
    return True


def gaps():
    for eps, lo, hi in [(F(0), F(1,2), F(2,3)),
                        (F(1,2000), F(1,2), F(2,3)),
                        (F(1,50), F(11,20), F(13,20))]:
        cells = {k: vertices(k, eps) for k in CASES}
        for k, vs in cells.items():
            assert gap_excluded(k, vs, lo, hi), (eps, k)
        print(f"Error {eps}: [{lo}, {hi}] excluded, "
              f"{sum(bool(v) for v in cells.values())}/64 nonempty cells.")
    # A genuine feasible gap inside a test interval must defeat exclusion.
    case, z = (3,2,-1,1), (F(3,4), F(1,4))
    assert min(constraints(case, z)) >= 0
    assert not gap_excluded(case, [z], F(49,100), F(1,2))


def relative(case, z, o):
    a, _, _, d = corners(case, z)
    return sub(a,o), sub(d,o)


def mixed(v, func):
    # If v is a list of pairs (X_i,Y_i), the symmetric coefficients test
    # func(sum w_i X_i, sum w_i Y_i) for every convex combination.
    return [func(x,y2)+func(x2,y) for (x,y), (x2,y2) in product(v, repeat=2)]


def angle_test():
    reasons = Counter()
    for case in CASES:
        vs = vertices(case, angle=True)
        if not vs:
            reasons["empty"] += 1
            continue
        pairs = [relative(case,z,(0,8)) for z in vs]
        if max(mixed(pairs, det)) <= 0:
            reasons["wrong orientation"] += 1
        elif min(mixed(pairs, lambda x,y: dot(x,y)-4*det(x,y))) > 0:
            reasons["cot > 4"] += 1
        else:
            assert max(mixed(pairs, lambda x,y: 2*dot(x,y)-7*det(x,y))) < 0, case
            reasons["cot < 7/2"] += 1
    assert sum(reasons.values()) == 64
    print("O=(0,8), cotangent in [7/2,4] excluded:", dict(reasons))


def face(case, vs, idx):
    return [z for z in vs if constraints(case, z)[idx] == 0]


def contact_count(case, segment, o, budget=50):
    # Count zeroes of det(A-O,D-O) with negative dot product. Fail closed
    # on an ambiguous root, a contact at a cut or exhausted subdivision.
    if not segment:
        return 0
    assert 1 <= len(segment) <= 2
    pairs = [relative(case,z,o) for z in segment]
    ds, hs = mixed(pairs,dot), mixed(pairs,det)
    if min(ds) > 0 or min(hs) > 0 or max(hs) < 0:
        return 0
    if max(ds) < 0 and hs[0]*hs[-1] < 0:
        # A quadratic with opposite strict endpoint signs has one simple root.
        assert len(segment) == 2
        return 1
    assert budget > 0 and len(segment) == 2, (case, segment, o)
    a, b = segment
    mid = tuple(F(x+y,2) for x,y in zip(a,b))
    return sum(contact_count(case, piece, o, budget-1)
               for piece in ([a,mid], [mid,b]))


def census():
    observers = [(F(-7,10), 2), (0,8)]
    contacts = Counter()
    squares = Counter()
    for case in CASES:
        vs = vertices(case)
        for cindex in (8,9):  # C on a slanted edge of the polygon
            chord = face(case, vs, cindex)
            for bindex in (5,6):
                both = face(case, chord, bindex)
                if len(both) > 1:
                    # Affine on this segment, collapsed at both ends.
                    assert all(corners(case,z)[0] == corners(case,z)[3] for z in both)
                elif both:
                    sq = corners(case, both[0])
                    if sq[0] != sq[3]:
                        squares[min(sq[k:]+sq[:k] for k in range(4))] += 1
            for o in observers:
                count = contact_count(case, chord, o)
                if count:
                    # A contact must lie in the relative interior of the face.
                    # Check it cannot be on another cut along that entire face.
                    assert all(any(constraints(case,z)[k] > 0 for z in chord)
                               for k in range(10) if k != cindex)
                    contacts[o] += count
    assert len(squares) == 7 and set(squares.values()) == {4}
    print("Seven geometric squares, each counted in four orientations.")
    for o, expected in zip(observers, [(1,2), (0,1)]):
        assert 6*(1-abs(o[0])) < o[1] < 12*(1-abs(o[0]))
        covers = 0
        for sq in squares:
            sides = [det(sub(q,p),sub(o,p)) for p,q in zip(sq,sq[1:]+sq[:1])]
            assert min(sides) != 0
            covers += min(sides) > 0
        assert (covers, contacts[o]) == expected
        assert (covers+contacts[o]) % 2 == 1
        print(f"O=({o[0]}, {o[1]}): {covers} covering squares, {contacts[o]} contacts.")


def matmul(a, b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def stable_square():
    # q=(x,y,u,v) describes (x,y) and adjacent sides (u,v),(-v,u).
    # Map q to the eight corner coordinates A_x,A_y,...,D_y.
    V = [[1,0,0,0], [0,1,0,0], [1,0,1,0], [0,1,0,1],
         [1,0,1,-1], [0,1,1,1], [1,0,0,-1], [0,1,1,0]]
    slopes = (6,-6,-12,12)
    base = [[6],[6],[12],[12]]
    L = [[y-m*x for x,y in zip(V[2*i],V[2*i+1])] for i,m in enumerate(slopes)]
    inv = [[F(x,1200) for x in row] for row in
           [[-17,167,-71,-79],[1098,1002,-426,-474],
            [-150,-150,150,150],[-96,96,-48,48]]]
    assert matmul(L,inv) == [[int(i==j) for j in range(4)] for i in range(4)]
    q0 = matmul(inv,base)
    assert q0 == [[F(-3,4)], [F(3,2)], [F(3,2)], [0]]
    weights = [[abs(m)+1] for m in slopes]
    def bounds(matrix):
        return [a[0] for a in matmul([[abs(t) for t in row] for row in matrix],weights)]
    qerr = bounds(inv)
    xerr = bounds(matmul(V[::2],inv))
    assert qerr[2] == 5 and max(xerr) == F(1619,600)
    eps = F(1,50)
    assert (1+max(xerr))*eps < F(1,4)
    assert q0[2][0] - qerr[2]*eps == F(7,5)
    print("Registered redraw: horizontal part of the side is at least 7/5.")


if __name__ == "__main__":
    census()
    gaps()
    angle_test()
    stable_square()
