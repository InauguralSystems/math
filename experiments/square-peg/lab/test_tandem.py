"""Independent first-hit and interval checks, Proof draft A70 / L93."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest

from tandem import tandem


HERE = Path(__file__).resolve().parent


def example():
    return json.loads((HERE/"examples"/"tandem.json").read_text(encoding="utf-8"))


def inside(spans, t):
    return any((F(s["left"]) < t or (F(s["left"]) == t and s["left_closed"]))
               and t <= F(s["right"]) for s in spans)


def direct(arm, level, cut, support):
    """Run the original tests on a prefix without computing record intervals."""
    prefix = [(F(0), F(0))]
    for x, y in arm[1:]:
        x, y = F(x, 100), F(abs(y), 100)
        if x-cut*y >= level:
            a, b = prefix[-1]
            z = (level-a+cut*b)/(x-a-cut*(y-b))
            r, u = a+z*(x-a), b+z*(y-b)
            prefix.append((r, u))
            break
        prefix.append((x, y))
    peak = max(y for x, y in prefix)
    h = max(y/x for x, y in prefix if x)
    delta = max(y-support*x for x, y in prefix)-(u-support*r)
    return dict(reversal=delta>(cut+support)*u,
                horizontal=peak>u and u/r<h/(1+h), peaks=2*peak<level)


class TandemTests(unittest.TestCase):
    def test_example(self):
        result = tandem(example(), witness=True)
        self.assertTrue(result["both_excluded"])
        for row in result["tips"]:
            hor, tilt = row["cuts"]
            self.assertEqual(hor["failures"], {"reversal": [], "horizontal": []})
            self.assertEqual(tilt["failures"]["reversal"], [])
            self.assertEqual(tilt["failures"]["peaks"],
                             [dict(left="1/4", right="7/25", left_closed=True)])
            self.assertEqual(tilt["sample"]["level"], "53/200")
        self.assertGreater(F(result["square"]["side_squared"]), 0)

    def test_control_and_exact_threshold(self):
        data = example()
        data["cuts"][1]["range"] = ["7/25", "7/25"]
        self.assertTrue(tandem(data)["both_excluded"])
        data["cuts"][1]["range"] = ["0.280000000000000000001", "31/100"]
        result = tandem(data, witness=True)
        self.assertFalse(result["both_excluded"])
        self.assertNotIn("square", result)

    def test_first_hit_jump(self):
        data = dict(tips=[0, 5], cuts=[{"range": ["0.20", "0.30"]}],
                    polygon=[[0, 0], [10, 4], [20, 2], [19, 6], [40, 8],
                             [100, 0], [40, -8], [19, -6], [20, -2], [10, -4]])
        out = tandem(data)["tips"][0]["cuts"][0]
        for spans in out["failures"].values():
            self.assertEqual(spans, [dict(left="1/5", right="3/10", left_closed=False)])
        self.assertEqual(out["sample"]["upper"]["edge"], [3, 4])

    def test_isolated_tie(self):
        data = dict(tips=[0, 3], cuts=[{"range": ["0.21", "0.29"]}],
                    polygon=[[0, 0], [25, 10], [35, 9], [100, 0], [35, -13],
                             [25, -10], [20, -3], [15, -10]])
        out = tandem(data)["tips"][0]["cuts"][0]
        self.assertEqual(out["failures"]["reversal"],
                         [dict(left="1/4", right="1/4", left_closed=True)])
        self.assertTrue(inside(out["failures"]["horizontal"], F(13, 50)))

    def test_asymmetric_tilts(self):
        data = example()
        tilts = [(0, 0), (1, 1), (0, "7/6"), ("7/5", "2/3"), ("1/4", 0)]
        data["cuts"] = [{"lambda": l, "mu": m, "range": ["0.01", "0.99"]}
                        for l, m in tilts]
        poly = data["polygon"]
        upper, lower = poly[:10], [poly[0]]+poly[:8:-1]
        results = tandem(data)["tips"][0]["cuts"]
        for (l, m), row in zip(tilts, results):
            for k in range(1, 100):
                t = F(k, 100)
                u = direct(upper, t, F(m), F(l))
                v = direct(lower, t, F(l), F(m))
                for key, intervals in row["failures"].items():
                    self.assertEqual(inside(intervals, t), not (u[key] or v[key]),
                                     (t, l, m, key))

    def test_similarity_reversed_orientation(self):
        data = example()
        xy = [[str(F(2*x-3*y, 7)), str(F(3*x+2*y, 7))] for x, y in data["polygon"]]
        rev = tandem(dict(tips=data["tips"], xy=[xy[0]]+xy[:0:-1]+[xy[0]],
                          cuts=data["cuts"]))
        self.assertEqual(rev["polygon_orientation"], "ccw")
        self.assertTrue(rev["both_excluded"])
        original = tandem(data)
        for a, b in zip(rev["tips"], original["tips"]):
            self.assertEqual(a["cuts"][1]["failures"], b["cuts"][1]["failures"])

    def test_invalid(self):
        for cuts in ([], ["x"], [{}], [{"range": [0, 1]}], [{"range": [".5", ".4"]}],
                     [{"range": [".1", ".2"], "mu": -1}]):
            with self.subTest(cuts=cuts), self.assertRaises(ValueError):
                tandem({**example(), "cuts": cuts})
        for marks in ([0, 0], [-1, 9], [False, 3], [0, 1], [3, 10]):
            with self.subTest(marks=marks), self.assertRaises(ValueError):
                tandem({**example(), "tips": marks})

    def test_cli(self):
        result = subprocess.run([sys.executable, str(HERE/"tandem.py"), "-"],
                                input=json.dumps(example()), text=True,
                                capture_output=True, check=True)
        self.assertEqual(json.loads(result.stdout), tandem(example()))


if __name__ == "__main__":
    unittest.main()
