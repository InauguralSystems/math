"""Proof draft A88 / L111. Controls for the two farthest-vertex loops."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from farthest import _at, _corners, _squared, check


EXAMPLE = json.loads((Path(__file__).parent / "examples/farthest.json").read_text())
BACKWARD = [[3, 0], [10, 10], [0, 5], [-2, 2], [-9, 0], [-3, -3], [0, -7], [9, -9]]


class FarthestTest(unittest.TestCase):
    def test_unequal_odd_windings(self):
        d = check(EXAMPLE, witness=True)
        self.assertEqual(d["reason"], "unequal_windings")
        self.assertEqual(d["windings"], {"plus": 1, "minus": -1})
        self.assertEqual([e["pivot_time"] for e in d["events"]],
                         [0, F(149, 344), F(295, 78), F(76, 15), F(971, 190)])
        last = d["events"][-1]
        self.assertEqual(last["plus"]["runs"][0]["contacts"], "CD")
        self.assertEqual(last["minus"]["runs"][0]["contacts"], "DC")
        self.assertEqual(last["minimum_squared"], F(2920681, 72200))
        self.assertEqual(last["minimizing_time"], F(8003, 3800))
        self.assertEqual(d["side_lower_bound_squared"], F(512, 73))
        self.assertGreaterEqual(F(d["witness"]["side_squared"]), F(512, 73))

    def test_farthest_envelope_and_pivot_avoidance(self):
        for polygon in (EXAMPLE["polygon"], BACKWARD):
            d = check(dict(polygon=polygon))
            poly = polygon+[polygon[0]]
            n = len(polygon)
            for leg in d["legs"]:
                a, b = leg["interval"]
                for t in (a, (a+b)/2, b):
                    p = _at(poly, t)
                    values = [_squared(p, q) for q in polygon]
                    self.assertEqual(values[leg["vertex"]], max(values))
                    if a < t < b:
                        self.assertEqual(values.index(max(values)), leg["vertex"])
            for e in d["events"]:
                time_to_pivot = ((e["pivot_time"]-e["old"])*e["direction"]) % n
                self.assertGreater(time_to_pivot, e["length"])
                self.assertEqual(e["enters_inner_disk"], 2*e["minimum_squared"] < e["radius_squared"])
            self.assertEqual(sum(e["direction"]*e["length"] for e in d["events"]), n)

    def test_backwards_nonvertex_pivot(self):
        d = check(dict(polygon=BACKWARD))
        e = d["events"][-1]
        self.assertEqual((e["pivot_time"], e["direction"]), (F(379, 48), -1))
        run, = e["plus"]["runs"]
        self.assertEqual(run["interval"], [F(127, 48), F(223, 96)])
        self.assertEqual((run["contacts"], run["weight"]), ("CD", 1))
        self.assertEqual(d["events"][0]["plus"]["runs"][0]["weight"], 0)
        self.assertEqual(d["windings"], {"plus": 1, "minus": 0})

    def test_tie_on_whole_edge(self):
        p = [[-10, 0], [-1, -2], [0, -2], [0, -1], [1, -2], [10, 0], [0, 6]]
        d = check(dict(polygon=p))
        self.assertEqual(d["legs"][2], dict(interval=[2, 3], vertex=0, ties=[0, 5]))
        self.assertEqual([e["pivot_time"] for e in d["events"]], [2, 6])

    def test_three_way_tie_and_exact_hits(self):
        p = [[0, 0], [3, 0], [0, 3]]
        d = check(dict(polygon=p))
        self.assertEqual(d["reason"], "square_on_switch")
        e = d["events"][1]
        self.assertEqual(e["ties"], [0, 1, 2])
        self.assertEqual((e["old"], e["new"]), (2, 1))
        self.assertFalse(e["enters_inner_disk"])  # Contacts exactly at the threshold.
        for key in ("plus", "minus"):
            self.assertIsNone(d["windings"][key])
            hit, = e[key]["hits"]
            sq = hit["square"]
            self.assertEqual(sq["side_squared"], F(9, 4))
            self.assertEqual(sq["vertices"], [_at(p+[p[0]], t) for t in sq["times"]])
            a, b, c, z = sq["vertices"]
            self.assertEqual(_corners(a, b, 1), (z, c))

    def test_continuous_square_interval(self):
        p = [[0, 0], [1, -1], [4, 0], [2, 0], [1, 0], [2, 1],
             [2, 2], [1, 1], [0, 4], [0, 2], [0, 1]]
        d = check(dict(polygon=p))
        hit, = d["events"][0]["plus"]["hits"]
        self.assertEqual(hit["interval"], [3, 4])
        self.assertEqual(hit["square"]["times"], [0, 3, 6, 9])
        self.assertEqual(hit["square"]["side_squared"], 4)

    def test_even_total_and_rational_scaling(self):
        p = [[0, 0], ["5/3", 0], ["5/3", 1], [0, 1], [0, 0]]
        d = check(dict(xy=p), witness=True)
        self.assertEqual(d["reason"], "even_winding")
        self.assertEqual(d["windings"], {"plus": 0, "minus": 0})
        self.assertEqual(d["eta_laps"], F(1, 4))
        self.assertEqual(F(d["witness"]["side_squared"]), 1)

    def test_inconclusive(self):
        p = [[7, 0], [8, 8], [0, 1], [-6, 6], [-3, 0], [-12, -12], [0, -2], [4, -4]]
        d = check(dict(polygon=p), witness=True)
        self.assertEqual(d["reason"], "inconclusive")
        self.assertEqual(d["windings"], {"plus": 1, "minus": 1})
        self.assertNotIn("side_lower_bound_squared", d)
        self.assertNotIn("witness", d)

    def test_validation(self):
        for p in [BACKWARD[::-1], [[0, 0], [1, 1], [1, 0], [0, 1]],
                  [[0, 0], [5, 0], [2, 0], [3, 7]]]:
            with self.assertRaises(ValueError):
                check(dict(polygon=p))


if __name__ == "__main__":
    unittest.main()
