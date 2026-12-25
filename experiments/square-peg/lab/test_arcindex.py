"""Proof draft A84 / L107."""
from itertools import product
import json
from pathlib import Path
import unittest

import arcindex as a


class ArcWinding(unittest.TestCase):
    def test_degree_prediction(self):
        r = a.check(json.loads((Path(__file__).parent/"examples/arcindex.json").read_text()))
        self.assertEqual(r["sampled_orbits"], 15)
        self.assertEqual(r["winding_orbits"], 5)
        self.assertEqual(sorted(w["winding"] for w in r["samples"]), [-1, -1, 1, 1, 1])
        self.assertTrue(r["parity_verified"])

    def test_side_characterization(self):
        def positive(row, n):
            k = n//2
            for j in range(4):
                x, y, z, w = row[j:]+row[:j]
                h = (y-x) % n
                if 0 < h <= k and all(k < (v-x) % n <= k+h for v in (z, w)):
                    return True
            return False
        for n in (3, 5, 7, 9):
            for row in product(range(n), repeat=4):
                value = a._winding(row, n)
                self.assertEqual(value == 1, positive(row, n))
                self.assertEqual(-value, a._winding(row[::-1], n))

    def test_split_choice(self):
        r = a.check(dict(polygon=[[0, 0], [7, 0], [5, 3]]))
        self.assertIn("split_witness", r)
        self.assertEqual(abs(r["split_witness"]["winding"]), 1)
        self.assertIsNone(r["split_sum_mod_two"])

    def test_five(self):
        r = a.check(dict(polygon=[[0, 0], [6, 0], [8, 4], [4, 7], [-1, 4]],
                         marks=[0, 1, 2, 3, 4]))
        self.assertTrue(r["samples"])

    def test_continuum_control(self):
        r = a.check(dict(polygon=[[0, 0], [6, 0], [6, 1], [0, 1]]))
        self.assertFalse(r["transverse"])
        self.assertNotIn("parity_verified", r)


if __name__ == "__main__":
    unittest.main()
