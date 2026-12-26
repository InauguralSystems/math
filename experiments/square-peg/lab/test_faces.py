"""Proof draft A85 / L108. Controls for fixed opposing supports and face orders."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from faces import check


EXAMPLE = json.loads((Path(__file__).parent / "examples/faces.json").read_text())
PARALLEL = [[0, 0], [1, 0], [10, 7], [4, 3], [1, 7], [-10, 7]]


def _runs(d):
    return [(m, part, r) for event in d["events"] for variant in event
            for m in variant["moves"] for part in m["parts"] for r in part["runs"]]


class FacesTest(unittest.TestCase):
    def test_two_gaps_on_one_face(self):
        d = check(EXAMPLE, witness=True)
        self.assertEqual(d["reason"], "even_winding")
        self.assertEqual((d["min_winding"], d["max_winding"]), (2, 2))
        first, second = _runs(d)
        move, plus, r = first
        self.assertEqual(move["face"], [1, 6])
        self.assertEqual(move["pivot"], 0)
        self.assertEqual([g["interval"] for g in move["gaps"]], [[1, 3], [4, 6]])
        self.assertEqual([g["relative_depth"] for g in move["gaps"]], [F(4, 7), F(5, 7)])
        self.assertEqual(plus["required_relative_depth_above"], F(7, 17))
        self.assertEqual(second[1]["required_relative_depth_above"], F(7, 18))
        self.assertEqual((plus["sign"], second[1]["sign"]), (1, -1))
        self.assertEqual(r["interval"], [F(24, 13), F(123, 62)])
        self.assertEqual(second[2]["interval"], [F(323, 64), F(37, 7)])
        self.assertEqual([row[2]["contacts"] for row in (first, second)], ["CD", "CD"])
        self.assertEqual(d["eta_laps"], F(1, 7))
        self.assertEqual(d["side_lower_bound_squared"], F(169, 1010))
        self.assertGreaterEqual(F(d["witness"]["side_squared"]), F(169, 1010))

    def test_crossing_the_clock_seam(self):
        p = EXAMPLE["polygon"]
        d = check({"polygon": p[2:] + p[:2]})
        self.assertEqual(d["min_winding"], 2)
        self.assertEqual(_runs(d)[0][0]["face"], [6, 4])
        self.assertGreater(_runs(d)[0][2]["interval"][0], 6)
        self.assertGreater(_runs(d)[1][2]["interval"][0], 7)

    def test_parallel_orders_locate_a_side(self):
        d = check({"polygon": PARALLEL}, witness=True)
        self.assertEqual(d["reason"], "different_windings")
        self.assertEqual((d["min_winding"], d["max_winding"]), (0, 1))
        local, = d["local_tests"]
        self.assertEqual(local["ordered_faces"], [[0, 1], [2, 5]])
        self.assertEqual(local["weights"], [1, 0])
        self.assertEqual(local["distance_squared"], 18)
        a, b, _, _ = map(F, d["witness"]["times"])
        self.assertTrue(0 <= a <= 1 and 2 <= b <= 5)
        self.assertGreaterEqual(F(d["witness"]["side_squared"]), 18)

    def test_same_axis_returns(self):
        p = [[0, 0], [11, 7], [1, 1], [1, 7], [-1, 7], [-1, 1], [-10, 7]]
        d = check({"polygon": p})
        self.assertEqual(d["reason"], "even_winding")
        self.assertEqual(d["min_winding"], 0)
        self.assertEqual([r["contacts"] for m, part, r in _runs(d)], ["DD", "CC"])

    def test_odd_is_inconclusive(self):
        d = check({"polygon": [[0, 0], [9, 7], [2, 2], [1, 7], [-10, 7]]})
        self.assertEqual(d["reason"], "inconclusive")
        self.assertEqual(d["min_winding"], 1)
        self.assertNotIn("side_lower_bound_squared", d)
        self.assertEqual(_runs(d)[0][2]["interval"], [F(7, 4), F(32, 15)])

    def test_square_on_supported_portion(self):
        d = check({"xy": [[0, 0], [6, 0], [6, 4], [0, 4], [0, 0]]})
        self.assertEqual(d["reason"], "square_on_sweep")
        self.assertEqual(d["side_squared"], 16)
        self.assertEqual(d["square"], [(6, 0), (6, 4), (2, 4), (2, 0)])

    def test_convex_and_scale(self):
        d = check({"polygon": [[0, 0], ["7/3", 0], ["2/3", "5/3"]]}, witness=True)
        self.assertEqual(d["eta_laps"], F(1, 4))
        self.assertFalse(_runs(d))
        self.assertEqual(d["min_winding"], 0)
        self.assertGreaterEqual(F(d["witness"]["side_squared"]), d["side_lower_bound_squared"])

    def test_invalid_input(self):
        for p in [PARALLEL[::-1], [[0, 0], [2, 2], [0, 2], [2, 0]],
                  [[0, 0], [5, 0], [2, 0], [1, 6]]]:
            with self.assertRaises(ValueError):
                check({"polygon": p})


if __name__ == "__main__":
    unittest.main()
