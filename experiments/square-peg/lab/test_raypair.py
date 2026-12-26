"""Proof draft A139. Exact radial order, repeated crossings and collinear edges."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from endpoint import sub
from itinerary import _at
from raypair import _fiber, _input, _rays, check
from sight import _step


class RayPairTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples"/"raypair.json").read_text())

    def test_connected_family(self):
        out = check(self.data, True)
        self.assertEqual(out["degrees"], [dict(pair=(0, 0), N=1, spanning=1)])
        self.assertEqual((out["cells"], len(out["families"])), (150, 7))
        c, = [row for row in out["families"] if len(row["meets"]) == 2]
        self.assertEqual(c["order"], "VSQR")
        self.assertEqual(c["ends"]["S"]["scales"], (1, F(1679, 1620)))
        self.assertEqual(c["ends"]["Q"]["scales"], (F(2132, 1081), 1))
        p, v, _, _ = _input(self.data)
        for endpoint in c["ends"].values():
            point = _at(p, endpoint["R"])
            for name, d, scale in zip("SQ", _rays(sub(point, p[v])), endpoint["scales"]):
                self.assertEqual(_step(p[v], d, scale), _at(p, endpoint[name]))

    def test_different_pairs(self):
        data = dict(self.data, polygon=[[0, 0], [2, 0], [10, 3], [9, 9], [-3, 10], [-3, 4],
                                       [-11, 13], [12, 14], [13, 0], [18, 18], [-16, 20], [-13, 3]])
        results = {r["pair"]: r["N"] for r in check(data)["degrees"]}
        self.assertEqual((results[-1, 0], results[0, -1]), (-1, -1))

    def test_vertex_square(self):
        data = dict(pivot=0, gap=[1, 9], polygon=[
            [0, 0], [2, 0], [4, 1], [7, 3], [3, 5], [-1, 4], [-5, 1],
            [-4, 8], [8, 9], [9, 0], [10, 10], [-8, 11], [-9, 1]])
        self.assertEqual(check(data)["square_on_gap"], 5)

    def test_collinear_rays(self):
        line = [(F(x), F(0)) for x in (0, 1, 5, 3)]
        self.assertEqual(_fiber(line, line[0], (F(2), F(0))),
                         {1: (1, F(5, 2)), 2: (F(3, 2), F(5, 2))})

    def test_wrapped_gap(self):
        p = self.data["polygon"]
        shifted = dict(polygon=p[5:]+p[:5], gap=[8, 3], pivot=7)
        result = check(shifted)
        self.assertEqual(result["spanning"], 1)
        self.assertEqual(result["degrees"], check(self.data)["degrees"])

    def test_reject(self):
        for pivot in [1, 4, 8, 9, True]:
            with self.assertRaises(ValueError):
                check(dict(self.data, pivot=pivot))
        with self.assertRaises(ValueError):
            check(dict(self.data, gap=[2, 8]))


if __name__ == "__main__":
    unittest.main()
