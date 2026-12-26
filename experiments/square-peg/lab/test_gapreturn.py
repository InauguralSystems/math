"""Proof draft A140. Contact signs, windings and paired endpoint tests."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from gapreturn import _possible, _samples, check
from itinerary import _at
from lid import check as convex_check
from pocket import _corners
from sight import _loc


class GapReturnTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"gapreturn.json").read_text())

    def test_all_faces_one_end(self):
        result = check(self.data, True)
        g, = result["gaps"]
        self.assertEqual(g["gap"], (0, 6))
        d = g["original"]
        self.assertTrue(result["excludes_odd_D_assuming_no_square"])
        self.assertEqual(d["labels"]["A"], {k: [(-1, 0)] for k in ("RS", "RQ", "SQ")})
        self.assertFalse(any(d["labels"]["B"].values()))
        self.assertEqual(d["samples"][-1]["times"], (5, 4))
        self.assertEqual(d["samples"][-1]["w"], (-1, 2))
        poly = [tuple(map(F, p)) for p in self.data["polygon"]]
        poly.append(poly[0])
        for item in d["samples"]:
            points = dict(zip("SQR", _corners(poly[0], item["w"])))
            for z, t in zip(item["reading"], item["times"]):
                self.assertTrue(0 < t < 6)
                self.assertEqual(points.pop(z), _at(poly, t))
            (key, point), = points.items()
            self.assertEqual(_loc(poly, point), -1 if key == "R" else 1)
            if key == "R":
                self.assertEqual(_loc(poly[:7]+[poly[0]], point), 1)

    def test_wrap_and_reflection(self):
        p = self.data["polygon"]
        direct, = check(self.data, True)["gaps"]
        wrapped, = check(dict(polygon=p[3:]+p[:3]), True)["gaps"]
        self.assertEqual(wrapped["gap"], (8, 3))
        self.assertEqual(wrapped["original"], direct["original"])
        rev, = check(dict(polygon=[[x, -y] for x, y in p[::-1]]), True)["gaps"]
        for a, b in [("original", "reflected"), ("reflected", "original")]:
            self.assertEqual(rev[a], direct[b])

    def test_rational_similarity(self):
        scaled = [[str(F(3-y, 7)), str(F(x-2, 7))] for x, y in self.data["polygon"]]
        self.assertEqual(check(dict(polygon=scaled)), check(self.data))

    def test_convex_hull_conditions_can_pass(self):
        data = dict(polygon=[[-2, 0], [-4, 4], [-2, 8], [2, 8], [4, 4], [2, 0],
                             [5, 4], [3, 9], [-3, 9], [-5, 4]])
        self.assertEqual(len(convex_check(data)["survivors"]), 2)
        self.assertTrue(check(data)["excludes_odd_D_assuming_no_square"])

    def test_overlap_cut_and_open_ends(self):
        def path(xs):
            return [(F(x), F(0)) for x in xs]

        rows = list(_samples(path([0, 6]), path([5, 1]), [(F(2), -1), (F(2), 1)]))
        self.assertEqual(sorted(w[0] for _, _, w in rows), [F(3, 2), 2, F(7, 2)])

    def test_transfer_reverses_pair(self):
        def empty():
            return {z: {k: {} for k in ("RS", "RQ", "SQ")} for z in "AB"}

        hits, other = empty(), empty()
        hits["A"]["RS"][0, -1] = True
        hits["B"]["RQ"][0, -1] = True
        other["A"]["SQ"][0, -1] = True
        self.assertEqual(list(_possible(hits, other)), [])
        other["A"]["SQ"][-1, 0] = True
        self.assertEqual(list(_possible(hits, other)), [(0, -1)])
        hits["B"]["RQ"].clear()
        self.assertEqual(list(_possible(hits, other)), [])

    def test_common_endpoint_cannot_swap(self):
        hits = {z: {k: {} for k in ("RS", "RQ", "SQ")} for z in "AB"}
        hits["B"]["RS"][-1, 0] = True
        hits["B"]["RQ"][-1, 0] = True
        hits["A"]["SQ"][-1, 0] = True
        self.assertEqual(list(_possible(hits, hits)), [])
        hits["B"]["SQ"][-1, 0] = True
        self.assertEqual(list(_possible(hits, hits)), [(-1, 0)])

    def test_convex_and_clockwise(self):
        self.assertEqual(check(dict(polygon=[[0, 0], [1, 0], [0, 1]]))["gaps"], [])
        with self.assertRaisesRegex(ValueError, "positive"):
            check(dict(polygon=self.data["polygon"][::-1]))


if __name__ == "__main__":
    unittest.main()
