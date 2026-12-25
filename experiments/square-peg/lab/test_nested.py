"""A22 / L45. Status: Proof draft. Exact controls for ellipse snapshots."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
import json
from pathlib import Path
import subprocess
import sys
import unittest

from nested import check, root_counts


HERE = Path(__file__).resolve().parent
CMD = [sys.executable, "-B", str(HERE / "nested.py")]


def frame(x=0, y=0, a=2, b=0, d=1):
    return {"center": [x, y], "L": [[a, b], [b, d]]}


def data(*frames, lam=2, delta="1/2"):
    return {"snapshots": list(frames), "lambda": lam, "delta": delta}


def outer():
    return frame(a="12/5", d="6/5")


class NestedTests(unittest.TestCase):
    def test_example(self):
        text = subprocess.check_output(CMD + [str(HERE / "examples/nested.json")], text=True)
        report = json.loads(text)
        self.assertTrue(report["verified"])
        self.assertTrue(all(s["strict"] for s in report["inclusions"]))
        self.assertEqual(report["q"], ["2", "121/50", "1799/625"])
        self.assertEqual(report["area_ratio"], "1799/1250")
        self.assertEqual(report["bounds"]["total_variation_upper"], "957/1000")

    def test_real_root_parity(self):
        for n in range(5):
            for roots in combinations_with_replacement([-2, -1, 0, 1, 2], n):
                p = [-3]
                for r in roots:
                    p = [a-r*b for a, b in zip([0]+p, p+[0])]
                self.assertEqual(root_counts(p), (len(set(roots)),
                                 sum(roots.count(r) % 2 for r in set(roots))))
        self.assertEqual(root_counts([1, 0, 2, 0, 1]), (0, 0))
        self.assertEqual(root_counts([-1, 0, 0, 0, 1]), (2, 2))
        self.assertEqual(root_counts([0, 0, 1, 0, 1]), (1, 0))

    def test_coincident_rotated_ellipses(self):
        f = frame(5, 6, 3, 1, 3)  # eigenvalues 4 and 2
        report = check(data(f, f))
        self.assertTrue(report["verified"])
        self.assertEqual(report["bounds"]["total_variation_upper"], 0)
        step = report["inclusions"][0]
        self.assertEqual(step["coefficients"], [0]*5)
        self.assertIsNone(step["distinct_real_roots"])
        self.assertFalse(step["strict"])
        self.assertFalse(check(data(f, f, lam="201/100"))["verified"])

    def test_finite_and_infinite_tangencies(self):
        for x, y in [("2/5", 0), ("-2/5", 0), ("6/25", "4/25")]:
            report = check(data(frame(x, y), outer()))
            self.assertTrue(report["verified"])
            step = report["inclusions"][0]
            self.assertFalse(step["strict"])
            self.assertEqual(step["odd_real_roots"], 0)
            self.assertEqual(step["at_infinity"] == 0, x == "-2/5")
            self.assertEqual(step["distinct_real_roots"], 0 if x == "-2/5" else 1)

    def test_two_tangencies(self):
        r = check(data(frame(), frame(a="12/5")))
        self.assertTrue(r["verified"])
        self.assertEqual(r["inclusions"][0]["distinct_real_roots"], 2)
        self.assertFalse(r["inclusions"][0]["strict"])

    def test_small_oblique_protrusion(self):
        # Move the exact tangent case by much less than binary64 precision.
        for sign in (-1, 1):
            x = F(6, 25) + F(sign, 10**30)
            r = check(data(frame(x, "4/25"), outer()))
            self.assertEqual(r["verified"], sign < 0)
            self.assertEqual(r["inclusions"][0]["odd_real_roots"], 2 if sign > 0 else 0)

    def test_rotated_crossing_with_equal_determinants(self):
        r = check(data(frame(a=3, b=1, d=3), frame(a=3, b=-1, d=3)))
        self.assertTrue(r["growth_ok"])
        self.assertTrue(all(r["aspect_ok"]))
        self.assertFalse(r["nested"])
        self.assertEqual(r["inclusions"][0]["odd_real_roots"], 4)
        self.assertIsNone(r["bounds"])

    def test_growth_and_aspect_independent(self):
        r = check(data(frame(), outer(), delta="11/25"))
        self.assertTrue(r["verified"])  # equality allowed
        r = check(data(frame(), outer(), delta="43/100"))
        self.assertTrue(r["nested"])
        self.assertFalse(r["growth_ok"])
        self.assertIsNone(r["bounds"])
        r = check(data(frame(a=1), frame(a=1)))
        self.assertEqual(r["aspect_ok"], [False, False])
        self.assertTrue(r["bounds"]["verified"])
        self.assertFalse(r["verified"])

    def test_non_diagonal_first_frame_and_reversal(self):
        a, b = frame(5, 1, 3, 1, 3), frame(5, 1, "33/10", "11/10", "33/10")
        r = check(data(a, b))
        self.assertEqual(r["bounds"]["matrix_variation_upper"], F(42, 100))
        self.assertTrue(r["verified"])
        self.assertFalse(check(data(b, a))["nested"])

    def test_invalid(self):
        for example in (None, {}, data(frame()), data(frame(), frame(), lam=1),
                        data(frame(), frame(), delta=0), data(frame(), frame(), delta=1),
                        data(frame(), frame(b=2)), data(frame(), frame(a=-1, d=-2)),
                        data(frame(), frame(x=False)), data(frame(), frame(b="1/0")),
                        data(frame(), {"center": [0, 0], "L": [[1, 0], [1, 1]]})):
            with self.subTest(example=example), self.assertRaises(ValueError):
                check(example)

    def test_stdin_status(self):
        raw = json.dumps(data(frame("-2/5", 0), outer()))
        def run(text):
            return subprocess.run(CMD + ["-"], input=text, capture_output=True, text=True)
        self.assertEqual(run(raw).returncode, 0)
        bad = run(raw.replace('"-2/5"', '-0.4000000000000000000000001'))
        self.assertEqual(bad.returncode, 1)
        self.assertLess(F(json.loads(bad.stdout)["inclusions"][0]["at_infinity"]), 0)
        self.assertEqual(run("{}").returncode, 2)


if __name__ == "__main__":
    unittest.main()
