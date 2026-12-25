"""Proof draft A46 / L69. Exact controls for spiral side and area bounds."""
from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction as F
from io import StringIO
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from lacunary import check, compare, main


EXAMPLE = Path(__file__).parent / "examples/lacunary.json"


def sample():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


class LacunaryTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(sample()["status"], "Proof draft")
        out = check(sample())
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["failed"], [])
        self.assertTrue(out["square_free_with_exterior_ray"])
        self.assertTrue(out["M_ge_10_and_k_ge_1"])
        self.assertEqual(out["initial_excess_upper"], F(1, 61))
        self.assertEqual(out["log_decay_lower"], 10)
        self.assertEqual(out["half_turn_growth_lower"], F(17, 2))
        self.assertEqual(out["half_turn_ratio_upper"], F(2, 4357))
        sides = out["side_comparison"]
        self.assertLess(sides["PQ_over_d_P_upper"], F(1, 10000))
        self.assertGreater(sides["PR_over_d_P_lower"], F(9999, 10000))
        blocks = out["blocks"]
        self.assertEqual([b["turns"] for b in blocks], [12, 8192, 3*10**60])
        self.assertEqual(blocks[0]["area_over_pi_bounds"], [12, F(1071697, 89304)])
        self.assertEqual(blocks[1]["diameter_upper"], F(31, 976))
        self.assertEqual(blocks[2]["area_over_pi_bounds"][0], 3)
        self.assertGreater(blocks[2]["area_over_pi_bounds"][1], 3)
        self.assertEqual(check({"blocks": sample()["blocks"]}), out)

    def test_strict_boundary(self):
        # z=1/4. At rate 2/3 the two comparison constants coincide.
        for sign in (-1, 0, 1):
            rate = F(2, 3)+F(sign, 10**200)
            result = compare(1, rate, "1/8")
            self.assertEqual(result["strict"], sign > 0)
            self.assertEqual(result["PR_over_d_P_lower"], F(3, 4))
            self.assertEqual(result["margin"], F(1, 2)-1/(3*rate))
        for drop in ["1/2", 1]:
            result = compare(1, 10, drop)
            self.assertFalse(result["strict"])
            self.assertIsNone(result["margin"])

    def test_general_parameters(self):
        out = check(sample() | {"M": "7/2", "k": "3/4"})
        self.assertFalse(out["M_ge_10_and_k_ge_1"])
        self.assertTrue(out["square_free_with_exterior_ray"])
        self.assertEqual(out["log_decay_lower"], F(21, 8))
        self.assertEqual(out["half_turn_growth_lower"], F(185, 32))

    def test_insufficient_growth_or_comparison(self):
        out = check(sample() | {"k": "1/10"})
        self.assertEqual(out["failed"], ["half_turn_growth"])
        self.assertIsNone(out["half_turn_ratio_upper"])
        self.assertIsNone(out["side_comparison"])
        self.assertFalse(out["square_free_with_exterior_ray"])
        out = check(sample() | {"M": "1/10"})
        self.assertEqual(out["failed"], ["side_comparison"])
        self.assertFalse(out["square_free_with_exterior_ray"])

    def test_stronger_decay_improves_both_bounds(self):
        baseline = check(sample())
        for change in [{"k": 2}, {"M": 11}, {"k": "5/4", "M": 25}]:
            out = check(sample() | change)
            self.assertGreater(out["side_comparison"]["margin"],
                               baseline["side_comparison"]["margin"])
            for b, c in zip(out["blocks"], baseline["blocks"]):
                self.assertLess(b["area_over_pi_bounds"][1], c["area_over_pi_bounds"][1])
                self.assertEqual(b["area_over_pi_bounds"][0], c["area_over_pi_bounds"][0])

    def test_target_does_not_control_square_exclusion(self):
        choice = {"scale": "2/3", "target_over_pi": "4/3"}
        for turns in (2, 3, 4):
            out = check({"blocks": [choice | {"turns": turns}]})
            self.assertEqual(out["failed"], ["area_target"] if turns == 2 else [])
            self.assertTrue(out["square_free_with_exterior_ray"])
            self.assertEqual(out["blocks"][0]["sufficient_turns"], 3)
        choice["target_over_pi"] = F(4, 3)+F(1, 10**50)
        self.assertEqual(check({"blocks": [choice]})["blocks"][0]["turns"], 4)

    def test_scaling_and_uniform_error(self):
        blocks = [{"turns": 1}, {"turns": 1, "scale": "2/7"}, {"turns": 10**90}]
        a, b, c = check({"blocks": blocks})["blocks"]
        self.assertEqual(b["diameter_upper"], a["diameter_upper"]*F(2, 7))
        self.assertEqual(b["area_over_pi_bounds"], [x*F(4, 49) for x in a["area_over_pi_bounds"]])
        self.assertEqual(c["area_over_pi_bounds"][1]-10**90, a["area_over_pi_bounds"][1]-1)
        # When decay is very slow the constant-radius bound is better.
        out = check({"k": "1/1000", "blocks": blocks[:1]})
        self.assertEqual(out["blocks"][0]["area_over_pi_bounds"][1], F(62, 61)**2)

    def test_beyond_floating_point(self):
        out = check({"M": 10**80, "k": 10**10,
                     "blocks": [{"target_over_pi": 1, "scale": "1e-300"}]})
        self.assertTrue(out["square_free_with_exterior_ray"])
        self.assertGreater(out["half_turn_ratio_upper"], 0)
        self.assertLess(out["half_turn_ratio_upper"], F(1, 10**200))
        block = out["blocks"][0]
        self.assertEqual(block["turns"], 10**600)
        self.assertGreater(block["area_over_pi_bounds"][1], 1)
        self.assertLess(block["area_over_pi_bounds"][1]-1, F(1, 10**800))

    def test_invalid_inputs(self):
        bad = [None, [], {}, {"blocks": []}, {"blocks": [1]}, {"blocks": [{}]},
               {"M": 10, "k": 1, "turns": 10}, sample() | {"K": 1},
               sample() | {"status": None}, sample() | {"status": "certified"},
               {"blocks": [{"turns": 1, "extra": 2}]}]
        for key in ("M", "k"):
            bad.extend(sample() | {key: x} for x in (True, 0, -1, "1/0", [], None))
        for key in ("scale", "target_over_pi", "turns"):
            bad.extend({"blocks": [{"turns": 1, key: x}]} for x in (True, 0, -1, "1/0", [], None))
        bad.extend({"blocks": [{"turns": x}]} for x in (1.5, "2", F(3, 2)))
        for data in bad:
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_cli(self):
        def run(path, text=""):
            stdout, stderr = StringIO(), StringIO()
            with patch.object(sys, "argv", ["lacunary.py", path]), \
                 patch.object(sys, "stdin", StringIO(text)), \
                 redirect_stdout(stdout), redirect_stderr(stderr):
                try:
                    status = main()
                except SystemExit as exc:
                    status = exc.code
            return status, stdout.getvalue(), stderr.getvalue()

        code, text, errors = run(str(EXAMPLE))
        self.assertEqual((code, errors), (0, ""))
        self.assertEqual(json.loads(text)["initial_excess_upper"], "1/61")
        code, text, _ = run("-", '{"blocks":[{"scale":0.1,"turns":1}],"k":0.1}')
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(text)["blocks"][0]["area_over_pi_bounds"][0], "1/100")
        for line in ("not JSON", '{"blocks":[{"turns":false}]}'):
            code, text, errors = run("-", line)
            self.assertEqual((code, text), (2, ""))
            self.assertNotIn("Traceback", errors)


if __name__ == "__main__":
    unittest.main()
