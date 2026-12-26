"""Proof draft A14. Visit multiplicity, one-sided ranges and exact spreads."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

import crossings
from fibres import check, first_range, spread
from returns import oscillation


def sample():
    path = Path(__file__).parent / "examples" / "fibres.json"
    return json.loads(path.read_text(), parse_float=F)


class FibreTests(unittest.TestCase):
    def test_excursion(self):
        data = sample()
        old = crossings.check(data)
        self.assertEqual(old["C"], F(99999, 10))
        self.assertEqual(old["status"], "inconclusive")
        out = check(data)
        self.assertEqual(out["B"], F(1, 5))
        self.assertEqual(out["maximizing_times"], [5, 7])
        self.assertEqual(out["H_must_exceed"], F(254, 5))
        self.assertEqual(out["status"], "certified")

    def test_one_sided_limit(self):
        knots = [(0, 0), (1, 0), (1, 10), (2, 1)]
        self.assertEqual(first_range(knots, 1, 2), 10)
        self.assertEqual(first_range(knots, F(1, 2), 1), 0)
        self.assertEqual(first_range(knots, F(3, 2), 2), F(9, 2))
        self.assertEqual(spread(knots, 1), (10, 1, [1, 2]))

    def test_non_record_excursion(self):
        knots = [(0, 0), (2, 0), (1, 100), (2, 0), (4, 1)]
        self.assertEqual(first_range(knots, 1, 4), 1)
        self.assertEqual(oscillation(knots, 1, 4), 100)
        self.assertEqual(spread(knots, F(3, 2)), (50, F(3, 2), [F(3,4), F(5,2)]))

    def test_plateau(self):
        knots = [(0, 0), (2, -7), (2, 9), (2, -10), (2, 5), (4, 0)]
        self.assertEqual(spread(knots, 1), (19, 2, [2, 3]))
        self.assertEqual(spread(knots, 3)[0], 0)

    def test_strict_and_width(self):
        data = sample()
        data["knots"][2][1] = F(254, 5)
        self.assertEqual(check(data)["status"], "inconclusive")
        data["knots"][2][1] += F(1, 100000)
        self.assertEqual(check(data)["status"], "certified")
        data["knots"][3][0] = data["burst"][1] = F(101, 100)
        self.assertEqual(check(data)["status"], "inconclusive")


if __name__ == "__main__":
    unittest.main()
