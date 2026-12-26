"""Proof draft A79 / L102. Component, support and projection controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import balance
import charged


HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE/"examples"/"charged.json").read_text(encoding="utf-8"))
TRI = [[0,0],[3,0],[0,3]]
WELL = [[0,0],[5,0],[5,8],[4,8],[4,1],[1,1],[1,8],[0,8]]


def signature(test):
    return sorted((r["degree"],r["k"],r["a"],r["c"]) for r in test["components"])


class ChargedTests(unittest.TestCase):
    def test_indentation(self):
        t, = charged.check(DATA)["tests"]
        self.assertFalse(t["adjusted"])
        self.assertEqual(t["off_sheet"],[2,20])
        self.assertEqual(t["components"][2]["k"],2)
        self.assertEqual(t["components"][20]["k"],-1)
        self.assertEqual([t["components"][j]["degree"] for j in (2,20)],[0,0])
        signs = sorted(r["sign"] for r in t["roots"] if r["component"]==2)
        self.assertEqual(signs,[-1]*4+[1]*4)
        self.assertEqual(t["components"][2]["Q"]["start"],F(73,12))

    def test_three_charged_lists(self):
        data = dict(xy=TRI)
        r = charged.check(data)
        ref = balance.check(data)
        for t,s in zip(r["tests"],[ref["diagonal"],*ref["sides"]]):
            self.assertEqual(t["cycle"],s["cycle"])
            self.assertEqual(len(t["cycle"]),4)
            self.assertFalse(t["off_sheet"])
            self.assertEqual([a["degree"] for a in t["components"]],
                             [a["degree"] for a in s["components"]])

    def test_gap_cuts(self):
        t,plus,minus = charged.check(dict(xy=TRI))["tests"]
        a,b = t["components"][:2]
        self.assertIsNone(a["missing_support"])
        self.assertEqual(a["gap_range"],[0,3])
        self.assertEqual(b["missing_support"],F(3,2))
        self.assertEqual(b["gap_range"],[2,3])
        self.assertEqual([b["U"][k] for k in ("start","end","diameter_squared")],[2,1,18])
        for test,k in ((plus,1),(minus,0)):
            for j in test["cycle"]:
                row = test["components"][j]
                self.assertIsNotNone(row["missing_support"])
                self.assertEqual(row["gap_range"][k],3*k)
                self.assertNotEqual(row["gap_range"][1-k],3*(1-k))

    def test_full_and_punctured_clocks(self):
        square = [[0,0],[2,0],[2,2],[0,2]]
        t, = charged.check(dict(polygon=square,multiplier=[0.5,-0.5],observer=[1,1]))["tests"]
        self.assertTrue(t["adjusted"])
        self.assertTrue(t["components"][0]["U"]["full"])
        arc = charged._clock([(0,1),(1,2),(0,0)],2)
        self.assertFalse(arc["full"])
        self.assertEqual(arc["start"],arc["end"])
        self.assertFalse(charged._in_arc(arc,1,2))
        self.assertTrue(charged._in_arc(arc,1,2,True))

    def test_custom_flip_and_reversal(self):
        t, = charged.check(dict(xy=WELL,multiplier=["2/3","-5/4"]))["tests"]
        s, = charged.check(dict(xy=WELL[::-1],multiplier=["1/3","5/4"]))["tests"]
        self.assertEqual(signature(s),sorted((-d,1-k,c,a) for d,k,a,c in signature(t)))
        self.assertTrue(any(r["a"] or r["c"] for r in t["components"]))

    def test_singular_cells_and_scaling(self):
        p = [[0,0],[1,1],[1,-3],[2,-3],[3,-3],[3,1],[4,0],[5,0],[5,5],[-1,5],[-1,0]]
        a, = charged.check(dict(xy=p,multiplier=[0.5,-0.5]))["tests"]
        q = [[F(x,7),F(y,7)] for x,y in p+[p[0]]]
        b, = charged.check(dict(xy=q,multiplier=[0.5,-0.5]))["tests"]
        self.assertEqual(signature(a),signature(b))
        for v,w in zip(a["components"],b["components"]):
            self.assertEqual(v["gap_range"],w["gap_range"])
            self.assertEqual(v["Q"]["diameter_squared"],49*w["Q"]["diameter_squared"])

    def test_input(self):
        for d in ({},dict(xy=[[0,0],[1,1],[1,0],[0,1]]),dict(xy=TRI,observer=[0,0]),
                  dict(xy=TRI,observer=[4,4]),dict(xy=TRI,multiplier=[2,0]),
                  dict(xy=TRI,multiplier=[0]),dict(xy=TRI,multiplier=[0,True]),
                  dict(xy=TRI,multiplier=["1/0",1])):
            with self.subTest(data=d), self.assertRaises(ValueError):
                charged.check(d)

    def test_cli(self):
        for raw,code in ((json.dumps(dict(xy=TRI)),0),("{",2),("{}",2)):
            p = subprocess.run([sys.executable,"-B",str(HERE/"charged.py"),"-"],
                               text=True,input=raw,capture_output=True)
            self.assertEqual(p.returncode,code,p.stderr)
            if not code:
                self.assertEqual(json.loads(p.stdout)["status"],"Proof draft")


if __name__ == "__main__":
    unittest.main()
