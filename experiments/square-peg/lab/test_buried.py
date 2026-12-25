"""Exact controls for A87 / L110. Proof draft."""
from fractions import Fraction as F
from itertools import pairwise
import json
from pathlib import Path
import subprocess
import sys
import unittest

import buried
from bridge import _arc
from endpoint import direct_winding, dot, intersects, sub


ROOT = Path(__file__).resolve().parent
EXAMPLE = ROOT / "examples" / "buried.json"


class BuriedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(EXAMPLE.read_text(encoding="utf-8"))
        cls.result = buried.check(cls.data)
        cls.tests = {(t["mode"], t["order"]): t for t in cls.result["tests"]}
        cls.poly = [tuple(map(F,z)) for z in cls.data["polygon"]]
        cls.poly.append(cls.poly[0])

    def test_two_crossings(self):
        row = self.tests["XV","BAD"]
        c = row["contacts"][0]
        self.assertEqual(c["sample_times"], dict(X=0, B=3, V=8))
        self.assertEqual(c["vertices"], dict(X=(0,-1),B=(0,0),V=(1,0),R=(1,-1)))
        self.assertEqual(c["h"], (1,1))
        self.assertEqual(c["winding"], 1)
        self.assertEqual(c["signed_degree"], 0)
        self.assertFalse(c["bad_B"])
        self.assertEqual((c["B_arc"], c["X_arc"]), ((2,12),(14,2)))
        self.assertEqual(c["incidence"], "alpha")
        self.assertEqual([i for i,(a,b) in enumerate(pairwise(self.poly))
                          if i in (0,1,14,15) and intersects((0,0),(1,0),a,b)], [0,15])

    def test_samples(self):
        self.assertEqual(len(self.tests), 12)
        self.assertEqual(self.tests["BV","BAD"]["degree"], -2)
        self.assertEqual(self.tests["BV","DBA"]["degree"], 1)
        for (mode,order), row in self.tests.items():
            self.assertFalse(row["boundary_squares"])
            self.assertEqual(sum(c["signed_degree"] for c in row["contacts"]), row["degree"])
            for c in row["contacts"]:
                x,b,v = (c["sample_times"][key] for key in "XBV")
                self.assertEqual((v-(x if mode=="XV" else b)) % 16, 8)
                self.assertLess((b-x) % 16, (v-x) % 16)
                pts = c["vertices"]
                self.assertEqual(direct_winding(self.poly[:-1],pts["R"]), 1)
                self.assertEqual(direct_winding(_arc(self.poly,b,v),pts["X"]), c["winding"])
                self.assertTrue(c["every_projection"])
                self.assertGreater(c["length_lower"], c["required_upper"])
                self.assertGreater(c["terminal_diameter_squared"], 2*c["terminal_chord_squared"])
                # Test a projection chosen independently of the sector boundaries.
                line = (3,7)
                path = _arc(self.poly,x,v)
                actual = sum(abs(dot(line,sub(a,b))) for a,b in pairwise(path))
                lower = (2*abs(dot(line,sub(pts["B"],pts["X"])))+
                         abs(dot(line,sub(pts["V"],pts["X"]))))
                self.assertGreaterEqual(actual, lower)

    def test_scaling_and_rotation(self):
        poly = [[F(7)-F(y)/9, F(-5)+F(x)/9] for x,y in self.data["polygon"]]
        r = buried.check(dict(polygon=poly,gap=F(1,2)))
        for old,new in zip(self.result["tests"],r["tests"]):
            self.assertEqual(old["degree"],new["degree"])
            for a,b in zip(old["contacts"],new["contacts"],strict=True):
                self.assertEqual(a["sample_times"],b["sample_times"])
                self.assertEqual(a["h"],b["h"])
                self.assertEqual(a["terminal_diameter_squared"],81*b["terminal_diameter_squared"])

    def test_clockwise(self):
        # Reflect the picture, preserving the input clock and reversing plane orientation.
        poly = [[x,-F(y)] for x,y in self.data["polygon"]]
        r = buried.check(dict(xy=poly,gap="1/2"))
        self.assertEqual(r["orientation"],"cw")
        mirror = {(t["mode"],t["order"]): t for t in r["tests"]}
        for (mode,order), row in self.tests.items():
            other = mirror[mode,order.translate(str.maketrans("BD","DB"))]
            self.assertEqual(-row["degree"],other["degree"])
            for a,b in zip(row["contacts"],other["contacts"],strict=True):
                self.assertEqual(a["winding"],-b["winding"])
                self.assertEqual(a["h"],(b["h"][0],-b["h"][1]))

    def test_convex(self):
        r = buried.check(dict(polygon=[[0,0],[3,0],[0,4]], gap="1/8"))
        self.assertEqual(r["nonsupport_arcs"],[])
        self.assertTrue(all(t["contacts"]==[] and t["degree"]==0 for t in r["tests"]))

    def test_square_face(self):
        r = buried.check(dict(polygon=[[0,0],[1,0],[1,1],[0,1]], gap="1/2"))
        blocked = [(t["mode"],t["order"]) for t in r["tests"] if t["degree"] is None]
        self.assertEqual(blocked,[("XV","DAB"),("BV","ABD")])
        self.assertTrue(all(t["boundary_squares"] for t in r["tests"] if t["degree"] is None))

    def test_projection_wall_failure(self):
        with self.assertRaises(ArithmeticError):
            buried._projection_check([(0,0),(2,0)],(1,1),(2,0))

    def test_invalid(self):
        for bad in [None,False,"0","1", -1, "1/0"]:
            with self.assertRaises(ValueError):
                buried.check(dict(self.data,gap=bad))
        with self.assertRaises(ValueError):
            buried.check(dict(polygon=[[0,0],[1,1],[0,1],[1,0]],gap="1/4"))

    def test_cli(self):
        def invoke(path, text=""):
            return subprocess.run([sys.executable,"-B",str(ROOT/"buried.py"),path],
                                  text=True,input=text,capture_output=True,check=False)
        ok = invoke(str(EXAMPLE))
        self.assertEqual(ok.returncode,0,ok.stderr)
        self.assertEqual(json.loads(ok.stdout),json.loads(invoke("-",EXAMPLE.read_text()).stdout))
        self.assertEqual(invoke("-","{}").returncode,2)


if __name__=="__main__":
    unittest.main()
