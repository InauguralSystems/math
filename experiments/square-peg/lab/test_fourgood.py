"""Proof draft A152. Square labels, gap crossings and the two area corrections."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from fourgood import check
from itinerary import Irregular


class FourGoodTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"fourgood.json").read_text())
        cls.out = check(cls.data, True)

    def test_signed_splits(self):
        self.assertEqual(self.out["all_good_orbits"], 7)
        rows = self.out["readings"]
        self.assertEqual([z["labels"] for z in rows], [0, 1, 5, 7, 15, 25])
        self.assertEqual([z["square_degree"] for z in rows], [0]+[1]*5)
        for r, rem in zip(rows, [0, 0, 0, 0, 1, 1]):
            for p in r["probes"]:
                self.assertEqual(p["remainder"], rem)
                self.assertEqual(-sum(p["signs"]), r["square_degree"])
                self.assertEqual(p["Y"]+rem, r["side"])

    def test_orbit_counts(self):
        self.assertEqual(self.out["half_bound"], F(27067817529, 1107145))
        self.assertEqual([r["predicted_degree"] for r in self.out["areas"]], [0, 1, 0])
        self.assertEqual([r["larger_orbits"] for r in self.out["areas"]], [7, 6, 5])
        for orbit in self.out["orbits"]:
            self.assertEqual(sum(l["gap"] for l in orbit["labels"]), 18)
            self.assertEqual(sum(l["sign"] for l in orbit["labels"]), 0)

    def test_spread_square(self):
        data = dict(polygon=[[6, 0], [0, 5], [-6, 0], [1, -4]], areas=[10, 40],
                    directions=[[0, 1]], gaps=["17/10"])
        out = check(data)
        self.assertEqual(out["all_good_orbits"], 1)
        a, b = out["areas"]
        self.assertEqual((a["larger_orbits"], a["spread_orbits"]), (1, 0))
        self.assertEqual((b["larger_orbits"], b["spread_orbits"]), (0, 1))
        self.assertEqual(b["predicted_degree"], 0)

    def test_two_sides_of_first_gap(self):
        label = min((a for orbit in self.out["orbits"] for a in orbit["labels"]),
                    key=lambda a: a["gap"])
        eps = F(1, 10**30)
        data = dict(self.data, directions=[[0, 1]], gaps=[
            str(label["gap"]-eps), str(label["gap"]+eps)])
        a, b = check(data)["readings"]
        self.assertEqual(b["square_degree"]-a["square_degree"], label["sign"])
        with self.assertRaises(Irregular):
            check(dict(data, gaps=[str(label["gap"])]))

    def test_area_boundary(self):
        area = min(o["area"] for o in self.out["orbits"])
        eps = F(1, 10**30)
        data = dict(self.data, directions=[[0, 1]], gaps=[3])
        a, b = check(dict(data, areas=[str(area-eps), str(area+eps)]))["areas"]
        self.assertEqual((a["short_spans"], b["short_spans"]), (0, 1))
        with self.assertRaises(Irregular):
            check(dict(data, areas=[str(area)]))
        for val in ([], [True], [str(self.out["half_bound"])], ["1/0"], [-1]):
            with self.assertRaises(ValueError):
                check(dict(data, areas=val))


if __name__ == "__main__":
    unittest.main()
