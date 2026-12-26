"""Proof draft (L74). Exact local envelope controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from envelope import check, mean_abs, narrowest


def example():
    return json.loads((Path(__file__).parent / "examples/envelope.json").read_text())


def profile(rows):
    return {"kappa": "1/4", "lambda": "1/2",
            "samples": [[128+x, (128+x)/4, 0, y] for x, y in rows]}


class EnvelopeTests(unittest.TestCase):
    def test_example(self):
        out = check(example())
        self.assertEqual(out["status"], "square_forced")
        self.assertEqual(out["violations"], ["plateau"])
        self.assertEqual(out["minimum_turn_width"], F(3, 14336))
        self.assertEqual(out["middle_half_width"], F(1, 512))
        self.assertGreater(min(out["squared_margins"].values()), 0)
        self.assertEqual(out["tail_spans"], [0, 0])
        self.assertEqual(out["core_mean_abs_deviation"], F(7, 2))
        self.assertEqual(out["strict_net_bound"], F(25, 4))
        self.assertEqual(out["uniform_strict_net_bound"], F(18185, 4))
        self.assertEqual(out["core_mean_bound"], F(20711, 4))

    def test_threshold(self):
        for change in (0, -F(1, 10**50)):
            data = example()
            for row in data["samples"][2:]:
                row[-1] = -F(25, 4)-change
            expected = "square_forced" if not change else "inconclusive"
            self.assertEqual(check(data)["status"], expected)

    def test_narrowest(self):
        p = [(F(0), F(0)), (F(1), F(1)), (F(2), F(3)), (F(3), F(3))]
        self.assertEqual(narrowest(p), (F(3, 4), F(11, 8)))
        self.assertIsNone(narrowest(p[:2]))
        self.assertEqual(narrowest(p[:2]+[(F(2), F(-1))]), (F(3, 4), F(11, 8)))

    def test_short_peripheral(self):
        out = check(profile([(-.5, 0), (.5, 1)]))
        self.assertEqual(out["case"], "short")
        self.assertIsNone(out["exceptional_radius"])
        out = check(profile([(-.5, 0), (-.375, 3), (.5, 3)]))
        self.assertEqual(out["case"], "peripheral")
        self.assertEqual(out["core_mean_abs_deviation"], 0)
        self.assertEqual(out["status"], "inconclusive")

    def test_spike_and_cancellation(self):
        out = check(profile([(-.5, 0), (-F(1, 2048), 0), (0, 7),
                             (F(1, 2048), 0), (.5, 0)]))
        self.assertEqual(out["case"], "central")
        self.assertEqual(out["absolute_net"], 0)
        self.assertEqual(out["status"], "inconclusive")
        self.assertEqual(out["core_mean_abs_deviation"], F(7, 512))
        self.assertEqual(mean_abs([(F(0), F(-1)), (F(3), F(2))], F(0)), F(5, 6))

    def test_large_tail_at_zero_net(self):
        out = check(profile([(-.5, 0), (-.125, 0), (0, 100000), (.125, 0), (.5, 0)]))
        self.assertEqual(out["case"], "central")
        self.assertEqual(out["absolute_net"], 0)
        self.assertIn("tail", out["violations"])
        self.assertIn("mean", out["violations"])
        self.assertEqual(out["status"], "square_forced")

    def test_nearly_tangent(self):
        out = check(example() | {"lambda": 1-F(1, 2**100)})
        self.assertEqual(out["middle_half_width"], F(1, 2**108))
        self.assertGreater(min(out["squared_margins"].values()), 0)
        self.assertEqual(out["tail_bound"], F(3, 2)*(1+84*108))

    def test_slopes_and_errors(self):
        data = profile([(-.5, 0), (0, 1), (.5, 0)])
        data["samples"][1][2] = F(1, 8)
        self.assertEqual(check(data)["case"], "short")
        data["samples"][2][1] = data["samples"][0][1]
        for bad in [data, None, {}, {"samples": []},
                    example() | {"lambda": 1}, example() | {"kappa": False},
                    example() | {"kappa": "1/3"}, profile([(-1, 0), (1, 0)]),
                    profile([(0, 0), (0, 1)])]:
            with self.assertRaises(ValueError):
                check(bad)
