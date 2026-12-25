from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from returns import check, first_hit, max_return, oscillation, vertices


def sample():
    path = Path(__file__).parent/"examples"/"returns.json"
    return json.loads(path.read_text(), parse_float=F)


class ReturnsTests(unittest.TestCase):
    def test_crossing(self):
        result = check(sample())
        self.assertEqual(result["C"], F(3,20))
        self.assertEqual(result["maximizing_times"], (F(5,2), 4))
        self.assertEqual(result["squared_radius_variation"], F(2501,500))
        self.assertEqual(result["H_must_exceed"], F(1659,5))
        self.assertEqual(result["status"], "certified")

    def test_threshold(self):
        data = {"knots":[[0,0],[1,0],["1.01",0],[5,0]],"burst":[1,"1.01"]}
        boundary = check(data)["H_must_exceed"]
        for change, status in [(0,"inconclusive"),(F(1,1000),"certified")]:
            data["knots"][2][1] = data["knots"][3][1] = boundary+change
            self.assertEqual(check(data)["status"], status)

    def test_cutoff_and_ties(self):
        knots = [(0,0),(1,0),(1,10),(F(1,3),-20),(2,-20)]
        self.assertEqual(max_return(knots,F(1,2))[0], 30)
        self.assertEqual(max_return(knots,F(3,2))[0], 0)
        self.assertEqual(max_return(knots[:3],1)[0], 10)
        self.assertEqual(first_hit(knots,F(1)), (1,0))
        self.assertEqual(oscillation(knots,F(1),F(2)),30)

    def test_point_polytope(self):
        constraints = [(1,0,1),(0,1,2),(-1,-1,-3)]
        self.assertEqual(set(vertices(constraints)), {(1,2)})

    def test_bad_domain(self):
        data = sample()
        data["knots"][-1][0] = 4
        with self.assertRaises(ValueError):
            check(data)
        with self.assertRaises(ValueError):
            check(dict(sample(),knots=[[0,0],[0,1],[5,1]]))


if __name__ == "__main__":
    unittest.main()
