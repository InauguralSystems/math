"""Replay the L282 chord certificates and check whole-interval rejection."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from chordcylinder import check


BOX = dict(polygon=[[0, 0], [1, 0], [1, 1], [0, 1]],
           s="1/2", pairs=[[0, 1], [3, 2]], t=["1/3", "1/2"])


class ChordCylinderTests(unittest.TestCase):
    def test_square_irrational_root(self):
        report = check(BOX)
        self.assertEqual(report["status"], "certified")
        self.assertEqual(report["clock_signs"], (1, -1))
        self.assertEqual(report["height_difference"], (F(3, 50), -F(3, 50)))
        # The root is sqrt(2)-1, the other side is sqrt(2)-1/2.
        left, right = report["root_t"]
        self.assertTrue((1+left)**2 < 2 < (1+right)**2)
        self.assertLessEqual(right-left, F(1, 6*2**12))
        lo, hi = report["companion_squared"]
        self.assertTrue(0 < lo < hi < 1)
        self.assertTrue((F(9, 4)-hi)**2 <= 2 <= (F(9, 4)-lo)**2)
        coarse = check(dict(BOX, steps=0))
        a, b = coarse["companion_squared"]
        self.assertTrue(a <= lo < hi <= b)

    def test_exact_midpoint_and_cli(self):
        # At t=1/2 the starts are (4/5,0) and (0,3/5).
        data = dict(BOX, xy=[[0, 0], [1.1, 0], ["11/10", 1], [0, 1], [0, 0]],
                    t=["2/5", "3/5"])
        del data["polygon"]
        command = [sys.executable, "-B", str(Path(__file__).with_name("chordcylinder.py")), "-"]
        output = subprocess.run(command, input=json.dumps(data), text=True,
                                capture_output=True, check=True)
        result = json.loads(output.stdout)
        self.assertEqual(result["root_t"], ["1/2", "1/2"])
        self.assertEqual(result["companion_squared"], ["1", "1"])
        self.assertEqual(check(dict(data, t=["2/5", "1/2"]))["status"], "inconclusive")

    def test_wrapping_reversal_and_rational_rescaling(self):
        p = BOX["polygon"]
        baseline = check(BOX)
        wrapped = check(dict(BOX, polygon=p[1:]+p[:1], pairs=[[3, 0], [2, 1]]))
        reverse = check(dict(BOX, polygon=p[::-1], pairs=[[2, 1], [3, 0]]))
        self.assertEqual(wrapped["clock_signs"], (1, -1))
        self.assertEqual(reverse["clock_signs"], (-1, 1))
        for key in ("height_difference", "root_t", "companion_squared"):
            self.assertEqual(wrapped[key], baseline[key])
            self.assertEqual(reverse[key], baseline[key])
        scale = F(1, 10**40)
        shifted = [[1+scale*x, -3+scale*y] for x, y in p]
        small = check(dict(BOX, polygon=shifted, s=scale/2))
        self.assertEqual(small["root_t"], baseline["root_t"])
        self.assertEqual(small["companion_squared"],
                         tuple(z*scale**2 for z in baseline["companion_squared"]))

    def test_oblique_edges_across_zero(self):
        # Rotate the 11/10 by 1 example by -(arg(3+4i)).
        p = [[0, 0], ["33/50", "-22/25"], ["73/50", "-7/25"], ["4/5", "3/5"]]
        result = check(dict(BOX, polygon=p, t=["-1/32", "1/32"]))
        self.assertEqual(result["root_t"], (0, 0))
        self.assertEqual(result["companion_squared"], (1, 1))

    def test_interior_failures(self):
        # cos(theta)+sin(theta) goes from 7/5 to sqrt(2) and back.
        # On the triangle the first start is at x=141/200-s*(cos+sin).
        triangle = [[0, 0], ["141/200", 0], [0, "141/200"]]
        result = check(dict(BOX, polygon=triangle, pairs=[[0, 1], [2, 1]]))
        self.assertEqual(result["reason"], "chord endpoint leaves its edge")
        # On this cut corner the forward gap crosses 5/2 exactly when
        # s*(cos+sin)=31/20, despite both endpoint gaps lying below 5/2.
        cut = [[0, 0], ["9/10", 0], [1, "1/10"], [1, 1], [0, 1]]
        result = check(dict(BOX, polygon=cut, pairs=[[0, 2], [4, 3]], s="11/10"))
        self.assertEqual(result["reason"], "half-lap tie")

    def test_inconclusive(self):
        for patch, reason in (
                (dict(pairs=[[0, 2], [3, 2]]), "parallel edges"),
                (dict(pairs=[[0, 1], [0, 1]]), "same clock sign"),
                (dict(t=["1/4", "1/3"]), "no strict sign change")):
            with self.subTest(patch=patch):
                result = check(dict(BOX, **patch))
                self.assertEqual(result["status"], "inconclusive")
                self.assertEqual(result["reason"], reason)

    def test_invalid(self):
        for patch in (dict(s=0), dict(s=True), dict(s="1/0"), dict(t=[1, 0]),
                      dict(t=[0, 0]), dict(t=[0]), dict(steps=-1), dict(steps=True),
                      dict(pairs=[[1, 2]]), dict(pairs=[[1, True], [3, 1]]),
                      dict(pairs=[[0, 1], [3, 4]]),
                      dict(polygon=[[0, 0], [1, 1], [1, 0], [0, 1]])):
            with self.subTest(patch=patch), self.assertRaises(ValueError):
                check(dict(BOX, **patch))


if __name__ == "__main__":
    unittest.main()
