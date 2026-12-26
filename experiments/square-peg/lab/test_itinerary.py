"""Proof draft A68 / L91. Boundary itineraries and observer projections."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from itinerary import check, _word


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE/"examples"/"itinerary.json").read_text(encoding="utf-8"))


class ItineraryTests(unittest.TestCase):
    def test_word_retains_backtracking(self):
        r = check(DATA)
        self.assertEqual(r["winding"], 1)
        self.assertEqual(len(r["word"]), 8)
        self.assertEqual([h["component"] for h in r["C"]["crossings"]], [0,0,1,0])
        self.assertEqual([h["component"] for h in r["D"]["crossings"]], [0,0,0,1])
        self.assertEqual(r["C"]["components"][0],
                         dict(component=0, degree=-1, inside=1, outside=-2))
        self.assertEqual(r["D"]["inside_total"], -1)
        self.assertEqual([x[:3] for x in r["word"] if x[2] is not None],
                         [["C",0,1],["D",0,1]])

    def test_cycle_survives_winding_change(self):
        for gap, winding in (("7/19",1), ("13/19",0), ("17/19",0)):
            r = check(dict(DATA, gap=gap))
            self.assertEqual(r["winding"], winding)
            for z in "CD":
                self.assertEqual(r[z]["cycle"], [0,1])

    def test_four_components(self):
        r = check(dict(DATA, polygon=[[0,0],[7,0],[-4,1]]))
        self.assertEqual(r["C"]["cycle"], [0,1,2,3])
        self.assertEqual(r["D"]["cycle"], [0,1,3,2])
        self.assertEqual(r["winding"], 2)
        self.assertEqual(len(r["word"]), 8)

    def test_empty_cycles(self):
        p = [[0,0],[8,1],[8,7],[5,3],[0,6]]
        r = check(dict(DATA, polygon=p))
        self.assertEqual(r["winding"], 2)
        for z in "CD":
            self.assertEqual(r[z]["cycle"], [])
        scaled = [[F(x,5)+2, F(y,5)-1] for x,y in p]
        self.assertEqual(check({"xy":scaled+[scaled[0]], "gap":F(7,19)}), r)

    def test_cyclic_cancellation(self):
        def hit(t, j, entry):
            return dict(times=[t], component=j, entry=entry,
                        opposite_component=None, on_forward_arc=False)
        c = dict(crossings=[hit(1,2,1),hit(3,2,-1)])
        d = dict(crossings=[hit(2,0,1)])
        self.assertEqual(_word(c,d), [["D",0,None,False,1]])
        self.assertEqual(_word(c,dict(crossings=[])), [])

    def test_inconclusive(self):
        for polygon in ([[0,0],[3,0],[0,3]], [[0,0],[2,0],[2,2],[0,2]]):
            r = check(dict(DATA, polygon=polygon, gap="1/4"))
            self.assertFalse(r["regular"])
            self.assertIn("reason", r)
            self.assertNotIn("winding", r)

    def test_invalid_input(self):
        for d in [None, {}, dict(DATA, polygon=DATA["polygon"][::-1]),
                  *(dict(DATA, gap=g) for g in (0,1,"1/0",True,[],None))]:
            with self.subTest(data=d), self.assertRaises(ValueError):
                check(d)

    def test_cli(self):
        for raw, code in ((json.dumps(DATA), 0), ("{}", 2), ("{", 2)):
            r = subprocess.run([sys.executable, "-B", str(HERE/"itinerary.py"), "-"],
                               input=raw, text=True, capture_output=True)
            self.assertEqual(r.returncode, code, r.stderr)
            if code == 0:
                self.assertEqual(json.loads(r.stdout)["status"], "Proof draft")


if __name__ == "__main__":
    unittest.main()
