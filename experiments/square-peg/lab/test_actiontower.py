from fractions import Fraction as F
from itertools import combinations, pairwise
import unittest

from actiontower import (CENTER, INNER2, POINTS, RATIO, check, det, distance2,
                         geometry, intersects, norm2, sub)


class ActionTowerTests(unittest.TestCase):
    def test_simple_polyline_and_disk(self):
        edges = list(pairwise(POINTS))
        intersections = [(i, j) for i, j in combinations(range(len(edges)), 2)
                         if intersects(*edges[i], *edges[j])]
        self.assertEqual(intersections, [(i, i+1) for i in range(10)])
        self.assertEqual([distance2(CENTER, *edge) for edge in edges],
                         [F(17, 25), 0, F(17, 25), F(1297, 25), F(1936, 25),
                          F(1377, 25), F(97, 25), F(64, 17), F(137, 25), 9, 90])
        self.assertTrue(intersects((0, 0), (2, 1), (1, 1), (1, 0)))
        self.assertTrue(intersects((0, 0), (2, 0), (1, 0), (3, 0)))

    def test_inner_contacts(self):
        for i in range(101):
            s = 1+F(i, 10000)
            x = (-4*s, -s)
            self.assertEqual(norm2(sub(x, CENTER)), 17*(s-1)**2)
            self.assertLess(norm2(sub(x, CENTER)), INNER2)
        self.assertEqual(geometry()["largest_designated_inner_distance_squared"],
                         F(17, 10000))

    def test_signs_and_scaling(self):
        for a, d in ((F(1, 11), F(1, 100)), (F(91, 2), F(2, 7))):
            previous_min = None
            for n in range(8):
                result = check(a, d, n)
                correction = result["k"]*F(81, 64000000)
                f = [F(0)]
                for p, q in pairwise(POINTS):
                    f.append(f[-1]+det(p, q)/2)
                x, y, z, w = f[1]+correction, f[3], f[5], f[7]
                self.assertEqual((w+y-x-z)*(d*RATIO**n)**2, -a)
                lo, hi = result["J_interval"]
                if previous_min is not None:
                    self.assertEqual(hi, previous_min)
                previous_min = lo

    def test_local_square_and_tail(self):
        result = check()
        self.assertEqual(result["twist"]["radians_lower_bound"], F(2465792, 50625))
        self.assertGreater(result["twist"]["radians_lower_bound"], 32)
        self.assertEqual(result["twist"]["reflected_interval"], (F(9, 50), F(6, 25)))
        self.assertEqual(result["unit_width"]*result["unit_tail_height"]/2,
                         result["unit_area_deficit"])
        self.assertEqual(result["unit_area_deficit"]*(1-RATIO**2), F(93, 25))

    def test_invalid_parameters(self):
        for args in ((0, 1, 0), (1, -1, 0), (1, 1, -1), (1, 1, True)):
            with self.assertRaises(ValueError):
                check(*args)


if __name__ == "__main__":
    unittest.main()
