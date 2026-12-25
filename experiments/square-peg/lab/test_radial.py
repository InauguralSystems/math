from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from radial import Profile, check


def example(name):
    path = Path(__file__).parent/"examples"/(name+".json")
    return json.loads(path.read_text(), parse_float=F)


class RadialTests(unittest.TestCase):
    def test_threshold(self):
        data = example("burst")
        self.assertEqual(check(data)["status"], "certified")
        data["knots"][2][1] = "417.9999"
        self.assertEqual(check(data)["status"], "inconclusive")

    def test_tail(self):
        data = example("burst")
        data["knots"].pop(0)
        with self.assertRaises(ValueError):
            check(data)
        data["extends_to_zero"] = True
        self.assertTrue(check(data)["requires_extension"])
        data["burst"] = [1,"1.010001"]
        with self.assertRaises(ValueError):
            check(data)

    def test_reversals(self):
        p = Profile([[0,1],[1,-9],[2,5],[3,-12]])
        self.assertEqual(p.oscillation((F(1,2),F(5,2))), 14)
        self.assertEqual(p.oscillation((F(1,4), F(3,4))), 5)
        self.assertEqual(p.oscillation((1,3)), 17)
        with self.assertRaises(ValueError):
            p.oscillation((1,4))


if __name__ == "__main__":
    unittest.main()
