"""Proof draft A24. Arithmetic, scale changes and finite controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from thinspiral import check


ROOT = Path(__file__).resolve().parent
EXAMPLE = ROOT/"examples"/"thinspiral.json"


class BlockTests(unittest.TestCase):
    def test_example(self):
        result = check(json.loads(EXAMPLE.read_text()))
        self.assertEqual(result["status"], "passes")
        first, second, third = result["blocks"]
        self.assertEqual(first["area_over_pi"], F(22, 3))
        self.assertEqual(first["start"], [F(1, 2), F(1, 2048)])
        self.assertEqual(first["relative_drops"], [F(1, 65535), F(7, 262137)])
        self.assertEqual(first["end"], second["start"])
        self.assertEqual(second["end"], third["start"])
        self.assertEqual(third["turns"], 100*2**24)

    def test_extreme_cutoffs_and_quadratic_integration(self):
        out = check({"cutoffs": [F(1, 2**k) for k in [3, 21, 22, 400, 800]]})
        for row in out["blocks"]:
            a, b = row["start"]
            c, d = row["end"]
            turns = row["turns"]
            # Simpson's rule integrates the quadratic product exactly.
            mid = (a+c)*(b+d)/4
            self.assertEqual(row["area_over_pi"], turns*(a*b+4*mid+c*d)/6)
            self.assertGreaterEqual(c*d*turns, row["target"])
            self.assertLessEqual(max(row["relative_drops"]), F(1, 10000))
            self.assertTrue(row["A21_test"])

    def test_plateau_and_ceiling(self):
        out = check({"cutoffs": ["1/32", "1/32"], "targets": ["11/3"]})
        row = out["blocks"][0]
        self.assertEqual(row["turns"], 30038)
        self.assertEqual(row["weighted_turns"], F(30038, 4))
        self.assertTrue(row["meets_construction"])

    def test_supplied_turns(self):
        for turns, square, ok in [(2, False, False), (20002, True, False),
                                  (65536, True, True), (None, True, True)]:
            row = check({"cutoffs": ["1/64", "1/256"], "turns": [turns]})["blocks"][0]
            self.assertEqual(row["A21_test"], square)
            self.assertEqual(row["meets_construction"], ok)

    def test_bad_inputs(self):
        for data in [None, {"cutoffs": []}, {"cutoffs": [1, 0]},
                     {"cutoffs": ["1/8", "1/8"]}, {"cutoffs": ["1/64", "1/32"]},
                     {"cutoffs": ["1/8", 0]}, {"cutoffs": ["1/8", "1/16"], "targets": [0]},
                     {"cutoffs": ["1/8", "1/16"], "turns": [True]},
                     {"cutoffs": ["1/8", "1/16"], "turns": []}]:
            with self.assertRaises(ValueError):
                check(data)

    def test_cli(self):
        for data, code in [(EXAMPLE.read_text(), 0), ("{}", 2),
                           ('{"cutoffs":["1/8","1/16"],"turns":[2]}', 1)]:
            run = subprocess.run([sys.executable, "-B", str(ROOT/"thinspiral.py"), "-"],
                                 text=True, input=data, capture_output=True)
            self.assertEqual(run.returncode, code, run.stderr)
            if code != 2:
                self.assertEqual(json.loads(run.stdout)["proof"], "Proof draft")


if __name__ == "__main__":
    unittest.main()
