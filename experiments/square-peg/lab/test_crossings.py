"""Proof draft A12. Disjoint passage counts and boundary cases."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import unittest

from crossings import check, passages
import returns


def sample():
    path = Path(__file__).parent / "examples" / "crossings.json"
    return json.loads(path.read_text(), parse_float=F)


class CrossingTests(unittest.TestCase):
    def test_new_case(self):
        data = sample()
        self.assertEqual(returns.check(data)["status"], "inconclusive")
        out = check(data)
        self.assertEqual(out["passage_knots"], [(0, 1)])
        self.assertEqual(out["H_must_exceed"], F(1959, 5))
        self.assertEqual(out["C"], F(3, 20))
        self.assertEqual(out["status"], "certified")

    def test_alternations(self):
        radii = [0, 3, 2, 3, 4, 4, 3, 2, 5, 3]
        self.assertEqual(list(passages(radii, 2, 4)), [(2, 4), (5, 7), (7, 8)])
        with self.assertRaises(ValueError):
            list(passages(radii, 4, 4))

    def test_exhaustive_counts(self):
        # Independent interval scheduling DP. Endpoints can be shared.
        for radii in product((1, 2, 3), repeat=7):
            best = [0]
            for j, end in enumerate(radii[1:], 1):
                best.append(max([best[-1]] + [best[i]+1 for i in range(j)
                                              if abs(radii[i]-end) == 2]))
            self.assertEqual(len(list(passages(radii, 1, 3))), best[-1])

    def test_reversals(self):
        data = sample()
        data["knots"][1:1] = [[F(85, 100), 0], [F(65, 100), 0]]
        out = check(data)
        self.assertEqual((out["Q"], out["N"]), (3, 9))
        self.assertEqual(out["status"], "inconclusive")

    def test_threshold(self):
        data = sample()
        data["knots"][2][1] = check(data)["H_must_exceed"]
        self.assertEqual(check(data)["status"], "inconclusive")
        data["knots"][2][1] += F(1, 10**20)
        self.assertEqual(check(data)["status"], "certified")

    def test_width(self):
        data = sample()
        for delta, status in [(0, "certified"), (F(1, 10**20), "inconclusive")]:
            v = 1+F(1, 109300)+delta
            data["knots"][3][0] = data["burst"][1] = v
            self.assertEqual(check(data)["status"], status)

    def test_scale(self):
        data = sample()
        for part in data["knots"]:
            part[0] *= 13
        data["burst"] = [13*x for x in data["burst"]]
        self.assertEqual(check(data)["width_cost"], F(1093, 10**7))
        self.assertEqual(check(data)["status"], "certified")


if __name__ == "__main__":
    unittest.main()
