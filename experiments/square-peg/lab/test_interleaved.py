"""Proof draft A49 / L72. Exact bounds, simultaneous placements and controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from interleaved import check, constants, exp_lower

BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "examples" / "interleaved.json"


def run(*rows):
    return check({"modules": list(rows)})


def block(center, scale, turns=1):
    return dict(center=center, scale=scale, turns=turns)


class InterleavedTests(unittest.TestCase):
    def test_exp_series_and_constants(self):
        self.assertEqual(exp_lower(2, 4), 7)
        self.assertGreater(exp_lower(F("6.28"), 10), 500)
        self.assertLess(exp_lower(F("6.28"), 9), 500)
        self.assertGreater(exp_lower(F("1.9"), 4), 6)
        with self.assertRaises(ValueError):
            exp_lower(-1, 2)
        out = constants()
        self.assertTrue(all(out["checks"].values()))
        self.assertEqual(out["large_clock_gap_lower"], F(293, 700))
        self.assertEqual(out["terminal_L_k_power_bound"], F(3, 1176490000))

    def test_example(self):
        out = check(json.loads(SAMPLE.read_text(encoding="utf8")))
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["proof"], "Proof draft")
        self.assertTrue(out["square_free_with_straight_parts"])
        for n, row in enumerate(out["modules"], 1):
            self.assertEqual(row["turns"], n*10000*4**n)
            self.assertEqual(row["area_magnitude_over_pi_lower"], n)
            self.assertEqual(row["interior_area_magnitude_over_pi_lower"], n-2*row["scale"]**2)
        self.assertEqual(out["worst_pair"]["indices"], [2, 3])
        self.assertEqual(out["worst_pair"]["margin"], F(9293, 160000))

    def test_differentiable_placement(self):
        rows = [{"center": F(1, 2**n), "scale": F(1, 100*4**n), "target_over_pi": n}
                for n in range(1, 13)]
        out = run(*rows)
        self.assertTrue(out["separated"])
        self.assertEqual(out["modules"][-1]["turns"], 12*10000*16**12)

    def test_exact_placement_threshold(self):
        # r=101/100 and s=101/200, equality when distance is 3r+s.
        delta = F(707, 200)
        for eps, ok in [(0, False), (-F(1, 10**50), False), (F(1, 10**50), True)]:
            out = run(block(-3, 1), block(-3+delta+eps, "1/2"))
            self.assertEqual(out["separated"], ok)
            self.assertEqual(out["worst_pair"]["margin"], eps)
        self.assertFalse(run(block(0, 1), block(0, 1))["separated"])

    def test_single_block_and_noninteger_target(self):
        out = run(dict(center=0, scale="2/3", target_over_pi=1))
        self.assertIsNone(out["worst_pair"])
        row = out["modules"][0]
        self.assertEqual(row["sufficient_turns"], 3)
        self.assertEqual(row["area_magnitude_over_pi_lower"], F(4, 3))
        self.assertEqual(row["interior_area_magnitude_over_pi_lower"], F(4, 9))
        for N in (1, 2):
            row = run(block(0, 1, N))["modules"][0]
            self.assertIsNone(row["interior_area_magnitude_over_pi_lower"])

    def test_target_failure_independent_of_exclusion(self):
        item = dict(center=0, scale="1e-100", target_over_pi=3, turns=3*10**200-1)
        out = run(item)
        self.assertEqual(out["status"], "inconclusive")
        self.assertFalse(out["targets_met"])
        self.assertTrue(out["square_free_with_straight_parts"])
        del item["turns"]
        self.assertEqual(run(item)["modules"][0]["turns"], 3*10**200)

    def test_invalid_input(self):
        for bad in (None, {}, {"modules": []}, {"status": "done", "modules": [block(0, 1)]}):
            with self.assertRaises(ValueError):
                check(bad)
        for item in (None, [], {}, block(False, 1), block("1/0", 1), block(0, 0),
                     block(0, 1, True), block(0, 1, "3"), block(0, 1, 0),
                     dict(center=0, scale=1), dict(center=1, scale=1, target_over_pi=-1),
                     dict(block(0, 1), shift=3)):
            with self.assertRaises(ValueError):
                run(item)

    def test_cli(self):
        cmd = [sys.executable, "-B", str(BASE / "interleaved.py")]
        out = subprocess.run(cmd+[str(SAMPLE)], text=True, capture_output=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(json.loads(out.stdout)["lemma"], "L72")
        raw = json.dumps({"modules": [block(0, 1), block(1, 1)]})
        fail = subprocess.run(cmd+["-"], text=True, input=raw, capture_output=True)
        self.assertEqual(fail.returncode, 1)
        invalid = subprocess.run(cmd+["-"], text=True, input="{}", capture_output=True)
        self.assertEqual(invalid.returncode, 2)


if __name__ == "__main__":
    unittest.main()
