"""Proof draft A145. Separation over radial bands, with exact clipping."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from armgap import _bound, _input, _portions, check
from endpoint import dot, sub


class ArmGapTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"armgap.json").read_text())

    def test_example(self):
        out = check(self.data, True)
        self.assertEqual(out["integral_lower"], F(4881655711, 6000000000))
        self.assertEqual(out["bands"][0]["relaxed_squared"], F(233, 16))
        self.assertEqual(out["bands"][1]["relaxed_squared"], F(49, 26))
        self.assertEqual(sum(b["integral_lower"] for b in out["bands"]), out["integral_lower"])

    def test_perpendicular(self):
        data = dict(incoming=[[-10, 10]], outgoing=[[10, 10]], radii=[8, 4, 2, 1])
        for band in check(data, True)["bands"]:
            self.assertEqual(band["relaxed_squared"], 2*(F(7, 10)*band["lo"])**2)
            self.assertEqual(band["integral_lower"], F(989949493, 2000000000))

    def test_edge_with_two_pieces(self):
        a, b = (F(-2), F(1)), (F(2), F(1))
        self.assertCountEqual(list(_portions([a, b], F(3, 2))),
                              [(a, (F(-3, 2), 1)), ((F(3, 2), 1), b)])

    def test_scale_and_exchange(self):
        for k in (F(7, 3), F(1, 10**50)):
            data = {name: [[str(k*x), str(k*y)] for x, y in self.data[arm]]
                    for name, arm in [("incoming", "outgoing"), ("outgoing", "incoming")]}
            data["radii"] = [str(k*F(r)) for r in self.data["radii"]]
            self.assertEqual(check(data), check(self.data))

    def test_sample_upper_estimate(self):
        arms, radii = _input(self.data)
        x, y = [[tuple(a+t*(b-a) for a, b in zip(p, q))
                 for p, q in zip(arm, arm[1:]) for t in (F(0), F(1, 3), F(2, 3), F(1))]
                for arm in arms]
        for radius in radii:
            square, lower = _bound(arms, radius)
            self.assertLessEqual(lower**2, square)
            self.assertGreater((lower+radius/10**9)**2, square)
            sampled = min(dot(sub(p, q), sub(p, q)) for p in x for q in y
                          if max(dot(p, p), dot(q, q)) >= radius**2)
            self.assertLessEqual(square, sampled)

    def test_invalid(self):
        for radii in ([], [1], [1, 2], [1, 1], [2, 0], [16, 3], [5, "1/0"], [5, True]):
            with self.assertRaises(ValueError):
                check(dict(self.data, radii=radii))
        for arm in ([], [[0, 0]], [[1, 5], [9, 12]], [[-9, 12], [-3, 4]]):
            with self.assertRaises(ValueError):
                check(dict(self.data, incoming=arm))


if __name__ == "__main__":
    unittest.main()
