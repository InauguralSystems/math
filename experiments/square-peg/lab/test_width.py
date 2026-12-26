"""Proof draft A33 (L56). Exact geometry and CLI controls for finite snapshots."""
from fractions import Fraction as F
from itertools import combinations
import json
from pathlib import Path
import subprocess
import sys
import unittest

from width import check, dimensions, dist2, dot, frame_measurements, point, polygon, sub


BASE = Path(__file__).resolve().parent
SAMPLE = BASE / "examples" / "width.json"
BILLION = 10**9


def example():
    return json.loads(SAMPLE.read_text(encoding="utf8"), parse_float=F)


def triangle(width=BILLION, height=1):
    return [[0, 0], [width, 0], [F(width, 3), height]]


def rectangle(width, height):
    return [[0, 0], [width, 0], [width, height], [0, height]]


def series(*polys):
    return {"snapshots": list(polys)}


class WidthTests(unittest.TestCase):
    def test_scalene_sample(self):
        data = example()
        out = check(data)
        self.assertTrue(out["verified"])
        self.assertEqual(out["status"], "Proof draft")
        self.assertTrue(all(step["strict"] for step in out["inclusions"]))
        for raw in data["snapshots"]:
            sides = {dist2(a, b) for a, b in combinations(map(point, raw), 2)}
            self.assertEqual(len(sides), 3)  # no reflection axis
        first, _, last = out["snapshots"]
        self.assertEqual(first["diameter_squared"], 4*BILLION**2)
        self.assertEqual(first["width_squared"], 1)
        self.assertEqual(last["area"], 3145000000)
        frame = out["block"]
        self.assertTrue(frame["area_chain_ok"])
        self.assertEqual(frame["span_limit_squared"], 64)
        rows = frame["measurements"]
        self.assertEqual([r["vertical_span_squared"] for r in rows], [1, F(64, 25), 4])
        self.assertEqual(rows[2]["triangle_area_sum"], 2*BILLION)
        self.assertEqual(rows[2]["max_fibre_squared"], F(629, 320)**2)
        self.assertEqual(rows[2]["fibre_endpoints"],
                         [(700000000, F(-117, 320)), (700000000, F(8, 5))])
        self.assertGreater(rows[2]["max_fibre_squared"], last["width_squared"])

    def test_aligned_and_oblique_scales(self):
        data = example()
        before = check(data)
        data["snapshots"] = [
            [[x-y+F(1, 7), x+y-5] for x, y in map(point, raw)]
            for raw in data["snapshots"]]
        after = check(data)
        self.assertTrue(after["verified"])
        p, q = after["block"]["starting_diameter"]
        for old, new in zip(before["snapshots"], after["snapshots"]):
            for field in ("diameter_squared", "width_squared", "area"):
                self.assertEqual(new[field], 2*old[field])
        for old, new in zip(before["block"]["measurements"], after["block"]["measurements"]):
            a, b = new["fibre_endpoints"]
            self.assertEqual(dot(sub(b, a), sub(q, p)), 0)
            self.assertEqual(dist2(a, b), new["max_fibre_squared"])
            self.assertEqual(new["max_fibre_squared"], 2*old["max_fibre_squared"])
            self.assertEqual(new["vertical_span_squared"], 2*old["vertical_span_squared"])

    def test_threshold_tangencies_and_both_growth_equalities(self):
        out = check(series(triangle(), triangle(2*BILLION, 2)))
        self.assertTrue(out["verified"])
        self.assertFalse(out["inclusions"][0]["strict"])
        self.assertEqual(out["block"]["diameter_ratio_squared"], 4)
        self.assertEqual(out["block"]["width_ratio_squared"], 4)
        skinny = triangle(BILLION-F(1, 10**40))
        fail = check(series(skinny, skinny))
        self.assertFalse(fail["aspect_ok"])
        self.assertFalse(fail["verified"])

    def test_independent_growth_failures_and_span_failure(self):
        long = check(series(rectangle(BILLION, 1), rectangle(3*BILLION, 1)))
        self.assertFalse(long["block"]["diameter_growth_ok"])
        self.assertTrue(long["block"]["width_growth_ok"])
        self.assertFalse(long["verified"])
        tall = check(series(rectangle(20*BILLION, 1), rectangle(20*BILLION, 10)))
        self.assertTrue(tall["aspect_ok"])
        self.assertTrue(tall["block"]["diameter_growth_ok"])
        self.assertFalse(tall["block"]["width_growth_ok"])
        self.assertFalse(tall["block"]["measurements"][1]["span_bound_ok"])
        self.assertFalse(tall["verified"])

    def test_selected_block_and_global_conditions(self):
        data = series(rectangle(BILLION, 1), rectangle(3*BILLION, 1), rectangle(4*BILLION, 1))
        self.assertFalse(check(data)["verified"])
        subset = check(dict(data, block=[1, 2]))
        self.assertTrue(subset["verified"])
        self.assertEqual([r["index"] for r in subset["block"]["measurements"]], [1, 2])
        data["snapshots"][0] = rectangle(1, 1)
        self.assertFalse(check(dict(data, block=[1, 2]))["verified"])

    def test_rectangular_tied_diameters_and_vertical_fibre_edges(self):
        w = BILLION
        raw = rectangle(w, 1)
        out = check(series(raw, raw))
        row = out["block"]["measurements"][0]
        self.assertEqual(row["max_fibre_squared"], F(w*w+1, w*w))
        self.assertEqual(row["vertical_span_squared"], F(4*w*w, w*w+1))
        aligned = frame_measurements(polygon(raw), [point([0, 0]), point([w, 0])], 1, 1)
        self.assertEqual(aligned["fibre_endpoints"], [(0, 0), (0, 1)])
        self.assertEqual(aligned["max_fibre_squared"], 1)

    def test_support_width_for_triangle_with_nonhorizontal_base(self):
        poly = polygon([[0, 0], [3, 0], [0, 4]])
        size = dimensions(poly)
        self.assertEqual(size["diameter_squared"], 25)
        self.assertEqual(size["width_squared"], F(12, 5)**2)
        self.assertEqual(size["area"], 6)
        self.assertEqual(set(size["width_edge"]), {(3, 0), (0, 4)})

    def test_nonnesting_and_witness(self):
        small = rectangle(BILLION, 1)
        shifted = [[x+1, y] for x, y in small]
        out = check(series(small, shifted))
        self.assertFalse(out["verified"])
        self.assertFalse(out["nested"])
        self.assertIn(out["inclusions"][0]["outside_vertex"], [(0, 0), (0, 1)])
        self.assertFalse(out["block"]["measurements"][1]["contains_start_diameter"])

    def test_orientation_closure_and_collinear_vertices(self):
        data = example()
        before = check(data)
        for raw in data["snapshots"]:
            raw.reverse()
            raw.append(raw[0])
        self.assertEqual(check(data), before)
        raw = [[0, 0], [1, 0], [BILLION, 0], [BILLION, 1], [0, 1]]
        self.assertTrue(check(series(raw, raw))["verified"])

    def test_invalid_input_and_boundary_order(self):
        bad = [[[0, 0], [1, 1], [2, 2]],
               [[0, 0], [2, 0], [1, 1], [2, 2], [0, 2]],
               [[0, 0], [2, 0], [1, 0], [2, 2], [0, 2]],
               [[0, 0], [1, 2], [2, 0], [0, 1], [2, 1]],
               [[0, 0], [1, 0], [1, 1], [1, 0], [0, 1]],
               [[0, False], [1, 0], [0, 1]],
               [[0, "1/0"], [1, 0], [0, 1]], [], None]
        for raw in bad:
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                check(series(raw, triangle()))
        for data in (None, {}, series(triangle()), dict(example(), block=[1, 1]),
                     dict(example(), block=[0, 3]), dict(example(), block=[True, 2]),
                     dict(example(), block=[1, 0]), dict(example(), block=["0", 1])):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_cli_decimal_threshold_and_exit_statuses(self):
        def run(source, content=None):
            return subprocess.run([sys.executable, "-B", str(BASE/"width.py"), source],
                                  input=content, capture_output=True, text=True)
        self.assertEqual(run(str(SAMPLE)).returncode, 0)
        raw = '{"snapshots": [[[0,0],[1000000000,0],[1,1]],[[0,0],[1000000000,0],[1,1]]]}'
        self.assertEqual(run("-", raw).returncode, 0)
        bad = run("-", raw.replace("1000000000", "999999999.999999999999999999999999999999"))
        self.assertEqual(bad.returncode, 1)
        self.assertFalse(json.loads(bad.stdout)["aspect_ok"])
        self.assertEqual(run("-", "{}").returncode, 2)
        self.assertEqual(run("-", "{").returncode, 2)


if __name__ == "__main__":
    unittest.main()
