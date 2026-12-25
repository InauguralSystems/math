"""Proof draft A106 / L129. Test two supported tips and an angular separation."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from halfturn import _sign
from search import search
from shortside import _same_ray, _too_close, check


DEMO = json.loads((Path(__file__).parent / "examples/shortside.json").read_text())


class ShortSideTests(unittest.TestCase):
    def test_demo_square(self):
        out = check(DEMO, squares=True)
        self.assertTrue(out["verified"])
        self.assertEqual(out["status"], "Proof draft")
        for t in out["tests"]:
            self.assertEqual(t["sector"]["tight_cotangent"], F(20, 9))
            self.assertEqual(t["threshold_cotangent"], 3)
            self.assertTrue(t["angle_pass"])
        direct = out["squares"]
        self.assertTrue(direct["localized_exists"] and direct["finite_list_complete"])
        w, = direct["witnesses"]
        self.assertEqual(w["edges"], [2, 3, 6, 7])
        self.assertEqual(w["fractions"], [F(k, 3759139) for k in (2962519, 928710, 2831364, 930325)])
        self.assertEqual(w["side_squared"], F(1242913134321, 56524504085284))
        self.assertTrue(all(m >= F(1, 100) for m in w["max_squared"]))
        all_squares = search(DEMO)
        self.assertTrue(all_squares["finite_list_complete"])
        self.assertEqual(len(all_squares["squares"]), 3)
        self.assertIn(w["side_squared"], [F(s["side_squared"]) for s in all_squares["squares"]])

    def test_clockwise_and_rebased(self):
        p = DEMO["polygon"]
        baseline = check(DEMO, True)
        for polygon, tips in (([p[0], *p[:0:-1], p[0]], [0, 4]), (p[3:]+p[:3], [6, 2])):
            result = check(dict(DEMO, polygon=polygon, tips=tips), True)
            self.assertEqual(result["squares"], baseline["squares"])
            self.assertEqual(result["tests"], baseline["tests"])

    def test_exact_equality(self):
        # The actual slope is 1/3, giving cot(delta)=3 for the wider chosen wedge.
        p = [[0, 0], [8, 0], [4, "4/3"]]
        data = dict(polygon=p, tips=[0, 1], radii=[1, 1], cotangents=[2, 2])
        self.assertTrue(check(data)["verified"])
        self.assertFalse(check(dict(data, cotangents=[2-F(1, 10**50), 2]))["verified"])
        x = ((1, 0), (0, 0), 0)
        for k in (1, -1):
            y = ((0, 0), (3, k), 7)
            self.assertFalse(_too_close(x, y, 3))
            self.assertTrue(_too_close(x, y, 2))

    def test_independent_radicals_and_tight_sector(self):
        out = check(dict(DEMO, cotangents=[0, 2]), True)
        self.assertFalse(out["verified"])
        self.assertTrue(out["squares"]["localized_exists"])
        v = out["tests"][0]["violation"]
        self.assertEqual(v["outer_arm"], "I")
        self.assertEqual(v["X"], (0, 0, 1, F(625, 2504)))
        self.assertEqual(v["Y"], (8, 1, -1, F(100, 481)))
        data = dict(DEMO)
        del data["cotangents"]
        tight = check(data)
        self.assertTrue(tight["verified"])
        self.assertEqual(tight["tests"][0]["threshold_cotangent"], F(29, 9))
        self.assertNotIn("squares", tight)

    def test_inner_circle_is_required(self):
        p = [[0, 0], [10, 0], [5, 2], [2, 2], ["3/4", "1/20"]]
        out = check(dict(polygon=p, tips=[0, 1], radii=[2, 2]))
        self.assertFalse(out["verified"])
        self.assertTrue(out["tests"][1]["angle_pass"])
        v = out["tests"][0]["violation"]
        self.assertEqual(v["X"], (0, F(1, 5), 0, 0))
        edge, h, s, r = v["Y"]
        self.assertEqual(edge, 3)
        x, y = (2-F(5, 4)*h, -F(5, 4)*s), (2-F(39, 20)*h, -F(39, 20)*s)
        self.assertEqual(sum(a*a+b*b*r for a, b in (x, y)), F(4, 5))
        self.assertEqual(sum(a*b for a, b in (x, y)), 0)
        self.assertGreater(_sign(x[0]-2*y[0], x[1]-2*y[1], r), 0)

    def test_bad_sectors_and_square_families(self):
        narrow = check(dict(DEMO, cotangents=[3, 2]))
        self.assertFalse(narrow["tests"][0]["sector"]["valid"])
        self.assertIsNone(narrow["tests"][0]["angle_pass"])
        p = [[0, 0], [2, 0], [2, 2], [0, 2]]
        out = check(dict(xy=p, tips=[0, 2], radii=[1, 1]), squares=True)
        self.assertFalse(out["verified"])
        self.assertEqual(out["tests"][0]["sector"]["vertices"], [1, 3])
        self.assertTrue(out["squares"]["open_order_exists"])
        self.assertFalse(out["squares"]["finite_list_complete"])
        for w in out["squares"]["witnesses"]:
            a, b, y, z = w["times"]
            self.assertTrue(0 < a < b < 2 < y < z < 4)
        tiny = check(dict(xy=p, tips=[0, 2], radii=["14/5", "14/5"]), squares=True)
        self.assertIsNone(tiny["squares"]["localized_exists"])

    def test_closed_right_sector(self):
        data = dict(polygon=[[0, 0], [1, 0], [1, 1], [0, 1]], tips=[0, 2],
                    radii=["1/2", "1/2"])
        self.assertFalse(check(data)["verified"])
        r = check(data, squares=True, closed=True)
        self.assertTrue(r["verified"])
        self.assertTrue(r["squares"]["order_exists"])
        self.assertTrue(r["squares"]["localized_exists"])
        self.assertTrue(any(w["times"][3] == 0 for w in r["squares"]["witnesses"]))

    def test_same_ray(self):
        # The line x+y=1 crosses the diagonal. Its two ends meet the
        # 45-degree threshold even though that interior crossing fails.
        x = ((0, 0), (1, 1), F(1, 2))
        self.assertEqual(_same_ray(x, (1, 0), (-1, 1), F(1, 5), 1),
                         (F(1, 2), 0, F(1, 2)))
        self.assertIsNone(_same_ray(x, (1, 0), (-1, 1), F(3, 4), 1))
        y = ((1, 0), (0, 1), 2)
        self.assertEqual(_same_ray(y, (1, 0), (0, 3), 1, 4), (0, F(1, 3), 2))

    def test_validation(self):
        for bad in (dict(tips=[0, 0]), dict(tips=[0, True]), dict(tips=[0, 9]),
                    dict(radii=[]), dict(radii=[0, 1]), dict(radii=[1, "1/10"]),
                    dict(radii=[False, 1]), dict(cotangents=[-1, 2]),
                    dict(cotangents=[0, "1/0"]), dict(polygon=[[0, 0], [1, 1], [1, 0], [0, 1]])):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                check(dict(DEMO, **bad))


if __name__ == "__main__":
    unittest.main()
