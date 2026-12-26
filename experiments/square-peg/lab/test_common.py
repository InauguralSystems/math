"""Proof draft A65 / L88. Integer charges, angular normalization and cut tests."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import subprocess
import sys
import unittest

import common
from common import U, V, ZERO

HERE = Path(__file__).resolve().parent
EXAMPLE = HERE / "examples" / "common.json"


def rotated_angles(w, order, first):
    """Rebuild all directed angles in eighth turns, using the forward lap."""
    r, u, p, v, q = w
    b = {"AB": 0, "AD": 2+8*r, "AC": 1+8*u, "BC": 2+8*p, "BD": 3+8*v}
    if order == "ABCD":
        b["CD"] = 4+8*q
    else:
        b["DC"] = 8*q
    for pair, angle in list(b.items()):
        a, z = pair
        b[z+a] = angle + (4 if order.index(a) < order.index(z) else -4)

    names = "ABCD"[first:] + "ABCD"[:first]

    def direction(pair):
        a, z = (names["ABCD".index(x)] for x in pair)
        return b[a+z] + 8*(order.index(a) < order.index(names[0]))

    angles = [direction(pair) for pair in ("AD", "AC", "BC", "BD")]
    offsets = [2, 1, 2, 3]
    angles.append(direction("CD" if order == "ABCD" else "DC"))
    offsets.append(4 if order == "ABCD" else 0)
    diff = [a-t-direction("AB") for a, t in zip(angles, offsets)]
    if any(d % 8 for d in diff):
        raise AssertionError("noninteger angle defect")
    return tuple(d//8 for d in diff)


class Angles(unittest.TestCase):
    def test_rotations_from_boundary_lifts(self):
        for w in product((-1, 0, 2), repeat=5):
            for negative, order in enumerate(("ABCD", "ADCB")):
                expected = [rotated_angles(w, order, i) for i in range(4)]
                self.assertEqual(common.orbit(w, negative), expected)

    def test_semicircle_orders(self):
        # The horizontal component of c-d fixes its angle half-plane when
        # c,d are on the same semicircle. Different semicircles allow vertical.
        for q in (-10**20, -1, 0, 1, 10**20):
            t = -2*q
            for order, offset, expected in (
                    ("ABCD", F(-3, 8), (t-1, t)), ("ADCB", F(3, 8), (t, t-1)),
                    ("ABDC", F(5, 8), (t+1, t)), ("ACDB", F(11, 8), (t, t+1)),
                    ("ADBC", F(1, 2), (t, t)), ("ACBD", F(-1, 2), (t-1, t-1))):
                L = tuple(common.turn_index(t+offset, x,
                          "AB" if order.index(x) < order.index("B") else "BA")
                          for x in "DC")
                self.assertEqual(L, expected)
                self.assertEqual((L[0] < t) != (L[1] < t), order in ("ABCD", "ADCB"))

    def test_excluded_directions(self):
        for corner in ("D", "C"):
            for arc in ("AB", "BA"):
                bad = F(-1, 2) if (corner == "D") == (arc == "AB") else F(1, 2)
                for angle in (bad-2, bad, bad+2):
                    with self.assertRaises(ValueError):
                        common.turn_index(angle, corner, arc)
        for args in ((0, "B", "AB"), (0, "D", "DA"), (0.5, "C", "BA")):
            with self.assertRaises(ValueError):
                common.turn_index(*args)

    def test_symbolic_support(self):
        self.assertEqual(common.reduction()["middle_support_j"], [[0], [0]])
        self.assertEqual(common.reduction(True)["middle_support_j"], [[0], [1]])
        for negative in (False, True):
            rule = common.reduction(negative)
            for j in (-10**50, -1, 0, 1, 2, 10**50):
                terms = common.orbit(V(j), negative)
                self.assertEqual(terms[3], U(j-int(negative)))
                for i in (1, 2):
                    self.assertEqual(common.supported(terms[i]),
                                     j in rule["middle_support_j"][i-1])


class Charges(unittest.TestCase):
    def test_sample(self):
        data = json.loads(EXAMPLE.read_text())
        result = common.check(data)
        self.assertEqual(result["odd_cuts"], [{"tuple": V(3), "charge": "negative",
                                              "k_D": 3, "k_C": 3, "L_max": -7}])
        self.assertEqual(result["negative"]["groups"][0]["bits"], [0, 1, 1])

    def test_any_index(self):
        for k in range(-20, 21):
            result = common.check(common.chain(k))
            cut, = result["odd_cuts"]
            self.assertEqual((cut["k_D"], cut["k_C"]), (k, k))
            self.assertEqual(cut["tuple"], V(k) if k >= 0 else U(-k))

    def test_exception_and_negative_parameters(self):
        for n in ([], [ZERO, V(1)], [ZERO, U(-1)], [U(-1), V(1)]):
            data = {"positive": [ZERO, V(-2), U(-2)], "negative": n + [V(-2), U(-3)]}
            result = common.check(data)
            self.assertEqual(result["negative"]["groups"][1]["terms"], [V(-2), U(-3)])
            cuts = {c["tuple"] for c in result["odd_cuts"]}
            self.assertEqual(cuts, {ZERO, U(-2), U(-3)} ^ set(n))

    def test_period_two_keeps_multiplicity(self):
        data = {"positive": [ZERO, (0, -2, 0, 0, 0)],
                "negative": [(-1, -2, 0, 0, 0)]}
        result = common.check(data)
        for key in ("positive", "negative"):
            self.assertEqual(result[key]["active_orbits_by_period"]["2"], 1)
        self.assertEqual([cut["tuple"] for cut in result["odd_cuts"]], [ZERO])

    def test_large_missing_partner_and_origin(self):
        result = common.check({"positive": [], "negative": [U(10**100)]})
        self.assertEqual([i["violation"] for i in result["issues"]],
                         ["missing origin", "rotation"])
        self.assertIn(V(10**100+1), result["issues"][1]["terms"])
        self.assertNotIn("odd_cuts", result)

    def test_rotation_off_the_lines(self):
        w = (-2, -1, 0, 0, -2)
        data = {"positive": [ZERO, w], "negative": []}
        self.assertEqual(common.check(data)["issues"][0]["violation"], "rotation")
        data["positive"].append((0, 0, -2, -1, -2))
        self.assertEqual(common.check(data)["status"], "verified")

    def test_support_fails_despite_even_orbit(self):
        bad = common.rotate(V(2))
        result = common.check({"positive": [ZERO, V(2), bad], "negative": []})
        self.assertEqual(result["issues"], [{"order": "positive",
                                             "violation": "support", "tuple": bad}])

    def test_invalid(self):
        for value in (None, {}, [], {"positive": [ZERO]}, dict(common.chain(0), extra=1),
                      dict(common.chain(0), status="final")):
            with self.assertRaises(ValueError):
                common.check(value)
        for bad in (None, [ZERO, ZERO], [ZERO[:4]], [ZERO+(0,)], ["00000"],
                    [(1, 2, 3, 4, True)], [(0, 0, "0", 0, 0)], [(0, 0, 0, 0, 1.0)]):
            with self.assertRaises(ValueError):
                common.check({"positive": [ZERO], "negative": bad})

    def test_cli(self):
        def run(*args, data=""):
            return subprocess.run([sys.executable, "-B", str(HERE/"common.py"), *args],
                                  input=data, text=True, capture_output=True)
        file_result = run(str(EXAMPLE))
        self.assertEqual(file_result.returncode, 0)
        self.assertEqual(file_result.stdout, run("-", data=EXAMPLE.read_text()).stdout)
        sample = run("--chain", "-2")
        self.assertEqual(json.loads(sample.stdout)["odd_cuts"][0]["k_D"], -2)
        self.assertEqual(run("-", data='{"positive":[],"negative":[]}').returncode, 1)
        self.assertEqual(run("-", data="{}").returncode, 2)
        self.assertEqual(run("-", "--chain", "1").returncode, 2)


if __name__ == "__main__":
    unittest.main()
