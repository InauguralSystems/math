"""Proof draft. L54 / A31 §6. Local separation controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from localchains import check, differences, path


class LocalChains(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((Path(__file__).parent/"examples/localchains.json").read_text())

    def test_overlapping_ranges(self):
        out = check(self.data)
        self.assertTrue(out["certified"])
        self.assertEqual((out["g"], out["G"]), (F(199, 100), F(301, 100)))
        self.assertEqual(out["charges"], [F(11, 50)]*2)
        self.assertEqual(out["high_margin"], F(23, 50))
        self.assertEqual(out["max_step_change"], F(301, 2000))

    def test_exact_square_on_slopes(self):
        p, q = [path(self.data[k]) for k in ("lower", "upper")]
        def on_line(x, y, a, b):
            self.assertTrue(a[0] <= x <= b[0])
            self.assertEqual((x-a[0])*(b[1]-a[1]), (y-a[1])*(b[0]-a[0]))
        x, y, u, v = 24, F(6, 5), F(1200, 401), F(60, 401)
        for a, b in ((x, y), (x+u, y+v)):
            on_line(a, b, *p)
            on_line(a-v, b+u, q[1], q[2])

    def test_closed_strip(self):
        p = path([[0, 0], [1, 2], [1, -3], [0, 0]])
        q = path([[0, 0], [4, 8]])
        self.assertEqual(differences(p, q, 0, 0), [0, 5])
        self.assertEqual(differences(q, p, -3, 1), [-11, 2])
        self.assertIsNone(differences(p, q, 5, 6))

    def test_low_and_tie(self):
        d = dict(lower=[[-1, 0], [11, 0]], upper=[[0, 2], [3, 1], [7, 1], [10, 2]],
                 band=[3, 7], e=0)
        self.assertEqual(check(d)["low_margin"], 1)
        self.assertFalse(check(dict(d, upper=[[0, 1], [10, 1]]))["certified"])

    def test_rejects_small_tilt_and_inadequate_coverage(self):
        self.assertFalse(check(dict(self.data, e="1/10"))["certified"])
        self.assertFalse(check(dict(self.data, e=1))["certified"])
        with self.assertRaises(ValueError):
            check(dict(self.data, e=-1))

    def test_retiming_and_extra_vertices(self):
        d = dict(self.data, lower=[[4, "1/5"], *self.data["lower"], [0, 0]],
                 upper=self.data["upper"][::-1])
        self.assertEqual(check(d), check(self.data))
