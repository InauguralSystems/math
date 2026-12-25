"""A20 / L43. Status: Proof draft. Exact controls for the variation estimate."""
from fractions import Fraction as F
from itertools import pairwise, product
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from variation import check, max_squared_variation


HERE = Path(__file__).resolve().parent
EXAMPLE = HERE / "examples" / "variation.json"
CMD = [sys.executable, "-B", str(HERE / "variation.py")]


def brute_force(values):
    def score(flags):
        ids = [0] + [i for i, keep in enumerate(flags, 1) if keep] + [len(values)-1]
        return sum((values[j]-values[i])**2 for i, j in pairwise(ids))
    return max(score(bits) for bits in product([False, True], repeat=len(values)-2))


class VariationTests(unittest.TestCase):
    def report(self, arc, **options):
        result = check(dict(arc=arc, **options))
        self.assertTrue(result["verified"], result)
        self.assertTrue(all(result["checks"].values()))
        self.assertLessEqual(abs(result["error"]), result["absolute_area_sum"])
        self.assertLessEqual(result["absolute_area_sum"], result["box_area_sum"])
        self.assertLessEqual(result["box_area_sum"]**2, result["proof_bound_squared"])
        return result

    def test_example_cli(self):
        output = json.loads(subprocess.check_output(CMD + [str(EXAMPLE)], text=True))
        self.assertEqual(output["test"], "A20")
        self.assertTrue(output["verified"])
        self.assertEqual(output["variation_x"], {"squared": "81", "partition": ["0", "8"]})
        self.assertEqual(output["variation_y"]["squared"], "38")
        self.assertEqual(output["proof_bound_squared"], "3078")
        pieces = output["excursions"]
        self.assertEqual([e["interval"] for e in pieces],
                         [["0", "5/3"], ["5/3", "3"], ["4", "6"], ["6", "8"]])
        self.assertEqual([e["signed_area"] for e in pieces], ["-7/3", "5/6", "-1", "-3"])
        self.assertEqual(pieces[0]["end"], ["7/3", "0"])
        self.assertEqual(output["error"], "11/2")
        self.assertEqual(output["absolute_area_sum"], "43/6")
        self.assertEqual(output["box_area_sum"], "43/3")

    def test_dynamic_program_against_all_partitions(self):
        for values in product([-2, 0, 1], repeat=5):
            score, ids = max_squared_variation(values)
            self.assertEqual(score, brute_force(values))
            self.assertEqual(ids, sorted(set(ids)))
            self.assertEqual((ids[0], ids[-1]), (0, 4))
            self.assertEqual(score, sum((values[j]-values[i])**2 for i, j in pairwise(ids)))

    def test_refining_can_decrease_score(self):
        values = [0, 4, 3, 8]
        score, ids = max_squared_variation(values)
        self.assertEqual(ids, [0, 3])
        self.assertEqual(score, 64)
        self.assertGreater(score, sum((b-a)**2 for a, b in pairwise(values)))

    def test_contact_beyond_return_segment(self):
        arc = [[0, 0], [5, 1], [6, 0], [5, -1], [4, 0]]
        report = self.report(arc)
        self.assertEqual(report["excursions"][0]["end"], (6, 0))
        self.assertEqual(report["variation_x"]["squared"], 40)
        self.assertEqual([e["signed_area"] for e in report["excursions"]], [-3, -1])

    def test_rational_subinterval_oblique_chord(self):
        arc = [[0, 0], [2, 3], [4, -1], [6, 2]]
        r = self.report(arc, interval=["1/2", "8/3"])
        self.assertEqual(r["variation_x"]["squared"], F(169, 9))
        self.assertEqual(r["variation_y"]["squared"], F(89, 4))
        self.assertEqual(r["excursions"][0]["end"], (F(20, 7), F(9, 7)))
        self.assertEqual(r["path_integral"], F(17, 4))
        self.assertEqual(r["chord_integral"], F(65, 12))
        self.assertEqual(r["error"], F(-7, 6))
        self.assertEqual(self.report(arc, interval=["1/4", "3/4"])["excursions"], [])

    def test_vertical_chord_and_cancellation(self):
        arc = [[0, 0], [2, 1], [-2, 3], [0, 4]]
        r = self.report(arc)
        self.assertEqual(r["signed_area_sum"], 0)
        self.assertEqual(r["absolute_area_sum"], 4)
        self.assertEqual(r["chord_integral"], 0)

    def test_straight_line_and_zero_variation(self):
        for arc in ([[1, 1], [1, 3], [1, 6]], [[0, 3], [5, 3]]):
            report = self.report(arc)
            self.assertEqual(report["excursions"], [])
            self.assertEqual(report["proof_bound_squared"], 0)
            self.assertEqual(report["error"], 0)

    def test_translation_and_reversal(self):
        arc = json.loads(EXAMPLE.read_text())["arc"]
        a = self.report(arc)
        b = self.report([[x-5, y+12] for x, y in arc[::-1]])
        self.assertEqual(a["error"], -b["error"])
        self.assertEqual(a["proof_bound_squared"], b["proof_bound_squared"])
        self.assertEqual(a["absolute_area_sum"], b["absolute_area_sum"])

    def test_overlapping_regions_of_spiral(self):
        arc = [[-3, -3], [3, -3], [3, 3], [-3, 3], [-3, -2],
               [2, -2], [2, 2], [-2, 2], [-2, -1], [1, -1], [1, 1]]
        r = self.report(arc)
        self.assertGreater(len(r["excursions"]), 2)
        self.assertGreater(r["absolute_area_sum"], 36)

    def test_corrupted_integral_fails_independent_check(self):
        with patch("variation.integral", return_value=F(0)):
            r = check({"arc": [[0, 0], [1, 1], [2, 0]]})
        self.assertFalse(r["checks"]["signed_identity"])
        self.assertFalse(r["verified"])

    def test_rejects_invalid_input(self):
        arc = [[0, 0], [1, 2], [2, 0]]
        for data in [
            None, {}, {"arc": []}, {"arc": arc + [[0, 0]]},
            {"arc": [[0, 0], [1, 1], [1, 1], [2, 3]]},
            {"arc": [[0, 0], [2, 0], [1, 0]]},
            {"arc": [[0, 0], [3, 3], [0, 3], [3, 0]]},
            {"arc": [[0, 0], [0, 2], [1, 2], [0, 1], [2, 0]]},
            {"arc": [[0, 0], ["1/0", 1]]}, {"arc": [[0, 0], [False, 1]]},
            {"arc": arc, "interval": [-1, 1]}, {"arc": arc, "interval": [1, 1]},
            {"arc": arc, "interval": [1, 3]}, {"arc": arc, "interval": [2, 1]},
            {"arc": arc, "p": 3, "q": "3/2"},
        ]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_exact_decimal_stdin_and_error_exit(self):
        raw = '{"arc":[[0,0],[1,1.000000000000000000001],[2,0]]}'
        proc = subprocess.run(CMD + ["-"], input=raw, capture_output=True, text=True, check=True)
        self.assertEqual(F(json.loads(proc.stdout)["error"]), 1 + F(1, 10**21))
        proc = subprocess.run(CMD + ["-"], input="{}", capture_output=True, text=True)
        self.assertEqual(proc.returncode, 2)
        self.assertIn("arc", proc.stderr)


if __name__ == "__main__":
    unittest.main()
