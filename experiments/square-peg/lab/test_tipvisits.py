from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from tipvisits import check


class TipVisitsTests(unittest.TestCase):
    def setUp(self):
        example = Path(__file__).with_name("examples") / "tipvisits.json"
        self.data = json.loads(example.read_text())

    def test_tangent_and_vertices(self):
        result = check(self.data)
        foot = F(144, 25)
        self.assertEqual([(c["interval"], c["count"]) for c in result["counts"]],
                         [([1, foot], 2), ([foot, foot], 3), ([foot, 9], 4),
                          ([9, 9], 3), ([9, 16], 2), ([16, 16], 1)])
        self.assertEqual(result["below_threshold"], [
            dict(interval=[1, foot], closed=[True, False]),
            dict(interval=[9, 16], closed=[False, True])])
        self.assertEqual(result["largest_squared_ratio_sup"], foot)
        self.assertEqual((result["min_count"], result["max_count"]), (1, 4))

    def test_isolated_window_endpoints(self):
        data = dict(self.data, radii_squared=["144/25", 9], threshold=4)
        result = check(data)
        self.assertEqual(result["below_threshold"], [
            dict(interval=[x, x], closed=[True, True]) for x in (F(144, 25), 9)])
        self.assertEqual(result["largest_squared_ratio_sup"], 1)
        interior = result["counts"][1]
        self.assertEqual(interior, dict(interval=[F(144, 25), 9], closed=[False, False], count=4))
        full = check(dict(data, threshold=3))
        self.assertEqual(full["below_threshold"], [])
        self.assertIsNone(full["largest_squared_ratio_sup"])

    def test_simultaneous_maxima_and_outside(self):
        result = check(dict(self.data, polygon=[[0, 0], [2, 0], [0, 2]],
                            radii_squared=[3, 5]))
        self.assertEqual([c["count"] for c in result["counts"]], [4, 2, 0])
        self.assertEqual(result["counts"][1]["interval"], [4, 4])
        self.assertEqual(result["below_threshold"],
                         [dict(interval=[4, 5], closed=[True, True])])

    def test_rectangular_detour(self):
        # Squared radius has local extrema 8 and 4. The projection at
        # (2,0) is an edge endpoint and contributes just one visit.
        polygon = [[0, 0], [1, 0], [1, -2], [2, -2], [2, 0], [4, 0], [4, 3], [0, 3]]
        result = check(dict(self.data, polygon=polygon, radii_squared=["1/2", 16], threshold=4))
        self.assertEqual([c["count"] for c in result["counts"]], [2, 3, 4, 3, 2])
        self.assertEqual(result["below_threshold"], [
            dict(interval=[F(1, 2), 4], closed=[True, True]),
            dict(interval=[8, 16], closed=[True, True])])
        self.assertEqual(result["largest_squared_ratio_sup"], 8)

    def test_rational_center_and_explicit_closure(self):
        # Translate, subdivide a radial edge and move the starting vertex.
        polygon = [["7/2", 1], ["1/2", 5], ["1/2", 1], [2, 1], ["7/2", 1]]
        result = check(dict(self.data, polygon=polygon, vertex=2))
        self.assertEqual(result["center"], (F(1, 2), 1))
        self.assertEqual(result["counts"], check(self.data)["counts"])

    def test_all_below(self):
        result = check(dict(self.data, radii_squared=[17, 24]))
        self.assertEqual(result["counts"],
                         [dict(interval=[17, 24], closed=[True, True], count=0)])
        self.assertEqual(result["largest_squared_ratio_sup"], F(24, 17))

    def test_validation(self):
        for change in (dict(radii_squared=[0, 1]), dict(radii_squared=[1, 1]),
                       dict(radii_squared=[2, 1]), dict(vertex=-1), dict(vertex=3),
                       dict(threshold=True), dict(polygon=self.data["polygon"][::-1])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(dict(self.data, **change))


if __name__ == "__main__":
    unittest.main()
