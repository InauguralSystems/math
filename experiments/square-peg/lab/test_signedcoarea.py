from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import unittest

from signedcoarea import check


def example():
    path = Path(__file__).parent / "examples" / "signedcoarea.json"
    return json.loads(path.read_text(), parse_float=F)


def final(knots):
    return check({"knots": knots})["prefixes"][0]


class SignedCoareaTests(unittest.TestCase):
    def test_reversal_and_cancellation(self):
        result = check(example())
        self.assertEqual(result["status"], "certified")
        down, middle, up = result["prefixes"]
        self.assertEqual(down["direct"], F(199, 4))
        self.assertEqual(down["paired"], -F(1, 4))
        self.assertEqual(middle["time"], F(7, 3))
        self.assertEqual(middle["first_hit"], 200)
        self.assertEqual(middle["signed_coarea"], middle["first_hit"])
        self.assertEqual(middle["paired_cost"], F(1, 8))
        self.assertEqual(middle["pair_mass"], 2)
        self.assertEqual(middle["variation"], 6)
        self.assertEqual(middle["observed_bound"], F(1, 2))
        self.assertEqual(middle["pair_bound_if_admissible"], 3)
        self.assertEqual(middle["variation_bound_if_admissible"], F(9, 2))
        self.assertEqual(up["first_hit"], F(3201, 4))
        self.assertEqual(up["paired"], F(1, 4))
        self.assertEqual(up["direct"], F(1601, 2))

    def test_zero_and_flat_prefixes(self):
        rows = check({"knots": [[0, 1], [1, 3], [1, 103], [2, 105]],
                      "prefixes": [0, 1, "1.5", 3]})["prefixes"]
        self.assertEqual([r["direct"] for r in rows], [0, 2, 2, 106])
        for row in rows:
            self.assertEqual(row["first_hit"], row["direct"])
            self.assertEqual(row["consecutive_sup"], 0)
            self.assertEqual(row["paired_cost"], 0)

    def test_absolute_integral_splits_at_zero(self):
        # Signed difference 1 -> -2 on a band of width one.
        row = final([[0, 0], [2, 0], [2, 2], [1, -1]])
        self.assertEqual(row["paired"], -F(1, 2))
        self.assertEqual(row["paired_cost"], F(5, 6))
        self.assertEqual(row["consecutive_sup"], 2)
        self.assertFalse(row["consecutive_bound_ok"])

    def test_threshold_and_plateau_limits(self):
        for delta, unit, ok in ((1, True, True), ("1.5", False, True),
                                ("1.50000000001", False, False)):
            data = {"knots": [[0, 0], [2, 0], [2, delta], [1, delta]],
                    "prefixes": [2, 3]}
            result = check(data)
            before, after = result["prefixes"]
            self.assertEqual(before["consecutive_sup"], 0)
            self.assertEqual(after["consecutive_sup"], F(delta))
            self.assertEqual(after["unit_bound_ok"], unit)
            self.assertEqual(after["consecutive_bound_ok"], ok)
            self.assertEqual(result["status"], "certified" if unit else "inconclusive")
            self.assertEqual(after["paired_cost"], F(delta))

    def test_simple_arc_approaches_the_unit_bound(self):
        # Out on one ray, almost all the way around, then in on the other.
        for sign in (-1, 1):
            gap = sign * (1 - F(1, 10**12))
            result = check({"knots": [[0, 0], [2, 0], [2, gap], [1, gap]]})
            self.assertEqual(result["status"], "certified")
            row, = result["prefixes"]
            self.assertEqual(row["pair_mass"], 1)
            self.assertEqual(row["consecutive_sup"], abs(gap))
            self.assertEqual(row["paired_cost"], abs(gap))
            self.assertEqual(row["first_hit"], 0)
            self.assertEqual(row["direct"], -gap)

    def test_unpaired_neighbor_can_break_bound(self):
        # On (1,2) the paired crossings agree identically. The first and
        # second visits still differ by nearly two near the upper endpoint.
        row = final([[0, 0], [2, 0], [2, 2], [1, 0], [2, 2]])
        self.assertEqual(row["paired_cost"], 0)
        self.assertEqual(row["consecutive_sup"], 2)
        self.assertEqual(row["supremum_witness"]["segments"], (0, 2))
        self.assertEqual(row["supremum_witness"]["limiting_level"], 2)
        self.assertFalse(row["consecutive_bound_ok"])

    def test_multiple_pairs_both_parities(self):
        knots = [[0, 0], [2, 0]]
        for k in range(1, 5):
            knots.extend([[knots[-1][0], F(k, 5)], [2-k%2, F(k, 5)]])
        even, odd = check({"knots": knots, "prefixes": [7, 9]})["prefixes"]
        self.assertEqual(even["paired"], -F(2, 5))
        self.assertEqual(odd["paired"], F(2, 5))
        for row in (even, odd):
            self.assertEqual(row["pair_mass"], 2)
            self.assertEqual(row["paired_cost"], F(2, 5))
            self.assertEqual(row["consecutive_sup"], F(1, 5))

    def test_all_short_profiles(self):
        for radii in product((1, 2, 3), repeat=5):
            xs = (0, *radii)
            knots = [[r, F(k, 10)] for k, r in enumerate(xs)]
            row = final(knots)
            variation = sum(abs(x-y) for x, y in zip(xs, xs[1:]))
            expected = sum(F(2*k+1, 20)*(y-x)
                           for k, (x, y) in enumerate(zip(xs, xs[1:])))
            self.assertEqual(row["signed_coarea"], expected)
            self.assertEqual(row["paired"]+row["first_hit"], expected)
            self.assertEqual(2*row["pair_mass"], variation-xs[-1])
            self.assertLessEqual(abs(row["paired"]), row["paired_cost"])
            self.assertLessEqual(row["paired_cost"], row["pair_mass"]/2)

    def test_invalid_inputs(self):
        for times in ([], 1, [True], [-1], [4]):
            with self.assertRaises(ValueError):
                check(dict(example(), prefixes=times))
        for knots in (None, [], [[0, 0]], [[1, 0], [2, 0]], [[0, 0], [0, 1]]):
            with self.assertRaises(ValueError):
                check({"knots": knots})


if __name__ == "__main__":
    unittest.main()
