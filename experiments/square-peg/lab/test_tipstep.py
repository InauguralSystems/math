"""Exact L202 controls, including a singleton and an obstruction in a smaller copy."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from tipstep import _interval, check


class TipStepTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"tipstep.json").read_text())

    def test_supported_and_unsupported(self):
        answer = check(self.data)
        self.assertEqual(answer["ratio"], F(1, 2))
        self.assertEqual([row["passes"] for row in answer["rows"]], [True, False, False])
        self.assertEqual(answer["rows"][0]["m"], [F(1, 3), 2])
        self.assertEqual(answer["rows"][0]["n"], [F(1, 3)]*2)

    def test_next_copy_matters(self):
        self.data["banks"][4][2] = 4
        self.assertFalse(check(self.data)["rows"][0]["passes"])
        self.data["repeat"] = False
        self.assertTrue(check(self.data)["rows"][0]["passes"])

    def test_seam(self):
        self.data["banks"][1][1] = "1/7"
        with self.assertRaisesRegex(ValueError, "matching"):
            check(self.data)

    def test_small_cuts(self):
        self.data["cuts"] = [["1/4", "1/2"]]
        with self.assertRaisesRegex(ValueError, "range"):
            check(self.data)

    def test_parallel(self):
        self.assertIsNone(_interval([(F(0), F(-1))]))
        self.assertEqual(_interval([(F(0), F(0))]), [None, None])

    def test_reflect_and_reverse(self):
        rows = check(self.data)["rows"]
        self.data["banks"] = [[x, str(-F(b)), str(-F(f))] for x, f, b in self.data["banks"]]
        self.data["cuts"] = [p[::-1] for p in self.data["cuts"]]
        flipped = check(self.data)["rows"]
        for old, new in zip(rows, flipped):
            for key, other in [("m", "n"), ("n", "m")]:
                expected = old[key] and [-z if z is not None else None for z in old[key][::-1]]
                self.assertEqual(new[other], expected)
