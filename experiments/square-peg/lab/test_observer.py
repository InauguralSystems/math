"""Proof draft A67 / L90. Exact component-degree controls."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

import circuit
from observer import check


HERE = Path(__file__).resolve().parent
SAMPLE = HERE / "examples" / "observer.json"
DATA = json.loads(SAMPLE.read_text(encoding="utf-8"))
TRIANGLE = [[0,0],[3,0],[0,3]]
WELL = [[0,0],[5,0],[5,8],[4,8],[4,1],[1,1],[1,8],[0,8]]


def signature(r):
    return sorted((a["degree"], a["k"], a["winding_gcd"]) for a in r["components"])


class ObserverTests(unittest.TestCase):
    def test_cancellation_without_time_winding(self):
        r = check(DATA)
        self.assertTrue(r["certified"])
        self.assertEqual(signature(r), [(0, 1, 0)])
        self.assertEqual(sorted(a["sign"] for a in r["roots"]), [-1, -1, 1, 1])
        self.assertTrue(r["adjusted"])
        self.assertEqual(r["observer"], [F(7, 2), F(9, 4)])
        self.assertNotEqual(r["control_observer"], r["observer"])

    def test_opposite_nonzero_degrees(self):
        r = check({"polygon":TRIANGLE})
        self.assertFalse(r["certified"])
        self.assertEqual(len(r["charged_components"]), 4)
        self.assertEqual(signature(r), [(-1, 1, 0)]*2 + [(1, 1, 0)]*2)
        for key in ("roots", "control_roots"):
            self.assertEqual(sorted(a["component"] for a in r[key]), [0, 1, 2, 3])

    def test_backtracking_on_two_component_cycle(self):
        p = [[6,0],[6,6],[0,6],[-6,6],[-2,0],[-2,-2],[0,-18],[6,-6]]
        r = check({"polygon":p})
        self.assertEqual([h["component"] for h in r["roots"]], [0, 1, 1, 1])
        self.assertEqual(r["cycle"], [0, 1])
        self.assertEqual([a["degree"] for a in r["components"]], [1, -1])

    def test_control_observer_multiplicity_can_differ(self):
        r = check({"polygon":[[0,0],[4,0],[2,4]]})
        self.assertEqual(signature(r), [(0, 1, 1)])
        self.assertEqual((len(r["roots"]), len(r["control_roots"])), (6, 4))

    def test_vertical_seams_and_empty_fibers(self):
        r = check({"xy":WELL+[WELL[0]]})
        self.assertTrue(r["certified"])
        self.assertEqual(len(r["components"]), 6)
        self.assertTrue(any(not a["hits"] and not a["control_hits"] for a in r["components"]))
        self.assertEqual({a["k"] for a in r["components"]}, {0, 1})
        self.assertEqual(signature(check({"polygon":WELL+[[0,1]]})), signature(r))

    def test_center_on_a_continuum_of_roots(self):
        p = [[0,0],[2,0],[2,2],[0,2]]
        r = check({"polygon":p, "observer":[1,1]})
        self.assertTrue(r["adjusted"])
        self.assertTrue(r["certified"])
        self.assertEqual(signature(r), [(0, 1, 1)])
        again = check({"polygon":p, "observer":r["observer"]})
        self.assertFalse(again["adjusted"])
        self.assertEqual(again["roots"], r["roots"])

    def test_reversal_and_sign(self):
        for p in [TRIANGLE, DATA["polygon"], WELL]:
            r = check({"polygon":p})
            reverse = check({"polygon":p[::-1]})
            opposite = check({"polygon":p,"sign":-1})
            self.assertEqual(reverse["orientation"], "cw")
            self.assertEqual(signature(reverse), sorted((d,k-1,g) for d,k,g in signature(r)))
            self.assertEqual(signature(opposite), sorted((-d,1-k,g) for d,k,g in signature(r)))
            self.assertEqual(sorted((a["times"][::-1], -a["sign"]) for a in r["roots"]),
                             sorted((a["times"], a["sign"]) for a in opposite["roots"]))

    def test_agrees_with_comparison_circuits(self):
        for p in (TRIANGLE, DATA["polygon"], [[0,0],[4,0],[2,4]]):
            tests = circuit.check({"polygon":p})["tests"]
            for sign in (-1, 1):
                matching = [t for t in tests if t["sign"] == sign and t["mode"] in ("inside","diagonal")]
                self.assertEqual(check({"polygon":p,"sign":sign})["certified"],
                                 any(t["winding_gcd"] for t in matching))

    def test_invalid_input(self):
        for d in (None, {}, {"polygon":[[0,0],[2,2],[0,2],[2,0]]},
                  dict(DATA, sign=True), dict(DATA, sign=0), dict(DATA, sign="1"),
                  dict(DATA, observer=[5,3]), dict(DATA, observer=[5,4]),
                  dict(DATA, observer=["1/0",2]), dict(DATA, observer=[2])):
            with self.subTest(data=d), self.assertRaises(ValueError):
                check(d)

    def test_cli(self):
        for raw, code in ((json.dumps(DATA), 0), (json.dumps({"polygon":TRIANGLE}), 0),
                          ("{}", 2), ("{", 2)):
            p = subprocess.run([sys.executable, "-B", str(HERE/"observer.py"), "-"],
                               text=True, input=raw, capture_output=True)
            self.assertEqual(p.returncode, code, p.stderr)
            if code == 0:
                self.assertEqual(json.loads(p.stdout)["status"], "Proof draft")


if __name__ == "__main__":
    unittest.main()
