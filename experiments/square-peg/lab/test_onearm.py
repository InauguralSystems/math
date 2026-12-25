"""Proof draft A91 / L114. Vertex tests, exact blockers and square samples."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from itinerary import _at
from onearm import check
from split import _plus, _rot, _side, sub


EXAMPLE = json.loads((Path(__file__).parent / "examples/onearm.json").read_text())
STRONGER = [[0, 0], [2, -1], [3, -4], [4, -4], [4, 5], [2, 1]]


class OneArmTest(unittest.TestCase):
    def test_no_global_sector(self):
        d = check(EXAMPLE, witness=True)
        self.assertTrue(d["passes"])
        self.assertEqual(d["quarter_turn_marks"], [0, 3])
        self.assertEqual(d["passing_marks"], [0, 3])
        sector = d["vertices"][0]["right_sector"]
        self.assertFalse(sector["passes"])
        self.assertEqual(sector["vertex_pair"], [1, 3])
        self.assertEqual(sector["min_dot"], "-3")
        self.assertEqual(F(d["witness"]["side_squared"]), F(53, 36))

    def test_full_condition_passes_when_quarter_turn_fails(self):
        d = check(dict(polygon=STRONGER))
        self.assertTrue(d["passes"])
        self.assertEqual(d["passing_marks"], [0, 4])
        self.assertEqual(d["quarter_turn_marks"], [4])
        mark = d["vertices"][0]
        self.assertEqual(mark["incident_blockers"], [])
        hit = mark["quarter_turn_blocker"]
        self.assertEqual(hit["q_time"], F(8, 5))
        self.assertEqual(hit["rotated_time"], F(23, 5))
        self.assertGreater(hit["q"][0]+hit["rotated"][0], 4)

    def test_exact_blockers_both_signs(self):
        for p in [EXAMPLE["polygon"], STRONGER]:
            d = check(dict(polygon=p))
            poly = p+p[:1]
            for row in d["vertices"]:
                i = row["vertex"]
                if not row["quarter_turn_clear"]:
                    hit = row["quarter_turn_blocker"]
                    self.assertNotEqual(i, hit["q_time"])
                    self.assertEqual(hit["q"], _at(poly, hit["q_time"]))
                    self.assertEqual(hit["rotated"], _at(poly, hit["rotated_time"]))
                    self.assertEqual(_plus(p[i], _rot(sub(hit["q"], p[i]))), hit["rotated"])
                self.assertEqual(row["all_incident_excluded"], not row["incident_blockers"])
                for b in row["incident_blockers"]:
                    self.assertNotEqual(i, b["q_time"])
                    self.assertEqual(b["q"], _at(poly, b["q_time"]))
                    shift = _rot(sub(b["q"], p[i]), b["sign"])
                    self.assertEqual(b["u"], _plus(p[i], shift))
                    self.assertEqual(b["v"], _plus(b["q"], shift))
                    for name in ("u", "v"):
                        status = _side(poly, b[name])
                        self.assertGreaterEqual(status, 0)
                        self.assertEqual(b[name+"_location"], "inside" if status else "boundary")

    def test_overlaps_and_boundary_square(self):
        d = check(dict(polygon=[[0, 0], [4, 0], [4, 3], [0, 3]]))
        self.assertFalse(d["passes"])
        self.assertEqual(d["quarter_turn_marks"], [])
        row = d["vertices"][0]
        self.assertTrue(row["right_sector"]["passes"])
        self.assertEqual([v["sign"] for v in row["incident_blockers"]], [1, -1])
        self.assertEqual(row["square_at_vertex"]["times"], [0, F(3, 4), F(9, 4), 3])
        self.assertEqual(row["square_at_vertex"]["side_squared"], 9)

    def test_clockwise_closed_and_rational(self):
        p = [["%d/2" % x, "%d/2" % y] for x, y in EXAMPLE["polygon"][::-1]]
        d = check(dict(xy=p+p[:1]), witness=True)
        self.assertEqual(d["polygon_orientation"], "cw")
        self.assertEqual(d["passing_marks"], [1, 4])
        self.assertEqual(d["quarter_turn_marks"], [1, 4])
        self.assertGreater(F(d["witness"]["side_squared"]), 0)

    def test_zero_contact_at_mark_is_ignored(self):
        d = check(dict(polygon=[[0, 0], [4, 0], [2, 3]]))
        self.assertEqual(d["quarter_turn_marks"], [0, 1, 2])
        self.assertEqual(d["passing_marks"], [0, 1, 2])

    def test_polygon_validation(self):
        for p in [[[0, 0], [5, 5], [0, 5], [5, 0]],
                  [[0, 0], [3, 0], [2, 0], [1, 4]], [[0, 0], [0, 0], [2, 0], [0, 2]]]:
            with self.assertRaises(ValueError):
                check(dict(polygon=p))


if __name__ == "__main__":
    unittest.main()
