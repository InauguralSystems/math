"""Exact check of Ray_Casting.md on random polygons. No rounding and no dependencies.

Part 1. N(X) is odd at random points X of the polygon.
Part 2. P(O) + W(O) = b(O) modulo 2 for random observers O and angles from 90 to 180 degrees.

Polygons have integer vertices, observers are rational, and an angle is given by integers (c, s)
proportional to its cosine and sine. A contact is a root of a rational quadratic. Roots are counted
and tested by sign changes on rational intervals, so nothing is approximated. Each part has a control
that must fail.

Polygons with two parallel, perpendicular or 45 degree edges, or with a corner of an inscribed square at
a vertex, are dropped and counted. Condition 3 of the note is not enforced, which only widens the test.
An inscribed square that is not found once for each of its four sides is an error, not a dropped case.

Usage: python3 ray_casting.py [SEED] [POLYGONS]. The default takes about 35 seconds.
"""
from fractions import Fraction as F
import random
import sys


class Degenerate(Exception):
    """The case is not in general position."""


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def J(a):
    return -a[1], a[0]


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def at(line, t):
    """Point of an affine motion (start, velocity) at time t."""
    return line[0][0] + t * line[1][0], line[0][1] + t * line[1][1]


def inside(p, q):
    """True strictly inside, False strictly outside."""
    result = False
    for a, b in zip(p, p[1:] + p[:1]):
        e, w = sub(b, a), sub(q, a)
        turn = cross(e, w)
        if turn == 0 and 0 <= dot(e, w) <= dot(e, e):
            raise Degenerate
        if (a[1] > q[1]) != (b[1] > q[1]) and (turn > 0) == (b[1] > a[1]):
            result = not result
    return result


def properly_cross(a, b, c, d):
    return (cross(sub(b, a), sub(c, a)) * cross(sub(b, a), sub(d, a)) < 0
            and cross(sub(d, c), sub(a, c)) * cross(sub(d, c), sub(b, c)) < 0)


def polygon(rng):
    """A random simple counterclockwise polygon, or None."""
    n = rng.randint(3, 7)
    p = [(rng.randint(0, 60), rng.randint(0, 60)) for _ in range(n)]
    if any(cross(sub(p[j], p[i]), sub(p[k], p[i])) == 0
           for i in range(n) for j in range(i) for k in range(j)):
        return None
    for _ in range(200):
        pair = next(((i, j) for i in range(n) for j in range(i + 2, n) if (i, j) != (0, n - 1)
                     and properly_cross(p[i], p[i + 1], p[j], p[(j + 1) % n])), None)
        if pair is None:
            area = sum(cross(a, b) for a, b in zip(p, p[1:] + p[:1]))
            return p if area > 0 else p[::-1]
        i, j = pair
        p[i + 1:j + 1] = reversed(p[i + 1:j + 1])
    return None


def three_corners(p):
    """All squares A, B, C, D with A, C, D on p, as pieces, and the inscribed squares among them.

    A piece is (i, j, A, D, slope, lo, hi, good): A runs along edge i and D along edge j, both affine
    in the position t of A on its edge, lo < t < hi. D is at position slope[0] + t slope[1] on its
    edge. B stays strictly inside if good is true and strictly outside otherwise.
    An inscribed square is given by A and D, so each one appears once for every choice of the side DA.
    """
    n = len(p)
    e = [sub(p[(i + 1) % n], p[i]) for i in range(n)]
    for i in range(n):
        for j in range(i):
            if 0 in (cross(e[i], e[j]), dot(e[i], e[j]), dot(e[i], e[j]) ** 2 - cross(e[i], e[j]) ** 2):
                raise Degenerate
    pieces, inscribed = [], []
    for i in range(n):
        for j in range(n):
            for k in range(n):
                if i == j == k:
                    continue
                # C = D + J(A - D) lies on the line of edge k: a t + b r + c = 0, r the position of D
                a = dot(e[k], e[i])
                b = cross(e[k], e[j]) - dot(e[k], e[j])
                c = cross(e[k], sub(add(p[j], J(sub(p[i], p[j]))), p[k]))
                slope = F(-c, b), F(-a, b)
                A = p[i], e[i]
                D = at((p[j], e[j]), slope[0]), (slope[1] * e[j][0], slope[1] * e[j][1])
                side = sub(A[0], D[0]), sub(A[1], D[1])
                C = add(D[0], J(side[0])), add(D[1], J(side[1]))
                B = add(A[0], J(side[0])), add(A[1], J(side[1]))
                size = dot(e[k], e[k])
                place = F(dot(sub(C[0], p[k]), e[k]), size), F(dot(C[1], e[k]), size)
                lo, hi = F(0), F(1)
                for start, speed in (slope, place):
                    if speed == 0:
                        raise Degenerate
                    ends = sorted((-start / speed, (1 - start) / speed))
                    lo, hi = max(lo, ends[0]), min(hi, ends[1])
                if lo >= hi:
                    continue
                cuts = [lo, hi]
                for m in range(n):
                    speed, start = cross(e[m], B[1]), cross(e[m], sub(B[0], p[m]))
                    if speed == 0:
                        if start == 0:
                            raise Degenerate
                        continue
                    t = F(-start) / speed
                    if not lo <= t <= hi:
                        continue
                    r = F(dot(sub(at(B, t), p[m]), e[m]), dot(e[m], e[m]))
                    if at(side, t) == (0, 0):
                        continue                            # the square has shrunk to a vertex
                    if 0 <= r <= 1:
                        if r in (0, 1) or t in (lo, hi):
                            raise Degenerate
                        cuts.append(t)
                        inscribed.append((at(A, t), at(D, t)))
                cuts.sort()
                for x, y in zip(cuts, cuts[1:]):
                    if x == y:
                        raise Degenerate
                    pieces.append((i, j, A, D, slope, x, y, inside(p, at(B, (x + y) / 2))))
    if len(inscribed) % 4:
        sys.exit("FAILED: an inscribed square was not found once for each of its sides")
    return pieces, inscribed


def bernstein(q, x, y):
    """Coefficients whose common sign decides the sign of q0 + q1 t + q2 t^2 on [x, y]."""
    return (q[0] + q[1] * x + q[2] * x * x, q[0] + q[1] * (x + y) / 2 + q[2] * x * y,
            q[0] + q[1] * y + q[2] * y * y)


def roots(q, g, x, y, known=None):
    """Number of roots of the quadratic q in (x, y) at which the quadratic g is positive.

    If one end of the interval is a known root of q, that factor is divided out first."""
    if known is not None:
        q = [q[1] + q[2] * known, q[2], F(0)]
    cuts = [x, y]
    if q[2]:
        top = -q[1] / (2 * q[2])
        if x < top < y:
            cuts = [x, top, y]
    count = 0
    for x, y in zip(cuts, cuts[1:]):                        # q is monotone on each part
        left, right = bernstein(q, x, y)[0], bernstein(q, x, y)[2]
        if left == 0 or right == 0:
            raise Degenerate
        if (left > 0) == (right > 0):
            continue
        while True:
            signs = {(v > 0) - (v < 0) for v in bernstein(g, x, y)}
            if signs in ({1}, {-1}):
                break
            mid = (x + y) / 2
            value = bernstein(q, x, mid)[2]
            if value == 0:
                raise Degenerate
            x, y = (mid, y) if (value > 0) == (left > 0) else (x, mid)
        count += signs == {1}
    return count


def product(form, a, b):
    """The bilinear form of two affine motions as a quadratic in time."""
    return form(a[0], b[0]), form(a[0], b[1]) + form(a[1], b[0]), form(a[1], b[1])


def contacts(pieces, o, c, s):
    """Contacts at o with B strictly inside, and all contacts regardless of B."""
    good = total = 0
    for _, _, A, D, _, x, y, ok in pieces:
        a, d = (sub(A[0], o), A[1]), (sub(D[0], o), D[1])
        dots, turns = product(dot, a, d), product(cross, a, d)
        # At 180 degrees the equation also vanishes where the square shrinks to a point. That is no contact.
        known = next((t for t in (x, y) if s == 0 and at(A, t) == at(D, t)), None)
        # the angle from A to D seen from o equals (c, s): one equation and one sign
        found = roots([F(s * u - c * v) for u, v in zip(dots, turns)],
                      [F(c * u + s * v) for u, v in zip(dots, turns)], x, y, known)
        total += found
        good += ok and found
    return good, total


def covering(inscribed, o, c, s):
    """Number of inscribed squares whose region holds o."""
    within = beyond = 0
    for a, d in inscribed:
        side, w = sub(a, d), sub(o, d)
        x, y = dot(w, side), dot(w, J(side))
        size = dot(side, side)
        a, d = sub(a, o), sub(d, o)
        if y > 0 and 0 < x < size and y < size:
            within += 1
        elif y < 0:
            seen = s * dot(a, d) - c * cross(a, d)
            if seen == 0:
                raise Degenerate
            beyond += seen < 0
        elif y in (0, size) and 0 <= x <= size:
            raise Degenerate
    if within % 4:
        sys.exit("FAILED: a covering square was not found once for each of its sides")
    return within // 4 + beyond


def observer(rng, p, kind):
    """A random rational point: anywhere (0), inside the polygon (1) or close to an edge (2)."""
    while True:
        o = F(rng.randint(0, 60 * 997), 997), F(rng.randint(0, 60 * 991), 991)
        if kind == 2:
            i, t = rng.randrange(len(p)), F(rng.randint(1, 9972), 9973)
            e = sub(p[(i + 1) % len(p)], p[i])
            h = F(rng.choice((-1, 1)), 10 ** rng.randint(1, 6) + 1)
            o = add(at((p[i], e), t), (h * J(e)[0], h * J(e)[1]))
        if kind != 1 or inside(p, o):
            return o


def main(seed=1, polygons=400):
    rng = random.Random(seed)
    done = dropped = skipped = points = even = even_control = placed = wrong = wrong_control = busy = 0
    angles = {}
    while done < polygons:
        p = polygon(rng)
        if p is None:
            continue
        try:
            pieces, inscribed = three_corners(p)
        except Degenerate:
            dropped += 1
            continue
        done += 1
        for _ in range(10):
            i, t = rng.randrange(len(p)), F(rng.randint(1, 9972), 9973)
            first = sum(ok and a == i and x < t < y for a, _, _, _, _, x, y, ok in pieces)
            last = sum(ok and d == i and x < (t - r[0]) / r[1] < y for _, d, _, _, r, x, y, ok in pieces)
            points += 1
            even += (first + last) % 2 == 0
            even_control += first % 2 == 0
        for trial in range(12):
            o = observer(rng, p, trial // 3 % 3)
            c, s = [(0, 1), (-1, 1), (-1, 0)][trial % 3] if trial < 9 else (-rng.randint(1, 30), rng.randint(1, 30))
            try:
                w, everything = contacts(pieces, o, c, s)
                cover, b = covering(inscribed, o, c, s), inside(p, o)
            except Degenerate:
                skipped += 1
                continue
            placed += 1
            busy += bool(w or cover)
            wrong += (cover + w + b) % 2
            wrong_control += (cover + everything + b) % 2
            name = ("90", "135", "180")[trial % 3] if trial < 9 else "random"
            angles[name] = angles.get(name, 0) + 1
    print(f"{done} polygons used, {dropped} dropped, {skipped} trials skipped")
    print(f"N(X) at {points} points: {even} even (must be 0). Control, corner A only: {even_control} even")
    print(f"identity in {placed} trials: {wrong} failures (must be 0). Control, ignoring B: {wrong_control}")
    print("  trials by angle:", ", ".join(f"{k}: {angles[k]}" for k in sorted(angles)),
          f"| with something to count: {busy}")
    # each angle group has three trials per polygon, and hardly any may be skipped
    thin = dropped > done or len(angles) < 4 or 100 * min(angles.values()) < 99 * 3 * done
    if even or wrong or not even_control or not wrong_control or thin:
        sys.exit("FAILED")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main(*map(int, sys.argv[1:]))
