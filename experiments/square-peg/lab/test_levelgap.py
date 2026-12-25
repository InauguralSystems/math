"""Proof draft A119 / L142. Check gap transport without a marked point."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from levelgap import _annulus, _clip, _describe, check, Irregular


DEMO = json.loads((Path(__file__).parent/"examples"/"levelgap.json").read_text())


class LevelGapTests(unittest.TestCase):
    def test_change_of_sheet(self):
        out = check(DEMO, True)
        self.assertTrue(out["regular"] and out["comparison"])
        self.assertEqual((out["count"], out["total"]), (5, 1))
        self.assertEqual([(v["labels"], v["inner"], v["outer"], v["squares"]) for v in out["degrees"]],
                         [((-1, 0, 0), 1, 1, 0), ((0, -1, 0), 0, -1, 1), ((0, 0, 0), -2, -2, 0)])
        self.assertEqual([(s["order"], s["sign"]) for s in out["hits"]],
                         [("RXYH", -1), ("RHXY", 1), ("RYXH", -1), ("RXYH", 1), ("RXYH", 1)])
        for hit in out["hits"]:
            r, x, y, h = hit["times"]
            self.assertEqual((x-r) % 1, F(13, 29))
            self.assertEqual(len(set(hit["times"])), 4)
            a, b, c, d = map(lambda p: complex(*p), hit["corners"])
            self.assertAlmostEqual(c-b, 1j*(b-a))
            self.assertAlmostEqual(d-a, c-b)
        special, = [s for s in out["hits"] if s["labels"] == (0, -1, 0)]
        self.assertEqual((special["level"], special["order"]), (F(158500, 519767), "RHXY"))
        other = out["hits"][2]["defects"]
        self.assertEqual(other[2:]+other[:2], special["defects"])
        self.assertEqual(special["defects"], [(-1, 0), (0, 0), (0, 0), (0, 0)])

    def test_both_sides_of_quarter(self):
        for q, count, total in [("7/29", 1, -1), ("1/4", 1, 1), ("9/29", 2, -2), ("23/29", 1, -1)]:
            r = check(dict(DEMO, gap=q))
            self.assertEqual((r["count"], r["total"]), (count, total))

    def test_join_and_rotation(self):
        changed = dict(DEMO)
        for k in ("inner", "outer"):
            p = DEMO[k]
            changed[k] = [[1-F(y)/3, F(x)/3] for x, y in p[5:]+p[:5]]
        self.assertEqual(check(changed), check(DEMO))

    def test_boundary_and_singular(self):
        self.assertEqual(_clip([(0, 0), (0, 1)], lambda z: -z[1]), [(0, 0)])
        for t, det in [(F(1, 2), 2), (F(1, 3), 0)]:
            with self.assertRaises(Irregular):
                _describe([], (), [t]*4, F(1, 2), det)
        r = check(dict(DEMO, gap="1/2"))
        self.assertFalse(r["regular"])
        self.assertNotIn("total", r)

    def test_validation(self):
        p = DEMO["inner"]
        u = DEMO["outer"]
        for kwargs in (dict(gap=True), dict(gap=1), dict(outer=p), dict(inner=u[::-1]),
                       dict(inner=p[:-1]), dict(outer=u[2:]+u[:2])):
            with self.assertRaises(ValueError):
                check(dict(DEMO, **kwargs))
        with self.assertRaisesRegex(ValueError, "strictly enclose"):
            _annulus(dict(inner=u, outer=p))


if __name__ == "__main__":
    unittest.main()
