"""Proof draft A17. Boundary centers, geometric tails and unwrapped turns."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from tails import check, pieces


BOX = [[0, 0], [1, 0], [1, 1], [0, 1]]


def sample():
    return json.loads((Path(__file__).parent / "examples" / "tails.json").read_text(), parse_float=F)


class TailTests(unittest.TestCase):
    def test_corner(self):
        for i in range(4):
            for k in [1, 2, 50]:
                out = check(dict(polygon=BOX, edge=i, from_level=k))
                self.assertEqual(out["weighted_tail"], [F(2, 3*4**k)]*2)
                self.assertTrue(out["shells"][-1]["all_later"])

    def test_midpoint_and_closure(self):
        data = dict(polygon=BOX+[BOX[0]], edge=3, parameter="1/2", from_level=3)
        out = check(data)
        self.assertEqual(out["center"], [0, F(1, 2)])
        self.assertEqual(out["weighted_tail"], [F(1, 48)]*2)
        self.assertEqual(check(dict(data, parameter=1)), check(dict(polygon=BOX, from_level=3)))

    def test_spiral(self):
        out = check(sample())
        self.assertEqual(out["weighted_tail"], [F(4913, 32), F(1430261, 8192)])
        self.assertEqual(out["shells"][0]["turns"], [F(15, 4), F(17, 4)])
        self.assertEqual(out["shells"][-1]["turns"], [F(3, 4)]*2)
        data = sample()
        data["polygon"][1:] = reversed(data["polygon"][1:])
        self.assertEqual(check(data), out)

    def test_scaling(self):
        data = sample()
        sums = check(data)["weighted_tail"]
        data["polygon"] = [[x*3+7, y*3-5] for x, y in data["polygon"]]
        self.assertEqual(check(data)["weighted_tail"], [9*x for x in sums])

    def test_crossing_cut(self):
        path = [(0,0), (2,-1), (2,1), (0,0)]
        rows = list(pieces(path))
        self.assertEqual([r[2] for r in rows], [(3,4), (3,4), (4,5), (4,5)])
        self.assertEqual(rows[1][:2], (4,5))

    def test_bad_parameter(self):
        for options in ({"edge":4}, {"parameter":"-1/7"}, {"from_level":0}):
            with self.assertRaises(ValueError):
                check(dict(polygon=BOX, **options))


if __name__ == "__main__":
    unittest.main()
