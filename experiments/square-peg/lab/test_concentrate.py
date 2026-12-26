"""Proof draft A13. Exact tests for both stopping rules and the scale bounds."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from concentrate import check, depth
from crossings import check as narrow


def sample():
    path = Path(__file__).parent / "examples" / "concentrate.json"
    return json.loads(path.read_text(), parse_float=F)


class ConcentrationTests(unittest.TestCase):
    def test_narrow(self):
        data = sample()
        self.assertEqual(narrow(dict(data, burst=[1, "1.01"]))["status"], "inconclusive")
        out = check(data)
        self.assertEqual(out["status"], "certified")
        self.assertEqual(out["comparison"]["test"], "A12")
        self.assertEqual(out["retained"][-1], [1, F(409601, 409600), 400])
        self.assertEqual(out["high_above"], 400)

    def test_transport(self):
        out = check({"scale": 1, "knots": [[0,0], [1,0], ["1.001",500],
                     ["1.002",0], ["1.009",500], ["1.01",0], [5,0]]})
        end = out["comparison"]
        self.assertEqual(end["test"], "A11 transport")
        self.assertEqual(end["image"], (F(813, 800), F(51, 50)))
        self.assertEqual((end["required"], end["actual"]), (496, 0))
        self.assertEqual(out["status"], "certified")

    def test_transport_multiple_steps(self):
        out = check({"scale": 1, "knots": [[0,0], [1,0], ["1.001",500],
                     ["1.00125",0], ["1.0025",0], ["1.003",500], ["1.00375",0],
                     ["1.0075",498], [5,498]]})
        end = out["comparison"]
        self.assertEqual(end["step"], 2)
        self.assertEqual((end["required"], end["actual"]), (494, 166))

    def test_adjacent(self):
        out = check({"scale": 1, "knots": [[0,0], [1,0], ["1.00125",500],
                     ["1.0025",0], [5,0]]})
        self.assertEqual(out["retained"][1], [1, F(401,400), 500])

    def test_depth_and_constant_control(self):
        for n in (4, 10, 1024):
            b = F(2**n)
            self.assertEqual(depth(b), 40+3*n)
            self.assertEqual(depth(b+F(1, b)), 43+3*n)
        out = check({"scale": 1, "knots": [[0,0], [5,0]]})
        self.assertEqual(out["status"], "inconclusive")
        a, b, _ = out["retained"][-1]
        self.assertLessEqual(b-a, F(1, 2**out["m"]))
        self.assertTrue(out["comparison"]["narrow"])

    def test_bad_scale(self):
        for scale in (0, -1, True, "1.25"):
            with self.assertRaises(ValueError):
                check(dict(sample(), scale=scale))


if __name__ == "__main__":
    unittest.main()
