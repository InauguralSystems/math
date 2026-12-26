"""Proof draft A72 / L95. Strict diagonal pieces and signed contacts."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import itinerary
import prism


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE/"examples"/"prism.json").read_text(encoding="utf-8"))


def counts(r):
    return sorted(tuple(row[k] for k in "xzy") for row in r["components"])


class PrismTests(unittest.TestCase):
    def test_component_exclusion(self):
        r = prism.check(DATA)
        self.assertEqual(r["winding"], 1)
        self.assertEqual(r["unbalanced"], [[0,"UPQ"], [2,"UPQ"]])
        self.assertEqual(r["components"][0]["swap"], 2)
        self.assertEqual(counts(r), [(0,0,-1)]+[(0,0,0)]*4+[(1,-1,1)])
        self.assertEqual(sum(sum(v) for v in counts(r)), 0)
        self.assertEqual(len(r["hits"]), 6)

    def test_complementary_gap(self):
        r = prism.check(dict(DATA, gap="2/5"))
        s = prism.check(dict(DATA, gap="3/5"))
        self.assertEqual(r["complementary_diagonal_hits"],
                         [v for v in s["hits"] if v["gap"] == "y"])
        self.assertTrue(any(a["y"] for a in r["components"]))
        for a in r["components"]:
            b = s["components"][a["swap"]]
            self.assertEqual(a["y"], -b["y"])
            self.assertEqual(b["swap"], a["component"])

    def test_independent_side_lists(self):
        for h in (F(7,19), F(1,2), F(4,9), F(5,9)):
            d = dict(DATA,gap=h)
            r, s = prism.check(d), itinerary.check(d)
            self.assertEqual(s["winding"], r["winding"])
            for corner, key in (("C","x"), ("D","z")):
                signed = [a["entry"] for a in s[corner]["crossings"]
                          if a["opposite_component"] is not None]
                self.assertEqual(sorted(signed),
                                 sorted(a["entry"] for a in r["hits"] if a["gap"] == key))

    def test_balanced_example(self):
        r = prism.check(dict(polygon=[[0,0],[7,0],[-1,3]],gap="7/19"))
        self.assertEqual(counts(r), [(0,0,0),(1,-1,0)])
        self.assertEqual(r["unbalanced"], [])
        self.assertEqual(r["fixed"], [])

    def test_clock_rotation_and_similarity(self):
        p = DATA["polygon"]
        r = prism.check(DATA)
        for j in (1,2,3):
            q = [[F(1-y,3), F(x,3)] for x,y in p[j:]+p[:j]]
            s = prism.check(dict(xy=q+[q[0]]))
            self.assertEqual(counts(s), counts(r))
            self.assertEqual(s["winding"], r["winding"])

    def test_diagonal_breakpoint(self):
        r = prism.check(dict(polygon=[[0,0],[7,0],[0,3]],gap="7/19"))
        self.assertFalse(r["regular"])
        self.assertIn("diagonal",r["reason"])
        self.assertNotIn("hits",r)
        self.assertEqual(len(r["components"]),4)

    def test_no_strict_diagonal(self):
        r = prism.check(dict(polygon=[[0,0],[1,0],[2,0],[2,2],[0,2]]))
        self.assertEqual(r["components"], [])

    def test_invalid(self):
        for d in [None, {}, dict(DATA, polygon=DATA["polygon"][::-1]),
                  *(dict(DATA, gap=g) for g in (0,1,"1/0",True,[],None))]:
            with self.subTest(data=d), self.assertRaises(ValueError):
                prism.check(d)

    def test_cli(self):
        for raw, code in ((json.dumps(DATA), 0), ("{}", 2), ("{", 2)):
            r = subprocess.run([sys.executable, "-B", str(HERE/"prism.py"), "-"],
                               input=raw, text=True, capture_output=True)
            self.assertEqual(r.returncode, code, r.stderr)
            if code == 0:
                self.assertEqual(json.loads(r.stdout)["status"], "Proof draft")


if __name__ == "__main__":
    unittest.main()
