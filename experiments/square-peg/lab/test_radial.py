from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import unittest

from radial import Profile, check, chain, reflect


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

    def test_two_steps(self):
        data = example("transport")
        result = check(data)
        self.assertEqual(result["violating_step"], 2)
        self.assertEqual(result["steps"][-1]["required_if_square_free"], 13)
        data["knots"][-1:-1] = [["4.997",0],[5,13],["5.004",0]]
        self.assertEqual(check(data)["status"], "inconclusive")
        data["knots"][-3][1] = "12.99999"
        self.assertEqual(check(data)["violating_step"], 2)

    def test_angular_domain(self):
        with self.assertRaises(ValueError):
            reflect((1,2), (3,5))
        with self.assertRaises(ValueError):
            reflect((1,2), (2,3))
        with self.assertRaises(ValueError):
            list(chain((1,2), (3,4), 16, 0))

    def test_blocks(self):
        # Simulate the extreme initial choices in A10, including the smallest
        # allowed gap. No enumeration of an exponential partition is required.
        for n in (6, 8, 12, 24):
            w = F(1,2**(16*n))
            for r, a, b in itertools.product(
                    (2**(n*n), 2**((n-1)**2)+1),
                    (F(1),F("1.005")-w), (F("1.01"), F(3)-w)):
                steps = list(chain((a,a+w), (b,b+w), r, n))
                self.assertLessEqual(len(steps), 2*n*n)
                final = steps[-1][2]
                self.assertTrue(r <= 4*final[0] and final[1] <= r)
                for k,(i,j,out) in enumerate(steps):
                    base_i, base_j, _ = steps[k-k%n]
                    self.assertEqual(i, base_i)
                    gap = base_j[0]-base_i[1]
                    power = 2**(k%n+1)
                    self.assertEqual(out[0], i[1]+power*gap)
                    self.assertEqual(out[1], i[0]+power*(base_j[1]-base_i[0]))
                    self.assertLess((j[1]-j[0])**2, i[0]*out[0])


if __name__ == "__main__":
    unittest.main()
