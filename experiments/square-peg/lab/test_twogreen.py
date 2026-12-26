"""Proof draft A114. Projected areas, reciprocal integrals and integer degree."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from endpoint import point
from twogreen import check, _box, _complete, _maps, _edges, _jacobian


DEMO = json.loads((Path(__file__).parent/"examples"/"twogreen.json").read_text())


class TwoGreenTests(unittest.TestCase):
    def test_degree(self):
        r = check(DEMO, True)
        self.assertTrue(r["clear"])
        self.assertEqual((r["degree"], r["area"], r["flux"]), (-1, F(1, 4), F(-1, 4)))
        self.assertEqual([w["term"] for w in r["terms"] if w["term"]],
                         [F(5, 8), F(-1, 16), F(-3, 4), F(-1, 16)])
        hit, = r["hits"]
        self.assertEqual(hit["times"], [F(7, 9), F(5, 36)])
        self.assertEqual(hit["other"], (F(11, 3), F(-23, 9)))

    def test_other_gates(self):
        for model, gate, d in [("diagonal", [[6, 0], [9, 4]], 1),
                               ("diagonal", [[0, 1], [2, 3]], 0),
                               ("side", [[0, 1], [2, 3]], 1),
                               ("side", [[2, -4], [5, -1]], 0)]:
            r = check(dict(DEMO, model=model, gate=gate))
            self.assertTrue(r["clear"])
            self.assertEqual((r["degree"], r["projected"]), (d, F(d, 4)))
            self.assertNotIn("hits", r)

    def test_unseparated(self):
        r = check(dict(DEMO, model="side", gate=[[4, 0], [6, 3]]))
        self.assertFalse(r["clear"])
        self.assertEqual(r["flux"], F(15, 64))
        self.assertNotIn("degree", r)
        # A single corner touching the gate suffices to withhold the degree.
        r = check(dict(DEMO, box=[[3, 2], [4, 3]]))
        self.assertFalse(r["clear"])
        self.assertEqual(r["projected"], -1)

    def test_two_transforms(self):
        x, y = point([8, 1]), point([2, 3])
        for model, sign in [("side", 1), ("diagonal", -1)]:
            p, r = _complete(x, y, model)
            self.assertEqual((x, y), _complete(p, r, model, True))
            for e in _edges(_box(DEMO["box"])):
                for f in _edges(_box(DEMO["gate"])):
                    a, b = _maps(e, f, model)
                    self.assertEqual(_jacobian(a), sign*_jacobian(b))

    def test_scale(self):
        def move(path):
            return [[3*x+1, 3*y-2] for x, y in map(point, path)]
        moved = {k: move(DEMO[k]) for k in ("polygon", "box", "gate")}
        r = check(dict(DEMO, **moved))
        self.assertEqual((r["degree"], r["flux"]), (-1, F(-9, 4)))

    def test_bad_input(self):
        for arg in [dict(model="line"), dict(gate=[[0, 0], [1, 0]]), dict(box=None),
                    dict(polygon=DEMO["polygon"][::-1])]:
            with self.assertRaises(ValueError):
                check(dict(DEMO, **arg))
