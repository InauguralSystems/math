"""Check of Narrow_Arrowhead.md: the curve (-1,0), (0,6), (1,0), (0,12).

Part 1 recomputes the height bounds of the proof in exact arithmetic, for 90 and for 64 degrees.
Part 2 follows the proof in floating point. For random interior observers O, angles and target ratios
it turns a chord inside the wedge the proof names until the ratio is met. Then it tests the result
directly: a counterclockwise square A, B, C, D with A and D on the polygon and B and C strictly inside,
O beyond the side DA and seeing it at the given angle, and the given ratio of depths.
The control runs Part 2 on a wider arrowhead, (0,3) and (0,9), where the same two wedges do not suffice.
Part 3 scans for the two numerical remarks under Scope. It is evidence, not a proof.
No dependencies, about 5 seconds. Usage: python3 narrow_arrowhead.py
"""
from fractions import Fraction as F
import math
import random
import sys


def bounds(h, H, k=F(1)):
    """Heights where the two families start and stop working. k = cot(angle / 2), at most 1 from 90 degrees up."""
    h, H = F(h), F(H)
    top = H - (H - h) * (H * H - 1 - k * H) / ((H + 1) ** 2 - h / H * (H - 1) ** 2)
    leg = h * (1 + h * H - k / 2 * (H - h)) / (1 + h * H + H - h)
    return top, leg


def depth(p, q):
    """Distance from q to the polygon, positive strictly inside."""
    inside, best = False, math.inf
    for i in range(4):
        (ax, ay), (bx, by) = p[i], p[(i + 1) % 4]
        ex, ey = bx - ax, by - ay
        t = max(0.0, min(1.0, ((q[0] - ax) * ex + (q[1] - ay) * ey) / (ex * ex + ey * ey)))
        best = min(best, math.hypot(q[0] - ax - t * ex, q[1] - ay - t * ey))
        if (ay > q[1]) != (by > q[1]) and q[0] < ax + (q[1] - ay) * ex / ey:
            inside = not inside
    return best if inside else -best


def chord(v, axis, half, tilt, o, angle):
    """Chord of the wedge at v whose normal is tilted from the axis, seen from o at the given angle.

    Returns its two ends and the two far corners of the square on the side away from v."""
    n = math.cos(axis + tilt), math.sin(axis + tilt)
    x, y = o[0] - v[0], o[1] - v[1]
    base, along = x * n[0] + y * n[1], y * n[0] - x * n[1]
    t1, t2 = math.tan(half + tilt), math.tan(half - tilt)
    p = base                                                  # at 180 degrees the chord passes through o
    if angle < math.pi:                                       # otherwise p solves a quadratic, p >= base
        k = 1 / math.tan(angle)
        qa = 1 - t1 * t2 - k * (t1 + t2)
        qb = along * (t1 - t2) - 2 * base + k * base * (t1 + t2)
        qc = along * along + base * base
        p = (-qb + math.sqrt(max(0.0, qb * qb - 4 * qa * qc))) / (2 * qa)
    foot, s = (v[0] + p * n[0], v[1] + p * n[1]), p * (t1 + t2)
    a = foot[0] + p * t1 * n[1], foot[1] - p * t1 * n[0]
    d = foot[0] - p * t2 * n[1], foot[1] + p * t2 * n[0]
    return a, d, (a[0] + s * n[0], a[1] + s * n[1]), (d[0] + s * n[0], d[1] + s * n[1])


def error(p, o, angle, target, a, b, c, d):
    """Largest error in the definition of a placement with the target ratio. None if b or c is not inside."""
    db, dc = depth(p, b), depth(p, c)
    if min(db, dc) <= 0:
        return None
    j = d[1] - a[1], a[0] - d[0]                              # J(A - D), so B = A + j and C = D + j
    x, y, z, w = a[0] - o[0], a[1] - o[1], d[0] - o[0], d[1] - o[1]
    seen = math.atan2(x * w - y * z, x * z + y * w)           # from A to D, positive if o is beyond the side DA
    return max(map(abs, (depth(p, a), depth(p, d),
                         b[0] - a[0] - j[0], b[1] - a[1] - j[1], c[0] - d[0] - j[0], c[1] - d[1] - j[1],
                         math.cos(seen) - math.cos(angle), math.sin(seen) - math.sin(angle),
                         dc / (db + dc) - target)))


def trial(p, cut, o, angle, target):
    """Largest error in meeting the target ratio, or None if the family fails. The cut divides the two cases."""
    h, H = p[1][1], p[3][1]
    if o[1] > cut:                                            # wedge at the apex, axis pointing down
        v, axis, half = (0.0, H), -math.pi / 2, math.atan(1 / H)
    else:                                                     # wedge at the foot of the leg holding o
        v = (math.copysign(1.0, o[0]), 0.0)
        a, b = math.atan2(h, -v[0]), math.atan2(H, -v[0])
        axis, half = (a + b) / 2, abs(a - b) / 2

    def ratio(tilt):
        a, d, b, c = chord(v, axis, half, tilt, o, angle)
        x, y = depth(p, b), depth(p, c)
        return (y / (x + y) if min(x, y) > -1e-9 and x + y > 0 else None), a, d, b, c

    ends = [ratio(t)[0] for t in (-half, half)]
    if None in ends or min(ends) > 1e-6 or max(ends) < 1 - 1e-6:
        return None
    lo, hi = (-half, half) if ends[0] < ends[1] else (half, -half)
    for _ in range(60):
        mid = (lo + hi) / 2
        r = ratio(mid)[0]
        if r is None:
            return None
        lo, hi = (mid, hi) if r < target else (lo, mid)
    _, a, d, b, c = ratio(lo)
    return error(p, o, angle, target, a, b, c, d)


def sample(p, cut, low, high, count, rng):
    """Random trials at angles from low to high: the number that fail and the worst error of the others."""
    h, H = p[1][1], p[3][1]
    failed, worst = 0, 0.0
    for _ in range(count):
        while True:                                           # anywhere, near the dividing height, near a corner
            kind = rng.random()
            o = rng.uniform(-1, 1), rng.uniform(0, H) if kind < 0.4 else rng.uniform(cut - 0.1, cut + 0.1)
            if kind > 0.5:
                corner = rng.choice(p)
                r, t = 10 ** rng.uniform(-3, 0.3), rng.uniform(0, 2 * math.pi)
                o = corner[0] + r * math.cos(t), corner[1] + r * math.sin(t)
            if h * (1 - abs(o[0])) + 1e-6 < o[1] < H * (1 - abs(o[0])) - 1e-6:
                break
        angle = rng.choice([low, (low + high) / 2, high, rng.uniform(low, high)])
        e = trial(p, cut, o, angle, rng.uniform(0.001, 0.999))
        if e is None:
            failed += 1
        else:
            worst = max(worst, e)
    return failed, worst


def smaller_depth(p, a, d):
    """The smaller of the depths of B and C for the square with side DA."""
    j = d[1] - a[1], a[0] - d[0]
    return min(depth(p, (a[0] + j[0], a[1] + j[1])), depth(p, (d[0] + j[0], d[1] + j[1])))


def best_at_angle(p, o, angle, steps):
    """Largest smaller depth over the squares seen from o at the angle."""
    def ends(t):
        x, y = math.cos(t), math.sin(t)
        for (ax, ay), (bx, by) in zip(p, p[1:] + p[:1]):
            ex, ey, wx, wy = bx - ax, by - ay, ax - o[0], ay - o[1]
            c = x * ey - y * ex
            if c and 0 <= (wx * y - wy * x) / c < 1 and (wx * ey - wy * ex) / c > 0:
                r = (wx * ey - wy * ex) / c
                yield o[0] + r * x, o[1] + r * y
    turns = (2 * math.pi * i / steps for i in range(steps))
    return max(smaller_depth(p, a, d) for t in turns for a in ends(t) for d in ends(t + angle))


def best_at_gap(p, gap, steps):
    """Largest smaller depth over the chords from P = D = g(t) to Q = A = g(t + gap).

    Here g runs once around p counterclockwise at constant speed."""
    lengths = [math.dist(a, b) for a, b in zip(p, p[1:] + p[:1])]

    def g(t):
        s = t % 1 * sum(lengths)
        for i, length in enumerate(lengths):
            if s <= length or i == 3:
                (ax, ay), (bx, by) = p[i], p[(i + 1) % 4]
                return ax + (bx - ax) * s / length, ay + (by - ay) * s / length
            s -= length
    return max(smaller_depth(p, g(i / steps + gap), g(i / steps)) for i in range(steps))


def main():
    ok = True
    k64 = F(1601, 1000)                                       # slightly more than cot(32 degrees)
    ok &= k64 > 1 / math.tan(math.radians(32))
    for name, k, cut in (("90", F(1), F(5)), ("64", k64, F(31, 6))):
        top, leg = bounds(6, 12, k)
        # the bounds as the note states them, from w < 288/217 in Case 1 and the last display of Case 2
        ok &= top == 12 - F(12, 217) * (143 - 12 * k) and leg == F(6, 79) * (73 - 3 * k) and top < cut < leg
        print(f"{name} degrees: Case 1 works above {float(top):.4f}, Case 2 up to {float(leg):.4f}, divided at {cut}")
    ok &= bounds(6, 12) == (12 - F(131, 24) * F(288, 217), 5 * F(420, 395))
    for h, k in ((F(6), F(1)), (F(10), F(5)), (F(33), F(2, 7)), (F(1000), F(1000))):   # the arrowheads (0,h), (0,2h)
        ok &= bounds(h, 2 * h, k) == (2 * h - 2 * h * (4 * h * h - 2 * k * h - 1) / (4 * h * h + 12 * h + 1),
                                      h * (4 * h * h - k * h + 2) / (4 * h * h + 2 * h + 2))

    rng = random.Random(1)
    narrow, wide = ([(-1.0, 0.0), (0.0, h), (1.0, 0.0), (0.0, H)] for h, H in ((6.0, 12.0), (3.0, 9.0)))
    # the depth function at two points where it is known: the ratio test below relies on it
    ok &= abs(depth(narrow, (0.0, 8.0)) - 4 / math.sqrt(145)) < 1e-12
    ok &= abs(depth(narrow, (0.0, 5.0)) + 1 / math.sqrt(37)) < 1e-12
    right, straight = math.pi / 2, math.pi
    for name, cut, low, high, count in (("90 to 180", 5.0, right, straight, 6000),
                                        ("64 to 90", 31 / 6, math.radians(64), right, 2000)):
        failed, worst = sample(narrow, cut, low, high, count, rng)
        ok &= not failed and worst < 1e-7
        print(f"{name} degrees: {count} random (observer, angle, ratio) triples, {failed} failed, worst error {worst:.1e}")
    control, _ = sample(wide, 2.5, right, straight, 1500, rng)
    ok &= control > 0
    print(f"control on the wider arrowhead: {control} of 1500 failed (must be positive)")

    seen, seen_control = best_at_angle(narrow, (0.0, 8.0), math.radians(15), 20000), best_at_angle(narrow, (0.0, 8.0), right, 2000)
    gap, gap_control = best_at_gap(narrow, 0.56, 20000), best_at_gap(narrow, 0.3, 2000)
    ok &= seen < 0 < seen_control and gap < 0 < gap_control
    print(f"observer (0,8): largest smaller depth of B and C at 15 degrees {seen:.4f}, at 90 degrees {seen_control:.4f}")
    print(f"chords with 0.56 of the perimeter from P to Q: largest smaller depth {gap:.4f}, with 0.3: {gap_control:.4f}")
    if not ok:
        sys.exit("FAILED")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
