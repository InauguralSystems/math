"""Proof draft A94 / L117. Signed arm counts and degenerate controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import armdegree as ad


HERE = Path(__file__).resolve().parent
DEMO = json.loads((HERE / "examples/armdegree.json").read_text(encoding="utf-8"))


class ArmDegreeTests(unittest.TestCase):
    def test_signed_cross_and_two_opposite_pieces(self):
        r = ad.check(DEMO, witness=True)
        self.assertEqual((r["total"], r["parity"], r["reason"]), (-2, 0, "even_total"))
        a, b = r["rows"]
        self.assertEqual((a["same"], a["cross"], a["exchange"]), (0, -1, -2))
        self.assertEqual(b["exchange"], 0)
        self.assertEqual(a["parts"]["II"]["pieces"], [1, -1])
        self.assertEqual(a["parts"]["IJ"]["pieces"], [-1, 0])
        self.assertEqual(a["radius_squared"], F(1, 13))
        self.assertEqual(F(r["witness"]["side_squared"]), F(360, 2209))

    def test_independent_transverse_cross(self):
        # At the unique IJ contact in the demo U lies on edge 1 or 2.
        # Solve the edge equations directly and check the (u,q) sign.
        p = [tuple(map(F, z)) for z in DEMO["polygon"]]
        p.append(p[0])
        a = p[1]
        hits = []
        for i in (1, 2):
            for j in (3, 4, 0):
                col = ad.sub(p[i+1], p[i])
                row = ad.split._rot(ad.sub(p[j+1], p[j]), -1)
                rhs = ad.sub(ad.split._rot(ad.sub(p[j], a)), ad.sub(p[i], a))
                det = ad.cross(col, row)
                if not det:
                    continue
                u, q = ad.cross(rhs, row)/det, ad.cross(col, rhs)/det
                if not (0 < u < 1 and 0 < q < 1):
                    continue
                last = ad.split._plus(ad.split._mix(p[i], p[i+1], u),
                                      ad.sub(ad.split._mix(p[j], p[j+1], q), a))
                if ad.split._side(p, last) == 1:
                    hits.append(1 if det > 0 else -1)
        self.assertEqual(hits, [-1])
        self.assertEqual(ad.check(DEMO)["rows"][0]["cross"], sum(hits))

    def test_mark_order_reflection_and_scaling(self):
        old = ad.check(DEMO)
        self.assertEqual(ad.check(dict(DEMO, marks=[3, 1]))["rows"], old["rows"][::-1])
        p = DEMO["polygon"]
        scaled = [[F(x, 7), F(-y, 7)] for x, y in p[:1]+p[:0:-1]]
        new = ad.check(dict(xy=scaled, marks=[4, 2]))
        self.assertEqual(new["total"], old["total"])
        for a, b in zip(old["rows"], new["rows"]):
            self.assertEqual(a["radius_squared"], 49*b["radius_squared"])
            for i, j in (("II", "JJ"), ("JJ", "II"), ("IJ", "IJ"), ("JI", "JI")):
                self.assertEqual(a["parts"][i]["degree"], b["parts"][j]["degree"])

    def test_matching_opposite_degree_cancels(self):
        p = [[5, 15], [0, 4], [6, 6], [0, 2], [14, 6]]
        r = ad.check(dict(xy=p, marks=[1, 3]))
        a = r["rows"][0]
        self.assertEqual([a["parts"][k]["degree"] for k in ("II", "JJ", "IJ", "JI")],
                         [1, 1, -1, -1])
        self.assertEqual((a["same"], a["exchange"]), (2, 0))

    def test_odd_and_exterior_controls(self):
        odd = ad.check(dict(DEMO, marks=[0, 1]))
        self.assertEqual((odd["total"], odd["limitation"]), (-1, "odd_total"))
        reflex = ad.check(dict(DEMO, marks=[0, 2]))
        self.assertEqual((reflex["total"], reflex["limitation"]), (0, "exterior_ray"))
        self.assertEqual(odd["reason"], reflex["reason"])
        self.assertEqual(odd["reason"], "inconclusive")

    def test_angle_threshold(self):
        for j, passes in [((0, 1), True), ((-1, 0), True), ((-3, -2), True),
                          ((-1, -1), False), ((-2, -3), False), ((0, -1), False)]:
            with self.subTest(j=j):
                self.assertEqual(ad._exterior_ray((1, 0), j), passes)

    def test_unused_family_to_pivot(self):
        p = [[0, 0], [1, 0], [5, 1], [4, 4], [0, 2]]
        r = ad.check(dict(xy=p, marks=[0, 2]))
        a = r["rows"][0]
        self.assertEqual(a["parts"]["JI"], dict(degree=None, reason="contacts_to_pivot"))
        self.assertEqual((a["exchange"], r["reason"]), (0, "even_total"))

    def test_overlap_away_from_pivot(self):
        # Every 2 <= t <= 3 gives Q=(t,0), U=(0,t), R=(t,t) interior.
        p = [[0, 0], [1, -1], [2, 0], [3, 0], [5, 2], [5, 5],
             [1, 4], [0, 3], [0, 2], [-1, 1]]
        r = ad.check(dict(xy=p, marks=[0, 5]))
        self.assertEqual(r["rows"][0]["parts"]["JI"]["degree"], 1)

    def test_marked_square_on_coincident_rays(self):
        p = [[0, 0], [1, 0], [1, 1], [0, 1]]
        r = ad.check(dict(polygon=p+[p[0]]))
        self.assertEqual(r["choice"], "diameter")
        self.assertEqual(r["reason"], "marked_square")
        self.assertEqual(r["square"], list(map(tuple, p)))
        self.assertIsNone(r["rows"][0]["parts"]["JI"]["degree"])

    def test_fractional_times(self):
        p = [[0, 0], [7, 0], [5, 3]]
        r = ad.check(dict(xy=p, marks=[0, "3/2"]))
        self.assertEqual(r["rows"][1]["point"], (6, F(3, 2)))
        self.assertTrue(r["rows"][1]["exterior_ray"])
        self.assertEqual(r["reason"], "even_total")
        sq = ad.check(dict(xy=p, marks=["1/2", "3/2"]))
        self.assertEqual(sq["reason"], "marked_square")
        self.assertEqual(sq["square"][0], (F(7, 2), 0))

    def test_invalid(self):
        for marks in ([1, 1], [0, True], [0, None], [0, 2, 3], [-1, 0], [0, 5]):
            with self.subTest(marks=marks), self.assertRaises(ValueError):
                ad.check(dict(DEMO, marks=marks))
        with self.assertRaisesRegex(ValueError, "exclusion"):
            ad.check(dict(xy=[[0, 0], [1, 0], [1, 1], [0, 1]], marks=[0, 1]))
        with self.assertRaisesRegex(ValueError, "counterclockwise"):
            ad.check(dict(DEMO, polygon=DEMO["polygon"][::-1]))
        with self.assertRaises(ValueError):
            ad.check(dict(xy=[[0, 0], [1, 1], [0, 1], [1, 0]]))

    def test_cli(self):
        for raw, code in ((json.dumps(DEMO), 0), ("{}", 2), ("{", 2)):
            p = subprocess.run([sys.executable, "-B", str(HERE/"armdegree.py"), "-", "--witness"],
                               input=raw, text=True, capture_output=True)
            self.assertEqual(p.returncode, code, p.stderr)
            if not code:
                result = json.loads(p.stdout)
                self.assertEqual(result["status"], "Proof draft")
                self.assertEqual(result["total"], -2)
                self.assertIn("witness", result)


if __name__ == "__main__":
    unittest.main()
