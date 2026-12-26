"""Proof draft A81 / L104."""
import json
from pathlib import Path
import unittest

from route import _steps, check


class ThreeSupports(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent / "examples/route.json").read_text())

    def test_path(self):
        marks = [1, 2, 4]
        steps = list(_steps(6, marks))
        self.assertEqual(len(steps), 12)
        v, w = 1, 2
        for j, s, t, ds, dt in steps:
            self.assertEqual((v, w), (s, t))
            self.assertTrue(s < t < s+6)
            self.assertEqual(ds+dt, 1)
            self.assertIn((s if dt else t) % 6, marks)
            v, w = s+ds, t+dt
        self.assertEqual((v, w), (7, 8))

    def test_example(self):
        out = check(self.data)
        self.assertTrue(out["regular"])
        self.assertEqual((out["S"], out["D"]), (0, 1))
        self.assertFalse(out["parity_equal"])
        self.assertEqual(out["bad_right"], dict(x=0, z=0, y=1))

    def test_control_parities(self):
        for poly, marks, pair in [
                (self.data["polygon"], [1, 2, 3], (0, 0)),
                ([[10, 2], [5, 3], [9, 5], [0, 12], [0, 5], [1, 1]], [0, 2, 3], (1, 0)),
                ([[3, 12], [9, 2], [9, 0], [18, 0], [0, 19], [15, 1]], [0, 2, 4], (1, 1))]:
            out = check(dict(polygon=poly, supports=marks))
            self.assertEqual((out["S"] % 2, out["D"] % 2), pair)
            self.assertEqual(out["parity_equal"], pair[0] == pair[1])

    def test_degenerate_contact(self):
        out = check(dict(polygon=[[0, 0], [1, 0], [1, 1], [0, 1]], supports=[0, 1, 2]))
        self.assertFalse(out["regular"])
        self.assertNotIn("parity_equal", out)

    def test_invalid_supports(self):
        for marks in ([1, 2], [0, 1, 2], [1, 2, 2], [1, 2, 6], [True, 2, 4]):
            with self.assertRaises(ValueError):
                check(dict(self.data, supports=marks))


if __name__ == "__main__":
    unittest.main()
