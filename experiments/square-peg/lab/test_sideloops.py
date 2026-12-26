"""Proof draft A128 / L151. Edge tracing, switches and the two windings."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from sideloops import check, _angle, _between, _cmp, _vector
from sight import _Root


DEMO = json.loads((Path(__file__).parent/"examples"/"sideloops.json").read_text())


class SideLoopTests(unittest.TestCase):
    def test_signed_turns(self):
        r = check(DEMO, True, True)
        self.assertTrue(r["comparison"] and r["regular"])
        self.assertEqual(r["catalog"], dict(larger=12, parity=0))
        inside, = r["interior"]["loops"]
        outside, = r["exterior"]["loops"]
        self.assertEqual(inside["by_bad_ends"], [0, 2, 0])
        self.assertEqual((inside["mixed"], inside["bad_diagonal"]), (0, 1))
        for row, h, angle, lap, n in [(inside, 0, 1, -2, 10), (outside, 2, 1, 0, 14)]:
            self.assertEqual((row["position"], row["heading"]), (1, h))
            self.assertEqual((row["angle"], row["lap"], row["changes"]), (angle, lap, n))
            self.assertEqual(angle+lap, h-1)
        arcs = [abs(k) for row in (inside, outside) for k in row["steps"]]
        self.assertEqual(sorted(arcs), list(range(1, len(arcs)+1)))
        for u in r["labels"]:
            self.assertEqual(u["first"]+u["second"], u["diagonal"]+u["reverse"])

    def test_changes_at_two_sizes(self):
        for s, parity in [(10, 1), (45, 1), (50, 0), (70, 1)]:
            r = check(dict(DEMO, length=s), True)
            self.assertTrue(r["comparison"])
            self.assertEqual(r["larger_parity"], parity)
            for side in ("interior", "exterior"):
                self.assertEqual(r[side]["position_parity"], 1)
                self.assertEqual(r[side]["heading_parity"], parity)
                self.assertEqual(r["sector"][side]["total_parity"], parity)

    def test_multiple_components(self):
        data = dict(DEMO, polygon=[[481, 542], [422, 174], [577, 933],
                                   [240, 439], [338, -6], [363, 124]], length=64)
        r = check(data, True)
        self.assertTrue(r["comparison"])
        for side in ("interior", "exterior"):
            self.assertEqual(sorted((v["position"], v["heading"]) for v in r[side]["loops"]),
                             [(0, 0), (1, 1)])

    def test_parallel_and_similarity(self):
        data = dict(polygon=[[0, 0], [10, 0], [13, 11], [3, 11]], length=2, observer=[6, 5])
        self.assertTrue(check(data, True)["comparison"])

        def move(p):
            return [F(-3*p[1], 7)+1, F(3*p[0], 7)-4]

        other = dict(polygon=list(map(move, DEMO["polygon"])), observer=move(DEMO["observer"]),
                     length=F(180, 7))
        a, b = check(DEMO), check(other)
        for side in ("interior", "exterior"):
            self.assertEqual(a[side], b[side])

    def test_inconclusive(self):
        square = dict(polygon=[[0, 0], [8, 0], [8, 8], [0, 8]], length=3, observer=[4, 4])
        self.assertFalse(check(square)["regular"])
        for change in (dict(observer=[0, 0]), dict(length=90), dict(length=False),
                       dict(polygon=DEMO["polygon"][::-1])):
            with self.assertRaises(ValueError):
                check(dict(DEMO, **change))

    def test_separate_radicals(self):
        a = _Root(F(1), F(-1, 2), 2)
        b = _Root(F(1), F(-1, 4), 8)
        c = _Root(F(-1), F(1), 3)
        self.assertEqual(_cmp(a, b), 0)
        self.assertEqual(_cmp(a, c), -1)
        self.assertEqual(_cmp(c, b), 1)
        self.assertTrue(a < _between(a, c) < c)
        for j in range(32):
            t = F(j, 8)
            self.assertEqual(_angle(_vector(t, F(60)), F(60)), t)


if __name__ == "__main__":
    unittest.main()
