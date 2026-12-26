"""Exact square phase and chord area regressions."""
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from search import search
from squarephase import _gap, _phase, check


def example(name):
    return json.loads((Path(__file__).parent/"examples"/(name+".json")).read_text())


class SquarePhaseTest(unittest.TestCase):
    def test_small_square_at_half_period(self):
        out = check(example("squarephase"), details=True)
        self.assertEqual((out["area"], out["isolated"], out["nonisolated_components"]),
                         (20001, 12, 0))
        row = out["rows"][0]
        self.assertEqual(row["times"], [0, 3, 6, 7])
        self.assertEqual(row["side_squared"], 1)
        self.assertEqual(row["phase"], F(20001, 2))
        self.assertEqual(row["gap_fraction"], F(1, 2))
        self.assertEqual(row["closed_areas"], [10000, 10000, 0, 0])
        self.assertEqual(row["max_chord_gaps"], [10000, 10000])
        # Replacing both large trapezoids with much longer ones keeps the phase fraction.
        m = 10**5
        polygon = [[0, 0], [1-m, -m], [m, -m], [1, 0], [1+m, 1-m],
                   [1+m, m], [1, 1], [0, 1]]
        large = check(dict(polygon=polygon))
        self.assertEqual(large["area"], 2*m*m+1)
        self.assertEqual(large["rows"][0]["gap"], F(2*m*m+1, 2))

    def test_clock_orders_and_search_crosscheck(self):
        orders = set()
        for name in ("fourgood", "stepgap"):
            data = example(name)
            out = check(data, details=True)
            found = search(data)
            self.assertTrue(found["finite_list_complete"])
            expected = {frozenset(tuple(map(F, p)) for p in sq["vertices"].values())
                        for sq in found["squares"]}
            self.assertEqual({frozenset(r["points"]) for r in out["rows"]}, expected)
            for row in out["rows"]:
                orders.add(row["clock_order"])
                area, phase = out["area"], row["phase"]
                for i, h in enumerate(row["closed_areas"]):
                    self.assertEqual((h+row["closed_areas"][(i+2) % 4]+row["side_squared"]/2) % area,
                                     ((-1)**i * phase) % area)
                self.assertLessEqual(row["gap"], min(row["pair_bounds"]))
        self.assertTrue({"ABCD", "ADCB", "ADBC", "ACBD"}.issubset(orders))

    def test_clock_and_plane_changes(self):
        polygon = example("fourgood")["polygon"]
        reference = check(dict(polygon=polygon))
        for changed, orientation in ((polygon[1:]+polygon[:1], 1),
                                     (polygon[::-1], -1),
                                     ([[-x, y] for x, y in polygon], -1),
                                     ([[x+17, y-38] for x, y in polygon], 1)):
            out = check(dict(polygon=changed))
            self.assertEqual(out["oriented_area"], orientation*reference["area"])
            for old, new in zip(reference["rows"], out["rows"], strict=True):
                self.assertEqual((old["side_squared"], old["gap"]),
                                 (new["side_squared"], new["gap"]))
                self.assertCountEqual(old["max_chord_gaps"], new["max_chord_gaps"])

    def test_scaled_rational_input(self):
        p = example("squarephase")["polygon"]
        q = [[str(F(x, 17)), str(F(y, 17))] for x, y in p]
        scaled = check(dict(xy=q+q[:1]))
        self.assertEqual(scaled["area"], F(20001, 289))
        self.assertEqual(scaled["rows"][0]["side_squared"], F(1, 289))
        self.assertEqual(scaled["rows"][0]["gap"], F(20001, 578))

    def test_mixed_and_continuous_families(self):
        p = [[0, 0], [4, 0], [4, 1], [2, 1], [2, 3], [0, 3]]
        mixed = check(dict(polygon=p))
        self.assertEqual((mixed["isolated"], mixed["nonisolated_components"]), (3, 1))
        rectangle = check(dict(polygon=[[0, 0], [4, 0], [4, 1], [0, 1]]))
        self.assertEqual(rectangle["nonisolated_components"], 1)
        self.assertEqual(rectangle["rows"], [])
        family, = rectangle["families"]
        self.assertEqual(family["gap"], F(1, 2))
        self.assertEqual(family["gap_fraction"], F(1, 8))
        self.assertEqual(len(mixed["families"]), 1)

    def test_family_resampling(self):
        # Cutting the same long edges at new vertices changes the cells.
        for extra in (1, 2, 3):
            polygon = [[0, 0], [extra, 0], [5, 0], [5, 2], [extra+1, 2], [0, 2]]
            out = check(dict(polygon=polygon), details=True)
            family, = out["families"]
            self.assertEqual(family["gap"], 2)
            self.assertEqual(family["gap_fraction"], F(1, 5))
            self.assertEqual(out["rows"], [])

    def test_relabel_and_representatives(self):
        values = [0, F(1, 3), F(-8, 3), F(4, 3)]
        area = F(5)
        for i in range(4):
            self.assertEqual(_phase(values[i:]+values[:i], area), ((-1)**i*F(13, 3)) % area)
        self.assertEqual(_gap(-F(13, 3), area), F(2, 3))
        self.assertEqual(_gap(4*area, area), 0)
        self.assertEqual(_gap(area/2, area), area/2)

    def test_non_jordan(self):
        with self.assertRaises(ValueError):
            check(dict(polygon=[[0, 0], [1, 1], [1, 0], [0, 1]]))
