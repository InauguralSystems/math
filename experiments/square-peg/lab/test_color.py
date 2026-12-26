"""Proof draft A90 / L113. Exact controls for exchanges and signed split counts."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import color
from farthest import _squared
from itinerary import _at


ROOT = Path(__file__).resolve().parent
EXAMPLE = json.loads((ROOT / "examples/color.json").read_text(encoding="utf-8"))


class ColorTests(unittest.TestCase):
    def test_even_arm_missed_by_total(self):
        result = color.check(EXAMPLE, witness=True)
        self.assertEqual(result["pair"],[3,7])
        self.assertEqual(result["A88"],dict(reason="inconclusive",windings=dict(plus=1,minus=1)))
        self.assertEqual(result["arm_reason"],"even_exchange")
        self.assertEqual([(a["plus"],a["minus"]) for a in result["arms"]],[(1,1),(0,0)])
        self.assertEqual(result["eta_laps"],F(5,32))
        self.assertEqual(result["side_lower_bound_squared"],32)
        self.assertGreaterEqual(F(result["witness"]["side_squared"]),32)

    def test_signed_cycle(self):
        cycle = color.check(EXAMPLE)["cycle"]
        self.assertEqual([r["change"] for r in cycle["rows"]],[0,-1,1,0])
        self.assertEqual(cycle["test"],"alternating_zero")
        self.assertEqual(cycle["total"],2)
        self.assertEqual(cycle["reason"],"cycle_discrepancy")
        self.assertEqual(color.check(dict(EXAMPLE,cycle=[1,4,6,0]))["cycle"]["total"],-2)
        self.assertEqual(color.check(dict(EXAMPLE,cycle=[0,6,4,1]))["cycle"]["total"],-2)

    def test_odd_cycles(self):
        poly = [tuple(map(F,v)) for v in EXAMPLE["polygon"]]
        poly.append(poly[0])
        ok = color._cycle(poly,[0,1,2])
        self.assertEqual((ok["test"],ok["total"],ok["reason"]),("odd_sum",1,"inconclusive"))
        self.assertEqual(color._cycle(poly,[0,2,5])["reason"],"cycle_discrepancy")
        self.assertEqual(color._cycle(poly,[0,2,1])["total"],-1)

    def test_reverse_order_mismatch(self):
        poly = [[3,0],[9,9],[0,16],[-12,12],[-4,0],[-7,-7],[0,-14],[5,-5]]
        result = color.check(dict(polygon=poly))
        self.assertEqual(result["arm_reason"],"exchange_discrepancy")
        self.assertEqual([(a["plus"],a["minus"]) for a in result["arms"]],[(0,1),(0,1)])
        for arm in result["arms"]:
            self.assertTrue(arm["changes_color"])
            self.assertEqual(sum(e["star"]["change"] for e in arm["events"]),1)

    def test_persistent_diameter_tie(self):
        poly = [[0,0],[1,0],[4,-2],[4,2]]
        result = color.check(dict(polygon=poly,pair=[0,3]))
        first,second = result["arms"]
        initial = first["events"][0]
        self.assertEqual((initial["pivot_time"],initial["old"],initial["new"]),(0,3,2))
        self.assertEqual(initial["ties"],[2,3])
        self.assertEqual(first["events"][1]["pivot_time"],1)
        final = second["events"][-1]
        self.assertEqual((final["pivot_time"],final["old"],final["new"]),(0,2,3))
        reversed_arms = color.check(dict(polygon=poly,pair=[3,0]))["arms"]
        self.assertEqual(reversed_arms,[second,first])

    def test_non_diameter_pair(self):
        poly = [[-4,0],[0,-5],[4,0],[0,5]]
        result = color.check(dict(polygon=poly,pair=[0,2]))
        self.assertFalse(result["diameter"])
        self.assertEqual(result["arm_reason"],"even_exchange")

    def test_local_identity_and_endpoint_lifts(self):
        polygon = [[0,0],[4,3],[3,4]]
        result = color.check(dict(polygon=polygon,pair=[0,1]))
        self.assertEqual(result["arm_reason"],"inconclusive")
        self.assertNotIn("side_lower_bound_squared",result)
        self.assertEqual([(a["plus"],a["minus"]) for a in result["arms"]],[(0,1),(1,0)])
        poly = polygon+polygon[:1]
        for arm in result["arms"]:
            s,t = arm["start"],arm["end"]
            self.assertEqual(sum(e["direction"]*e["length"] for e in arm["events"]),(s-t)%3)
            for ev in arm["events"]:
                p = _at(poly,ev["pivot_time"])
                self.assertEqual(_squared(p,poly[ev["new"]]),max(_squared(p,z) for z in poly))
                self.assertEqual(ev["star"]["change"],ev["minus"]["weight"]-ev["plus"]["weight"])
                self.assertGreater(((ev["pivot_time"]-ev["old"])*ev["direction"])%3,
                                   ev["length"])

    def test_square_switch(self):
        result = color.check(dict(polygon=[[0,0],[3,0],[0,3]]))
        self.assertEqual(result["arm_reason"],"square_on_switch")
        event = result["arms"][0]["events"][0]
        self.assertEqual(event["plus"]["hits"][0]["square"]["side_squared"],F(9,4))
        self.assertIsNone(result["arms"][0]["changes_color"])

    def test_invalid(self):
        base = [[-4,0],[0,-5],[4,0],[0,5]]
        for pair in [[0,1],[0,0],[0],None,[True,3],[2,4]]:
            with self.assertRaises(ValueError):
                color.check(dict(polygon=base,pair=pair))
        for cycle in [[0,1],[0,2,0],[0,2,4],[0,1,2]]:
            with self.assertRaises(ValueError):
                color.check(dict(polygon=[[0,0],[2,0],[2,2],[0,2]],cycle=cycle))
        with self.assertRaises(ValueError):
            color.check(dict(polygon=base[::-1]))

    def test_cli(self):
        def invoke(path,text=""):
            return subprocess.run([sys.executable,"-B",str(ROOT/"color.py"),path],
                                  text=True,input=text,capture_output=True,check=False)
        ok = invoke(str(ROOT/"examples/color.json"))
        self.assertEqual(ok.returncode,0,ok.stderr)
        self.assertEqual(json.loads(ok.stdout),json.loads(invoke("-",json.dumps(EXAMPLE)).stdout))
        self.assertEqual(invoke("-","{}").returncode,2)


if __name__=="__main__":
    unittest.main()
