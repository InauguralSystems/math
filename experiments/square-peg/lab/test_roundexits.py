"""A333. Rational exclusion of every normalized size box on the first spirals."""
from collections import Counter
from fractions import Fraction as Q
import unittest

from test_criticalspiral import I, coords, norm2, phase_b


HEIGHT = Q(".02011")
STRAIGHT = Q(".096")
COS_LOWER = tuple(map(Q, (".954", ".076", ".586", ".969")))
SUM_COS_UPPER = Q(".853")


def height(p, q):
    return HEIGHT * max(p[0], q[0]), HEIGHT * max(p[1], q[1])


def bounds(p, q, h):
    """Upper numerator, lower squared denominator of the cosine bound."""
    n = 2*(p[1]+q[1])-1+3*h[1]
    den = 8*(p[0]+h[0])*(q[0]+h[0])
    return n, den


def reject(a, b):
    """Try each straight pair, then each runner against both its neighbors."""
    sizes = (a, b, (1-a[1], 1-a[0]), (1-b[1], 1-b[0]))
    for j, p in enumerate(sizes):
        q = sizes[(j+1) % 4]
        n, den = bounds(p, q, height(p, q))
        if n < 0:
            return "negative"
        if min(p[0], q[0]) >= STRAIGHT * max(p[1], q[1]):
            if n*n < COS_LOWER[j]**2 * den:
                return "straight"

    for j, p in enumerate(sizes):
        q, w = sizes[(j+1) % 4], sizes[j-1]
        smaller = min(q[0], w[0])
        h = height(q, w)
        if p[1] >= smaller or h[1] >= Q(".21") * smaller:
            continue
        # The same runner at the same height gives angles x,y with
        # x+y = alpha_j + alpha_{j-1} modulo pi. Bound both cosines.
        n, den = bounds(p, q, h)
        r, div = bounds(p, w, h)
        if min(n, r) < 0:
            return "negative"
        X, Y = n*n/den, r*r/div
        # 1-cos²(x+y) = cos²x + cos²y - 2 cos(x+y) cos x cos y.
        # Hence 1-D²-X-Y <= 2D sqrt(XY). Square only a positive gap.
        D = SUM_COS_UPPER
        gap = 1-D**2-X-Y
        if gap > 0 and gap**2 > 4*D**2*X*Y:
            return "paired"
    return None


class RoundExitsTest(unittest.TestCase):
    def test_angle_bounds(self):
        # A316's upper branch for the first opposite-spiral rate.
        rate = I("4.90775668", "4.90775669")
        lo, hi = "1.03114178", "1.031142"
        self.assertGreater(phase_b(I(lo), rate).lo, 1)
        self.assertLess(phase_b(I(hi), rate).hi, 1)
        points = [(I(1), I(0)), *coords(I(lo, hi), rate)]
        for j, p in enumerate(points):
            q, w = points[(j+1) % 4], points[j-1]
            # Rotate q/p by -pi/4. The real numerator has a factor 1/sqrt(2).
            t = p[0]*q[0]+p[1]*q[1]+p[0]*q[1]-p[1]*q[0]
            self.assertGreater((t*t-2*COS_LOWER[j]**2*norm2(p)*norm2(q)).lo, 0)
            # The summed angle is arg(q/w)-pi/2.
            cross = w[0]*q[1]-w[1]*q[0]
            diff = SUM_COS_UPPER**2*norm2(q)*norm2(w)-cross*cross
            self.assertGreater(diff.lo, 0)

    def test_closed_boxes(self):
        self.assertGreater(HEIGHT, Q("1.01")**2-1)
        self.assertLess(HEIGHT, STRAIGHT * (Q("1.1")**2-1))
        counts = Counter()
        pending = [(Q(0), Q(0), Q(1))]
        while pending:
            a, b, side = pending.pop()
            reason = reject((a, a+side), (b, b+side))
            if reason:
                counts[reason] += 1
                continue
            self.assertGreater(side, Q(1, 2048), (a, b, side))
            counts["split"] += 1
            half = side/2
            pending.extend((x, y, half)
                           for x in (a, a+half) for y in (b, b+half))
        self.assertEqual(counts, dict(split=708, negative=156, straight=647, paired=1322))


if __name__ == "__main__":
    unittest.main()
