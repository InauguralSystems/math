"""Proof draft A117 / L140. Verify gap, signs and lift changes."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from phasevolume import check

DEMO = json.loads((Path(__file__).parent/"examples"/"phasevolume.json").read_text())


class PhaseVolumeTests(unittest.TestCase):
    def test_both_faces(self):
        r = check(DEMO, True)
        self.assertTrue(r["regular"] and r["comparison"])
        self.assertEqual(r["counts"], dict(Y=9, H=7))
        self.assertEqual((r["principal"], r["remaining"], r["total"]), (-2, 1, -1))
        self.assertEqual([(v["labels"], v["Y"], v["H"]) for v in r["degrees"]],
                         [((-1, 0, 0), 1, 1), ((0, -1, 0), 0, 0), ((0, 0, 0), -2, -2)])
        for face in ("Y", "H"):
            for row in r["hits"][face]:
                ky, kh = row["depths"]
                n, j, c = row["labels"]
                self.assertEqual(ky if face == "Y" else kh, sum(row["endpoint_turns"]))
                self.assertEqual(row["phase"], n+F(13, 29))
                self.assertEqual(row["phase"]+j-c, F(13, 29)-kh)
                self.assertEqual(row["sign"], row["entry"]*(1 if face == "Y" else -1))

    def test_gap_controls(self):
        for gap, principal, other in [("1/4", 0, 0), ("9/29", 0, -1), ("23/29", 1, -4)]:
            r = check(dict(DEMO, gap=gap))
            self.assertTrue(r["comparison"])
            self.assertEqual((r["principal"], r["remaining"]), (principal, other))

    def test_pentagon(self):
        p = [[0, 0], [8, 1], [8, 7], [5, 3], [0, 6]]
        r = check(dict(polygon=p, gap="1/2"))
        self.assertEqual(r["counts"], dict(Y=3, H=1))
        self.assertEqual((r["principal"], r["remaining"]), (1, 0))

    def test_symmetries(self):
        p = DEMO["polygon"]
        moved = [[F(3*y, 5), 7-F(3*x, 5)] for x, y in p]
        for poly in (p[3:]+p[:3], moved):
            self.assertEqual(check(dict(DEMO, polygon=poly)), check(DEMO))

    def test_exclusions(self):
        for gap in (0, True, "-1/2", "4/3", 1):
            with self.assertRaises(ValueError):
                check(dict(DEMO, gap=gap))
        with self.assertRaises(ValueError):
            check(dict(DEMO, polygon=DEMO["polygon"][::-1]))
        r = check(dict(DEMO, gap="1/2"))
        self.assertFalse(r["regular"])
        self.assertIn("reason", r)
        self.assertNotIn("total", r)
