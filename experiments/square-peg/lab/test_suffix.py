"""Proof draft A54 / L77. Contacts, component degree and square comparison."""
from contextlib import redirect_stderr, redirect_stdout
from fractions import Fraction as F
from io import StringIO
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from endpoint import cross, dot, point, sub
from suffix import check, main


EXAMPLE = Path(__file__).parent / "examples/suffix.json"
SQUARE = [[0, 0], [3, 0], [3, 3], [0, 3]]


def sample():
    return json.loads(EXAMPLE.read_text(encoding="utf-8"))


def trace(polygon, t):
    x = (t % 1)*len(polygon)
    a, b = point(polygon[int(x)]), point(polygon[(int(x)+1) % len(polygon)])
    v = sub(b, a)
    return tuple(u+(x-int(x))*du for u, du in zip(a, v)), v


class SuffixTests(unittest.TestCase):
    def test_odd_mixed_degree(self):
        out = check(sample(), squares=True)
        self.assertEqual(out["status"], "computed")
        self.assertEqual(out["D_mod2"], 1)
        self.assertEqual(out["mixed_degree"], -1)
        self.assertEqual(out["classes"], [dict(k=0, signed_degree=1, degree_mod2=1),
                                           dict(k=1, signed_degree=-1, degree_mod2=1)])
        self.assertEqual(len(out["contacts"]), 6)
        self.assertEqual(out["contacts"][-1]["sample"]["c"], (F(357, 47), F(95, 47)))
        check_squares = out["comparison"]
        self.assertEqual(check_squares["status"], "verified")
        self.assertEqual(check_squares["sampled_squares"], 1)
        self.assertEqual(check_squares["short_parity"], 1)
        self.assertEqual(check_squares["short_labelings"][0]["span"], F(7, 17))
        self.assertEqual(check_squares["short_labelings"][0]["side_squared"], "256")

    def test_jacobians_at_isolated_contacts(self):
        # The example is transverse. Check the local signs independently
        # from the determinant in the (a time, b time) coordinates.
        data = sample()
        polygon, h = data["polygon"], F(data["gap"])
        for row in check(data)["contacts"]:
            (s, t), = row["time_pairs"]
            a, va = trace(polygon, s)
            b, vb = trace(polygon, t)
            d, vd = trace(polygon, s+h)
            self.assertTrue(s < t < s+h)
            self.assertEqual(dot(sub(b, a), sub(d, a)), 0)
            self.assertEqual(cross(sub(b, a), sub(d, a)), dot(sub(b, a), sub(b, a)))
            dx, dy = sub(vd, va)
            jac = cross((-dy-va[0], dx-va[1]), vb)
            self.assertNotEqual(jac, 0)
            self.assertEqual(row["signed_degree"], 1 if jac > 0 else -1)

    def test_exact_span_transition(self):
        for sign in (-1, 0, 1):
            gap = F(7, 17)+F(sign, 10**75)
            out = check(sample() | dict(gap=gap), squares=True)
            if sign:
                self.assertEqual(out["D_mod2"], int(sign > 0))
                self.assertEqual(out["comparison"]["status"], "verified")
            else:
                self.assertEqual(out["status"], "square_at_gap")
                self.assertIsNone(out["D_mod2"])
                witness, = [c["boundary_square"] for c in out["contacts"] if c["boundary_square"]]
                self.assertEqual(witness["times"][-1]-witness["times"][0], gap)
                self.assertEqual(set(witness["vertices"]), {(-8, 0), (8, 0), (8, 16), (-8, 16)})

    def test_long_gaps_count_labelings(self):
        for gap, count in [("1/100", 0), ("9/10", 3), ("999/1000", 4)]:
            out = check(sample() | dict(gap=gap), squares=True)
            self.assertEqual(out["comparison"]["status"], "verified")
            self.assertEqual(len(out["comparison"]["short_labelings"]), count)
            self.assertEqual(out["D_mod2"], count % 2)

    def test_direct_similarity_and_clock_shift(self):
        data = sample()
        p = data["polygon"]
        base = check(data)
        moved = [[2*x-y+3, x+2*y+1] for x, y in p[2:]+p[:2]]
        out = check(data | dict(polygon=moved+moved[:1]))
        self.assertEqual(out["classes"], base["classes"])
        shift = F(2, len(p))
        old = {((a-shift) % 1, (b-shift) % 1) for row in base["contacts"] for a, b in row["time_pairs"]}
        new = {(a % 1, b % 1) for row in out["contacts"] for a, b in row["time_pairs"]}
        self.assertEqual(new, old)

    def test_tangent_vertex_and_no_contact(self):
        out = check(dict(polygon=SQUARE, gap="7/8"), squares=True)
        self.assertEqual(len(out["contacts"]), 4)
        self.assertTrue(all(c["signed_degree"] == 0 and c["suffix_winding"] == 1
                            for c in out["contacts"]))
        self.assertEqual(out["D_mod2"], 0)
        self.assertIn("continuous_square_family", out["comparison"]["reasons"])
        empty = check(dict(polygon=SQUARE, gap="1/3"))
        self.assertEqual(empty["contacts"], [])
        self.assertEqual(empty["D_mod2"], 0)

    def test_family_over_whole_circle(self):
        out = check(dict(polygon=SQUARE, gap="3/4"))
        row, = out["contacts"]
        self.assertEqual(out["status"], "square_at_gap")
        self.assertEqual(row["time_pairs"], [[F(j, 4), F(j+1, 4)] for j in range(5)])
        self.assertEqual(row["signed_degree"], 0)
        self.assertIsNotNone(row["boundary_square"])
        self.assertIsNone(row["suffix_winding"])

    def test_boundary_square_in_family_interior(self):
        data = dict(polygon=[[0, 0], [3, 3], [0, 2]], gap="5/6")
        out = check(data)
        row = next(c for c in out["contacts"] if len(c["time_pairs"]) > 1)
        self.assertEqual(row["boundary_square"]["times"], [F(3, 4), F(13, 12), F(7, 6), F(19, 12)])
        s = row["boundary_square"]["times"][0]
        self.assertLess(row["time_pairs"][0][0], s)
        self.assertLess(s, row["time_pairs"][-1][0])
        self.assertIsNone(out["classes"])

    def test_family_without_square(self):
        data = dict(polygon=[[2, 1], [1, 0], [3, 0], [3, 2], [2, 3]], gap="2/3")
        out = check(data)
        row = next(c for c in out["contacts"] if len(c["time_pairs"]) > 1)
        self.assertEqual(row["time_pairs"], [[F(4, 9), F(3, 5)], [F(23, 45), F(4, 5)]])
        self.assertEqual(row["suffix_winding"], 0)
        self.assertEqual(row["degree_mod2"], 0)
        a, b = row["time_pairs"]
        s, t = ((x+y)/2 for x, y in zip(a, b))
        p, q, d = [trace(data["polygon"], z)[0] for z in [s, t, s+F(2, 3)]]
        self.assertEqual(dot(sub(q, p), sub(d, p)), 0)
        self.assertEqual(cross(sub(q, p), sub(d, p)), dot(sub(q, p), sub(q, p)))

    def test_family_through_clock_seam(self):
        data = dict(polygon=[[0, 1], [1, 0], [3, 2], [2, 3], [1, 2]], gap="4/5")
        out = check(data)
        row = next(c for c in out["contacts"] if c["time_pairs"][-1][0] > 1)
        self.assertEqual(row["time_pairs"], [[F(4, 5), F(13, 10)], [1, F(6, 5)],
                                             [F(6, 5), F(13, 10)]])

    def test_vertex_square_comparison(self):
        polygon = [[-20, 0], [20, 0], [4, 8], [2, 9], [0, 10], [-2, 9], [-4, 8]]
        out = check(dict(polygon=polygon, gap="9/20"), squares=True)
        self.assertEqual(out["D_mod2"], 1)
        self.assertEqual(out["comparison"]["reasons"], ["vertex_on_counted_square"])
        self.assertIsNone(out["comparison"]["short_parity"])

    def test_invalid(self):
        for change in [dict(gap=t) for t in (-1, 0, 1, True, None, "1/0", [])] + [
                dict(polygon=SQUARE[::-1]), dict(polygon=[[0, 0], [1, 1], [0, 1], [1, 0]]),
                dict(polygon=SQUARE+[SQUARE[-1]]), dict(polygon=[]), dict(polygon=[[False, 0]]),
                dict(status="verified"), dict(h="1/2")]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                check(sample() | change)

    def test_cli(self):
        def run(args, line=""):
            out, err = StringIO(), StringIO()
            with patch.object(sys, "argv", ["suffix.py"]+args), \
                 patch.object(sys, "stdin", StringIO(line)), \
                 redirect_stdout(out), redirect_stderr(err):
                try:
                    code = main()
                except SystemExit as exc:
                    code = exc.code
            return code, out.getvalue(), err.getvalue()
        code, text, errors = run(["--squares", str(EXAMPLE)])
        self.assertEqual((code, errors), (0, ""))
        self.assertEqual(json.loads(text)["D_mod2"], 1)
        code, text, _ = run(["-"], json.dumps(dict(polygon=SQUARE, gap=0.75)))
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(text)["status"], "square_at_gap")
        code, text, errors = run(["-"], "{}")
        self.assertEqual((code, text), (2, ""))
        self.assertNotIn("Traceback", errors)


if __name__ == "__main__":
    unittest.main()
