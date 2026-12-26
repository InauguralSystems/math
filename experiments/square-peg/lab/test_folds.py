"""Proof draft A40 (L63). Threshold tests and control searches on whole open arcs."""
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import subprocess
import sys
import unittest

from folds import cascade, check, slope
from search import search

BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "examples" / "folds.json"


def sample():
    return json.loads(SAMPLE.read_text(encoding="utf8"), parse_float=F)


def sharp(alpha, beta):
    L, delta = 100, F(1, 10000)
    s = (1-delta*L)/(beta-delta)
    return {"lower": [(L, -alpha*L), (0, 0)], "middle": [(0, 0), (s, beta*s), (L, 1)],
            "upper": [(L, 1), (0, 1)]}


def all_squares(arc):
    return search(dict(P=arc, Q=arc, T=arc))["squares"]


class FoldTests(unittest.TestCase):
    def test_reversals(self):
        data = sample()
        out = check(data, witness=True)
        self.assertEqual(out["proof"], "Proof draft")
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["side_squared_lower_bound"], 2)
        for end in ("left", "right"):
            self.assertEqual(out[end]["margin"], F(7, 16))
        self.assertEqual(out["witness"]["residual"], "0")
        for key in ("lower", "middle", "upper"):
            data[key].reverse()
        self.assertEqual(check(data, witness=True), out)

    def test_boundary_equality(self):
        out = check(sharp(F(1, 2), F(1, 3)), witness=True)
        self.assertEqual(out["left"]["margin"], 0)
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["witness"]["side_squared"], "5/4")
        self.assertEqual(out["witness"]["vertices"]["D"], ["0", "0"])

    def test_endpoint_sharpness_on_whole_arc(self):
        for alpha in (F(1, 4), F(1, 2), F(4, 5)):
            beta = (1-alpha)/(1+alpha)+F(1, 10**30)
            data = sharp(alpha, beta)
            out = check(data)
            self.assertEqual(out["status"], "inconclusive")
            self.assertLess(out["left"]["margin"], 0)
            self.assertEqual(out["right"]["beta"], F(1, 10000))
            arc = data["lower"]+data["middle"][1:]+data["upper"][1:]
            self.assertEqual(all_squares(arc), [])
            rotated = {name: [(100-x, -y) for x, y in data[key]]
                       for name, key in zip(("lower", "middle", "upper"), ("upper", "middle", "lower"))}
            self.assertEqual(check(rotated)["right"], out["left"])

    def test_local_gap_and_middle_change(self):
        data = dict(lower=[[0, 0], [40, 4]], middle=[[0, 0], [40, 5]],
                    upper=[[0, 1], [40, 5]])
        self.assertEqual(check(data)["status"], "inconclusive")
        out = check(dict(data, g="4/5", H=2), witness=True)
        self.assertEqual(out["outer_gap"], [F(4, 5), F(6, 5)])
        self.assertLess(out["lower_middle_min"], 0)
        self.assertLess(out["middle_upper_min"], 0)
        self.assertEqual(out["middle_change"], F(1, 4))
        self.assertEqual(out["status"], "certified")
        self.assertFalse(check(dict(data, g=1, H=2))["outer_ok"])

    def test_large_reversal_disables_all_three_alternatives(self):
        data = dict(lower=[[0, 0], [8, 0]], middle=[[0, 0], [3, -2], [5, 3], [8, 1]],
                    upper=[[0, 1], [8, 1]])
        out = check(data, witness=True)
        self.assertTrue(out["outer_ok"])
        self.assertFalse(out["local_ok"])
        self.assertEqual(out["status"], "inconclusive")

    def test_band_cuts_vertical_segments_and_tip_revisit(self):
        self.assertEqual(slope([(F(0), F(1)), (F(5), F(2))], F(2), F(4)), F(7, 10))
        self.assertIsNone(slope([(F(0), F(0)), (F(0), F(1))], F(0), F(1)))
        data = sample()
        data["lower"].insert(-1, [0, "-1/100"])
        out = check(data)
        self.assertIsNone(out["left"]["alpha"])
        self.assertEqual(out["status"], "inconclusive")

    def test_full_and_narrowing_crossings(self):
        for widths in ([1]*5, [F(1, i) for i in range(1, 6)]):
            arc = cascade(widths)
            self.assertEqual(len(arc), 10)
            self.assertEqual([abs(x-s) for (x, _), (s, _) in zip(arc[::2], arc[1::2])], widths)
            self.assertTrue(all(y < z for (_, y), (_, z) in pairwise(arc)))
            self.assertLess(arc[-1][1], F(1, 8))
            self.assertEqual(all_squares(arc), [])

    def test_invalid_inputs(self):
        for bad in (None, [], {}, dict(sample(), g=1), dict(sample(), H=1, g=2),
                    dict(sample(), lower=[[0, 1], [9, 1]]),
                    dict(sample(), upper=[[0, 1], [-1, 2], [8, 1]]),
                    dict(sample(), middle=[[0, 0], [8, True]])):
            with self.assertRaises(ValueError):
                check(bad)
        for widths, a in (([], 1), ([1, 2], "1/8"), ([1], 0), ([1], "1/3"),
                          ([1, "0.1", "0.3"], "1/4")):
            with self.assertRaises(ValueError):
                cascade(widths, a)

    def test_cli(self):
        cmd = [sys.executable, "-B", str(BASE / "folds.py")]
        out = subprocess.run(cmd+["--witness", str(SAMPLE)], capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(json.loads(out.stdout)["witness"]["residual"], "0")
        raw = json.dumps(sharp(F(1, 2), F(1, 2)), default=str)
        fail = subprocess.run(cmd+["-"], input=raw, capture_output=True, text=True)
        self.assertEqual(fail.returncode, 1)
        invalid = subprocess.run(cmd+["-"], input="{}", capture_output=True, text=True)
        self.assertEqual(invalid.returncode, 2)


if __name__ == "__main__":
    unittest.main()
