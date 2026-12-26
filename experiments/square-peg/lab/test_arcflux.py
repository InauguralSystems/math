"""Proof draft A156. Signed endpoint effects, cancellation and moving cuts."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from arcflux import check
from fourgood import _corrections
from itinerary import Irregular


class ArcFluxTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"arcflux.json").read_text())
        cls.rows = check(cls.data, True)["rows"]

    def test_endpoint_correction(self):
        a, b, c, d = self.rows[0]["readings"]
        self.assertEqual((a["fixed_gap"], a["squares"], a["end_degree"]), (0, 1, -1))
        self.assertEqual((b["fixed_gap"], b["squares"], b["start_degree"]), (1, 0, -1))
        self.assertEqual((c["correction"], d["correction"]), (0, 0))

    def test_cancellation(self):
        a, b, c, d = self.rows[2]["readings"]
        self.assertEqual(sorted(a["square_signs"]), [-1, 1])
        self.assertEqual(sorted(h["sign"] for h in b["start_hits"]), [-1, 1])
        self.assertEqual(c["gap_signs"], [1])
        for row in self.rows:
            self.assertEqual(sum(r["correction"] for r in row["readings"]), 0)

    def test_subdivision(self):
        for cut in ["71/50", "36/25", "149/100"]:
            data = dict(self.data, gaps=["23/10"], anchors=["1/2", cut, "31/20", "7/2"])
            a, b = check(data)["rows"][0]["readings"][:2]
            self.assertEqual(a["fixed_gap"]+b["fixed_gap"], 1)
            self.assertEqual(a["squares"]+b["squares"], 1)
            self.assertEqual(a["end_degree"], b["start_degree"])

    def test_square_at_cut(self):
        p = [tuple(map(F, z)) for z in self.data["polygon"]]
        p.append(p[0])
        orbits = _corrections(self.data, p)
        g, s = min((a["gap"], o["times"][(i+1) % 4])
                   for o in orbits for i, a in enumerate(o["labels"]))
        with self.assertRaises(Irregular):
            check(dict(self.data, gaps=[str(g)]))
        with self.assertRaises(Irregular):
            check(dict(self.data, anchors=["1/2", str(s)]))
        eps = F(1, 10**18)
        data = dict(self.data, gaps=[str(g-eps), str(g+eps)])
        before, after = check(data)["rows"]
        self.assertEqual(sum(r["squares"] for r in before["readings"]), 0)
        self.assertEqual(sum(r["squares"] for r in after["readings"]), 1)

    def test_invalid(self):
        for anchors in ([], ["1/3"], [1, 2], ["1/3", "1/3"], ["2/3", "1/3"]):
            with self.assertRaises(ValueError):
                check(dict(self.data, anchors=anchors))
        with self.assertRaises(ValueError):
            check(dict(self.data, gaps=[3]))


if __name__ == "__main__":
    unittest.main()
