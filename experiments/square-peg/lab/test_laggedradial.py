from fractions import Fraction as F
from itertools import product
import json
from math import ceil
from pathlib import Path
import unittest

from laggedradial import _peak, check, parameters, transport
from radial import Profile


def example():
    path = Path(__file__).parent / "examples" / "laggedradial.json"
    return json.loads(path.read_text(), parse_float=F)


class LaggedRadialTests(unittest.TestCase):
    def test_exact_parameter_boundaries(self):
        tiny = F(1, 10**100)
        self.assertEqual(parameters(64), (16, 256, 8, F(1, 32000)))
        self.assertEqual(parameters(64+tiny), (17, 1024, 10, F(1, 64000)))
        for e in (3, 6, 54, 246, 1014):
            for r in (2**e-tiny, 2**e, 2**e+tiny):
                n, m, d, h = parameters(r)
                self.assertLess(2**(n-11), r)
                self.assertLessEqual(r, 2**(n-10))
                self.assertTrue(m//4 < 16*n <= m)
                self.assertEqual(m, 4**(d//2))
                self.assertEqual(2000**2*m*h*h, 1)

    def test_peak_matches_enumeration(self):
        # Exact seams, multiple knots inside a single piece and long affine runs.
        xs = (1, "1.299", "1.30", "1.31", "1.34", "1.77", 2)
        for turns in product((-1, 2), repeat=len(xs)):
            p = Profile(list(zip(xs, turns)))
            for h in (F(1, 10), F(3, 80)):
                peak = _peak(p, (1, 2), h)
                n = ceil(1/h)
                values = [p.oscillation((1+F(i, n), 1+F(i+1, n))) for i in range(n)]
                self.assertEqual(peak["pieces"], n)
                self.assertEqual(peak["oscillation"], max(values))
                self.assertEqual(peak["index"], values.index(max(values)))

    def test_first_lagged_violation(self):
        result = check(example(), details=True)
        self.assertEqual(result["status"], "certified")
        self.assertEqual(result["violating_step"], 9)
        self.assertEqual(result["step_count"], 9)
        self.assertTrue(all(row["required_if_square_free"] == 1
                            for row in result["steps"][:8]))
        last = result["violation"]
        self.assertEqual(last["I"], result["J0"]["interval"])
        self.assertEqual(last["required_if_square_free"], 16)
        self.assertEqual(last["oscillation"], 5)
        self.assertEqual(last["output"][0], F(195009, 32000))
        self.assertEqual(result["maximum_if_square_free"], 4160000)

    def test_exact_equality(self):
        data = example()
        for turn, status in ((201, "inconclusive"), ("200.9999999999", "certified")):
            data["knots"][-2][1] = data["knots"][-1][1] = turn
            self.assertEqual(check(data)["status"], status)

    def test_replay_geometry(self):
        for r in (64, 65, 2**100):
            for i, j in product((F(1), F("1.005")), (F("1.01"), F(3))):
                # Concentrate each rise against an extreme end of its window.
                h = parameters(r)[-1]
                a = i if i == 1 else i-h
                b = j if j < 3 else j-h
                p = Profile([[0, 0], [a, 0], [a+h, 10], [b, 10], [b+h, 20], [r, 20]])
                result = transport(p, 1, details=True)
                self.assertEqual(result["I"]["interval"], (a, a+h))
                history = [(b, b+h)]
                self.assertEqual(result["violating_step"], 1)
                # The geometric replay continues after the first violation.
                for k, row in enumerate(result["steps"]):
                    d = result["d"]
                    x, y = (a, a+h) if k < d else history[k-d]
                    c, e = history[-1]
                    self.assertEqual((row["I"], row["J"]), ((x, y), (c, e)))
                    self.assertLess(y, c)
                    self.assertLess(4*c, r)
                    self.assertLess((e-c)**2, x*(2*c-y))
                    self.assertEqual(row["output"], (2*c-y, 2*e-x))
                    history.append(row["output"])
                self.assertLessEqual(len(history)-1, result["N"])
                self.assertGreaterEqual(4*history[-1][0], r)
                self.assertLessEqual(history[-1][1], r)

    def test_sparse_profile(self):
        result = check({"knots": [[0, 0], [2**2048, 0]], "scale": 1})
        self.assertGreater(result["J0"]["pieces"], 10**6)
        self.assertEqual(result["J0"]["checked"], 2)
        self.assertEqual(result["J0"]["index"], 0)
        self.assertLessEqual(result["step_count"], result["N"])
        self.assertNotIn("steps", result)

    def test_initial_stop_at_equality(self):
        result = check({"knots": [[0, 0], ["2.02", 2]], "scale": "1/2"})
        self.assertEqual(result["step_count"], 0)
        self.assertEqual(result["terminal_interval"][0], result["R"]/4)
        self.assertEqual(result["status"], "inconclusive")

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            check({})
        for scale in (False, -1, 0, "1/2", 2, 10):
            with self.assertRaises(ValueError):
                check({"knots": [[1, 0], [8, 1]], "scale": scale})


if __name__ == "__main__":
    unittest.main()
