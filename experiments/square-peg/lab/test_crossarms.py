"""Proof draft A89 / L112. Path comparisons and localized square witnesses."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from crossarms import DEFAULT, _at, _corners, _partition, _schedule, check


TRIANGLE = [[0, 0], [3, 0], [0, 3]]
EXAMPLE = json.loads((Path(__file__).parent / "examples/crossarms.json").read_text())


def _counts(report):
    return [(row["plus"]["k"], row["minus"]["k"]) for row in report["schedules"]]


class CrossarmsTest(unittest.TestCase):
    def test_different_counts_both_odd_sums(self):
        d = check(dict(polygon=TRIANGLE), witness=True)
        self.assertEqual(d["marks"], [1, 2])
        self.assertEqual(_counts(d), [(1, 0), (0, 1)])
        self.assertEqual(d["reason"], "different_counts")
        plus, minus = d["differences"]
        self.assertEqual([plus["difference"], minus["difference"]], [1, -1])
        self.assertEqual(plus["witness"]["pair"], (F(1, 2), F(1, 4)))
        self.assertEqual(minus["witness"]["pair"], (F(1, 2), F(3, 4)))
        self.assertEqual(plus["side_lower_bound_squared"], F(9, 80))

    def test_crossing_paths_cancel_globally(self):
        d = check(EXAMPLE, witness=True)
        self.assertEqual(_counts(d), [(0, 1), (0, 1)])
        self.assertEqual(d["reason"], "different_counts")
        rows = d["differences"]
        self.assertEqual([r["difference"] for r in rows], [-1, 1])
        self.assertEqual([r["levels"] for r in rows], [[0, 1], [1, 2]])
        self.assertEqual([r["witness"]["parameter_winding"] for r in rows], [1, -1])
        for row in rows:
            self.assertEqual(row["direction"], "minus")
            self.assertEqual(row["gap_laps"], F(1, 4))
            self.assertEqual(row["side_lower_bound_squared"], F(900, 53))
            proof = row["witness"]
            a, b = row["levels"]
            s, t = proof["pair"]
            self.assertTrue(a/2 < s < b/2 and a/2 < t < b/2)
            times = list(map(F, proof["square"]["times"]))
            self.assertEqual(times[:2], [(7+4*t) % 8, 3+4*s])
            poly = EXAMPLE["polygon"] + [EXAMPLE["polygon"][0]]
            z, u, v, w = [_at(poly, x) for x in times]
            self.assertEqual(_corners(z, u, 1), (w, v))
            self.assertGreaterEqual(F(proof["square"]["side_squared"]), F(900, 53))

    def test_order_of_comparison_reverses_degree(self):
        d = check(dict(EXAMPLE, schedules=EXAMPLE["schedules"][::-1]))
        self.assertEqual([r["difference"] for r in d["differences"]], [1, -1])

    def test_shared_subarcs_and_fractional_marks(self):
        first = [[0, 0], ["1/8", "1/8"], ["3/4", "1/8"], ["7/8", "1/4"],
                 ["7/8", "7/8"], [1, 1]]
        d = check(dict(polygon=TRIANGLE, marks=["5/2", "1/2"],
                       schedules=[first, [a[::-1] for a in first]]), witness=True)
        self.assertEqual(d["reason"], "different_counts")
        for row in d["differences"]:
            self.assertEqual(row["levels"], [F(1, 4), F(7, 4)])
            self.assertEqual(F(row["witness"]["square"]["side_squared"]), 2)

    def test_square_on_schedule(self):
        d = check(dict(xy=[[0, 0], [4, 0], [4, 3], [0, 3], [0, 0]]))
        self.assertEqual(d["reason"], "square_on_schedule")
        self.assertEqual(_counts(d), [(None, 0), (0, None)])
        hit = d["schedules"][0]["plus"]["hit"]
        self.assertEqual(hit["pair"], (F(1, 2), 0))
        self.assertEqual(hit["square"]["side_squared"], 9)

    def test_stationary_boundary_corner(self):
        # Along the initial step D is constant at (1,3) on the boundary.
        p = [[0, 0], [1, 0], [3, -1], [4, 0], [1, 3]]
        s = [[0, 0], ["1/2", "1/3"], [1, 1]]
        d = check(dict(polygon=p, marks=[0, 2], schedules=[s, s]), witness=True)
        self.assertEqual(d["reason"], "even_sum")
        self.assertEqual(d["eta_laps"], F(1, 4))
        self.assertGreaterEqual(F(d["witness"]["side_squared"]), d["side_lower_bound_squared"])

    def test_identical_paths_can_be_inconclusive(self):
        d = check(dict(polygon=TRIANGLE, schedules=[DEFAULT[0]]*2), witness=True)
        self.assertEqual(d["reason"], "inconclusive")
        self.assertNotIn("witness", d)

    def test_tangency_splits_bands(self):
        v = [[0, 0], ["1/3", 0], ["1/2", "1/2"], [1, "2/3"], [1, 1]]
        paths, bands = _partition([_schedule(v), _schedule([[0, 0], [1, 1]])])
        self.assertEqual(bands, [(0, 2), (2, 4)])
        self.assertEqual(paths[0][2], paths[1][2])

    def test_invalid_input(self):
        for marks in [[0, 0], [-1, 1], [1, 3], ["bad", 0]]:
            with self.assertRaises(ValueError):
                check(dict(polygon=TRIANGLE, marks=marks))
        with self.assertRaises(ValueError):
            check(dict(polygon=[[0, 0], [4, 0], [4, 3], [0, 3]], marks=[1, 2]))
        for s in [[[0, 0], [1, 0], [1, 1]], [[0, 0], [0, 1], [1, 1]],
                  [[0, 0], [1, "1/2"], ["1/2", 1], [1, 1]], [[0, 0], [0, 0], [1, 1]]]:
            with self.assertRaises(ValueError):
                check(dict(polygon=TRIANGLE, schedules=[s, DEFAULT[0]]))
        with self.assertRaises(ValueError):
            check(dict(polygon=TRIANGLE[::-1]))


if __name__ == "__main__":
    unittest.main()
