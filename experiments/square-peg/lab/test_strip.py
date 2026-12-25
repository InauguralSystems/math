"""Proof draft A69 / L92. Exact chart, root, and half-gap checks."""
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import subprocess
import sys
import unittest

import search
import strip as s

HERE = Path(__file__).resolve().parent
EXAMPLE = HERE / "examples" / "strip.json"
SAMPLE = json.loads(EXAMPLE.read_text())["polygon"]
PENTAGON = [[0, 0], [8, 0], [8, 6], [5, 3], [0, 6]]


def chart_of(p):
    ring = [tuple(map(F, x)) for x in p]
    if len(ring) % 2:
        ring = [x for a, b in pairwise(ring+ring[:1])
                for x in (a, s._lerp(a, b, F(1, 2)))]
    return s.Chart(ring)


class ChartTests(unittest.TestCase):
    def test_example(self):
        data = s.check({"polygon": SAMPLE})
        self.assertEqual(data["status"], "certified")
        self.assertEqual(data["strict_open_cells"], 8)
        self.assertFalse(data["alignments"])
        chart = chart_of(SAMPLE)
        values = s._values(chart, 8)
        self.assertTrue(s._strict(values))
        self.assertEqual(s._targets(chart.poly, 8), ((F(-5, 2), 1), (F(-1, 2), F(5, 2))))
        self.assertEqual(s._indices(chart.poly, 8), (0, 0))
        closed = SAMPLE+SAMPLE[:1]
        result = search.search({"P": closed, "Q": closed, "T": closed})
        self.assertEqual(len(result["squares"]), 1)
        self.assertEqual(result["counts"]["ambiguous"], 0)

    def test_antipodal_chart_and_areas(self):
        for polygon in (SAMPLE, PENTAGON, [[0, 0], [1, 0], [2, 0], [0, 2]]):
            chart = chart_of(polygon)
            n = len(chart.poly)
            for ring in (chart.poly, chart.body):
                area = sum(s.cross(a, b) for a, b in pairwise(ring+ring[:1]))
                ears = [s._turn(*(ring[i] for i in tri)) for tri in chart.triangles]
                self.assertGreater(min(ears), 0)
                self.assertEqual(sum(ears), area)
            for i in range(n):
                t = i + F(1, 7)
                a = chart.image(s._at(chart.poly, t))
                b = chart.image(s._at(chart.poly, t+n//2))
                self.assertEqual(tuple(-x for x in a), b)
                self.assertEqual(chart.gauge(a), 1)

    def test_pentagon_cubics(self):
        data = s.check({"polygon": PENTAGON})
        self.assertEqual(data["status"], "inconclusive")
        self.assertEqual(data["equal_index_pieces"], 3)
        chart = chart_of(PENTAGON)
        for row in data["alignments"]:
            self.assertEqual((row["kind"], row["indices"]), ("root", (0, 0)))
            lo, hi = row["open_interval"]
            f = row["polynomial"]
            self.assertEqual(len(f), 4)
            self.assertLess(s._value(f, lo)*s._value(f, hi), 0)
            # Verify the direction polynomial independently by evaluating
            # four interior rational times in the original chart.
            for j in range(1, 5):
                x = lo+(hi-lo)*j/5
                b, d, c, nd, nc = s._values(chart, x*len(chart.poly))
                v = tuple(c0/(1-nc)-d0/(1-nd) for c0, d0 in zip(c, d))
                self.assertEqual(s.cross(b, v)*(1-nd)*(1-nc), s._value(f, x))
                self.assertGreater(s.dot(b, v), 0)

    def test_rigid_motion_and_rescale(self):
        moved = [[str(F(2*x-y, 7)-3), str(F(x+2*y, 7)+2)] for x, y in PENTAGON]
        self.assertEqual(s.check({"xy": moved+moved[:1]}), s.check({"polygon": PENTAGON}))

    def test_segment_on_chart_seam(self):
        chart = chart_of([[0, 0], [2, 0], [2, 2], [0, 2]])
        a, b = (F(-1), F(3)), (F(3), F(-1))
        cuts = chart.cuts(a, b)
        self.assertTrue({F(1, 4), F(1, 2), F(3, 4)} <= cuts)
        self.assertEqual(chart.image((1, 1)), (0, 0))
        self.assertEqual(s.check({"polygon": [[0, 0], [2, 0], [2, 2], [0, 2]]})
                         ["strict_open_cells"], 0)

    def test_unequal_winding(self):
        poly = [[0, 0], [4, 5], [4, 15], [-10, 15], [-10, -4],
                [10, 0], [20, -10], [20, 20], [6, 20], [6, 1]]
        chart = chart_of(poly)
        self.assertTrue(s._strict(s._values(chart, 0)))
        self.assertEqual(s._indices(chart.poly, 0), (1, 0))

    def test_validation(self):
        for bad in ([], {}, {"polygon": PENTAGON[::-1]}, {"polygon": PENTAGON, "x": 3},
                    {"polygon": [[0, 0], [1, 1], [1, 0], [0, 1]]},
                    {"polygon": SAMPLE, "status": "published"}):
            with self.assertRaises(ValueError):
                s.check(bad)


class PolynomialTests(unittest.TestCase):
    def test_repeated_and_endpoint_roots(self):
        # (x-1)^2(x-2)
        seq = s._sturm([-2, 5, -4, 1])
        cases = [(0, 3, 2), (1, 3, 1), (1, 2, 0), (0, 2, 1)]
        for lo, hi, expected in cases:
            self.assertEqual(s._count(seq, F(lo), F(hi)), expected)

    def test_aligned(self):
        # x^3-4x, with the root -2 excluded by x+1>0.
        roots = list(s._aligned([0, -4, 0, 1], [1, 1], F(-4), F(4)))
        self.assertEqual([r["time"] for r in roots], [0, 2])
        self.assertEqual(list(s._aligned([], [1], F(0), F(1)))[0]["kind"], "all")
        self.assertEqual(list(s._aligned([], [-1], F(0), F(1))), [])
        self.assertEqual(list(s._aligned([0, 1], [], F(0), F(1))), [])
        self.assertEqual(list(s._aligned([F(-1), F(3)], [1], F(0), F(1)))[0]["time"],
                         F(1, 3))

    def test_cli(self):
        def run(*args, data=""):
            return subprocess.run([sys.executable, "-B", str(HERE/"strip.py"), *args],
                                  input=data, text=True, capture_output=True)
        file_result = run(str(EXAMPLE))
        self.assertEqual(file_result.returncode, 0)
        self.assertEqual(file_result.stdout, run("-", data=EXAMPLE.read_text()).stdout)
        self.assertEqual(run("-", data=json.dumps({"polygon": PENTAGON})).returncode, 1)
        self.assertEqual(run("-", data="[]").returncode, 2)


if __name__ == "__main__":
    unittest.main()
