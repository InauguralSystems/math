"""Exact controls for Proof draft A95 / L118."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import onegap


HERE = Path(__file__).resolve().parent
DEMO = json.loads((HERE / "examples/onegap.json").read_text(encoding="utf-8"))


def notch(y):
    return [[0, 0], [8, 0], [8, 5], [4, y], [4, 5], [0, 5]]


class OneGapTests(unittest.TestCase):
    def test_old_charge_split_by_new_mark(self):
        report = onegap.check(DEMO)
        self.assertEqual(report["support_vertices"], [0, 1, 2, 4])
        self.assertEqual(report["cone_marks"], list(range(5)))
        self.assertEqual(report["diameter_squared"], 113)
        old, = report["nonsupport"]
        self.assertEqual((old["arc"], old["diameter_squared"]), ((2, 4), 65))
        self.assertTrue(old["meets_both"])
        self.assertEqual(old["signs"], [1])
        self.assertEqual(len(old["confined"]), 2)
        self.assertEqual([(r["arc"], r["diameter_squared"]) for r in report["gaps"]],
                         [((2, 3), 25), ((3, 4), 34)])
        self.assertTrue(all(r["large"] and not r["confined"] for r in report["gaps"]))
        self.assertFalse(report["candidates"])

    def test_closed_45_degree_threshold(self):
        p, _, _ = onegap._polygon(dict(xy=notch(1)), None)
        self.assertEqual(onegap._cone(p, 3), 2)
        eps = F(1, 10**30)
        for h, good in [(1-eps, False), (1+eps, True)]:
            q, _, _ = onegap._polygon(dict(xy=notch(h)), None)
            self.assertEqual(onegap._cone(q, 3) is not None, good)

    def test_segment_crossing_and_boundary(self):
        def hit(a, b):
            return onegap._hits(a, b, (1, 0), (1, 1))

        self.assertTrue(hit((2, -1), (2, 3)))
        self.assertTrue(hit((1, 0), (1, 1)))
        self.assertFalse(hit((2, 0), (0, 0)))
        self.assertFalse(hit((1, 1), (1, 3)))
        self.assertFalse(hit((-1, 1), (1, -1)))
        # A wide local notch can be hidden by the rest of the polygon.
        p = [[0, 0], [5, 0], [5, 8], [4, 8], [4, 1], [1, 1], [1, 8], [0, 8]]
        p, _, _ = onegap._polygon(dict(xy=p), None)
        self.assertIsNone(onegap._cone(p, 4))
        self.assertIsNone(onegap._cone(p, 5))

    def test_surviving_charge_and_reflection(self):
        p = notch("1/2")
        for q, arc, sign in [(p, (2, 4), 1),
                             ([[-x, y] for x, y in reversed(p)], (1, 3), -1)]:
            r = onegap.check(dict(polygon=q))
            self.assertEqual(r["candidates"], [arc])
            self.assertEqual(r["gaps"][0]["signs"], [sign])
            self.assertEqual(r["gaps"][0]["diameter_squared"], F(145, 4))

    def test_wrap_scale_and_closure(self):
        p = DEMO["polygon"]
        q = [[F(2)-F(y, 7), F(x, 7)] for x, y in p[3:]+p[:3]]
        r = onegap.check(dict(xy=q+q[:1]))
        self.assertEqual(r["diameter_squared"], F(113, 49))
        self.assertEqual(r["nonsupport"][0]["arc"], (4, 1))
        self.assertEqual({g["arc"] for g in r["gaps"]}, {(4, 0), (0, 1)})
        self.assertEqual({g["diameter_squared"] for g in r["gaps"]},
                         {F(25, 49), F(34, 49)})

    def test_diameter_and_hull(self):
        # Consecutive rational convergents straddle sqrt(2)-1.
        self.assertTrue(onegap._large(169**2, 408**2))
        self.assertFalse(onegap._large(70**2, 169**2))
        r = onegap.check(dict(polygon=[[0, 0], [3, 0], [0, 3]]))
        self.assertEqual(len(r["hull_edges"]), 3)
        self.assertTrue(any(row["meets_both"] for row in r["hull_edges"]))
        self.assertFalse(r["gaps"])
        self.assertFalse(r["candidates"])

    def test_input(self):
        for data in ({}, None, dict(polygon=notch(1)[::-1]),
                     dict(xy=notch(True)), dict(xy=notch("1/0")),
                     dict(xy=[[0, 0], [2, 2], [2, 0], [0, 2]]),
                     dict(xy=notch(1), polygon=notch(1))):
            with self.subTest(data=data), self.assertRaises(ValueError):
                onegap.check(data)

    def test_cli(self):
        for raw, code in ((json.dumps(DEMO), 0), ("{", 2), ("[]", 2)):
            proc = subprocess.run([sys.executable, "-B", str(HERE / "onegap.py"), "-"],
                                  text=True, input=raw, capture_output=True)
            self.assertEqual(proc.returncode, code, proc.stderr)
            if not code:
                result = json.loads(proc.stdout)
                self.assertEqual(result["status"], "Proof draft")
                self.assertEqual(result["candidates"], [])


if __name__ == "__main__":
    unittest.main()
