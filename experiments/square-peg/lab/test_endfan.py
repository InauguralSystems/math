"""Proof draft A163. Changes of face while the sum stays fixed."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from endfan import _faces, check


class EndFanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((Path(__file__).parent/"examples"/"endfan.json").read_text())
        cls.rows = check(cls.data, True)["rows"]

    def test_seven_paths(self):
        self.assertEqual([r["square_degree"] for r in self.rows], [2, 0, 1, 1, 0, 0])
        for row in self.rows:
            self.assertEqual(len(row["probes"]), 7)
            for p in row["probes"]:
                self.assertEqual(p["first"]+p["last"], row["square_degree"])
                for side in ("first", "last"):
                    self.assertEqual(sum(h["sign"] for h in p[side+"_hits"]), p[side])

    def test_switch(self):
        p = self.rows[3]["probes"]
        self.assertEqual([(h["first"], h["last"]) for h in p[:2]], [(1, 0), (0, 1)])
        self.assertEqual([h["first"] for h in p[2:]], [1, 0, 1, 1, 1])

    def test_compensating_faces(self):
        p = self.rows[4]["probes"]
        self.assertEqual([h["first"] for h in p], [1, 0, 0, 0, 2, 1, 1])
        for h in p:
            self.assertEqual(h["first"], -h["last"])

    def test_outward_tilts(self):
        rows = check(self.data, True, [F(1, 8), F(1), F(8)])["rows"]
        self.assertEqual([r["square_degree"] for r in rows], [2, 0, 1, 1, 0, 0])
        for row in rows:
            self.assertEqual(len(row["probes"]), 3)
            for p in row["probes"]:
                self.assertEqual(p["first"]+p["last"], row["square_degree"])
                for side in ("first", "last"):
                    self.assertEqual(sum(h["sign"] for h in p[side+"_hits"]), p[side])
        self.assertEqual([(p["first"], p["last"]) for p in rows[0]["probes"]],
                         [(1, 1), (1, 1), (0, 2)])
        self.assertEqual([p["hits"] for p in rows[4]["probes"]], [[2, 2], [0, 2], [2, 2]])

    def test_invalid_tilt(self):
        for k in [0, -1, 0.25]:
            with self.assertRaisesRegex(ValueError, "positive rational"):
                check(self.data, tilts=[k])

    def test_wrap(self):
        p = [tuple(map(F, z)) for z in self.data["polygon"]]
        first, last = _faces(p+p[:1], F(3, 10), F(1, 10))
        self.assertEqual(len(first), 7)
        self.assertEqual(first[-1][:2], (0, 6))
        self.assertEqual(last[0][:2], (0, 6))
        self.assertEqual({v[2] for v in first}, {last[0][2]})
        self.assertEqual(len({v[3] for v in last}), 1)

    def test_mirror(self):
        p = [[x, -y] for x, y in self.data["polygon"][::-1]]
        a, b = self.data["arcs"][3]
        result = check(dict(self.data, polygon=p, arcs=[[str(5-F(b)), str(5-F(a))]]))
        probes = result["rows"][0]["probes"]
        for i, j in enumerate([1, 0, 6, 5, 4, 3, 2]):
            h = self.rows[3]["probes"][j]
            self.assertEqual(probes[i]["hits"], h["hits"][::-1])
            self.assertEqual(probes[i]["first"], h["last"])


if __name__ == "__main__":
    unittest.main()
