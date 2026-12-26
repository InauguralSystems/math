"""Proof draft A34 (L57). Coverage, exact certificates and independent square search."""
from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

from directions import check
from search import search
from width import edges, side


BASE = Path(__file__).resolve().parent
EXAMPLE = BASE / "examples" / "directions.json"


def sample():
    return json.loads(EXAMPLE.read_text(encoding="utf8"), parse_float=F)


def rectangle(w, h):
    return [[0, 0], [w, 0], [w, h], [0, h]]


def direct_parameters(data):
    result = search(data)
    values = set()
    for square in result["squares"]:
        a, b = [square["vertices"][k] for k in "XY"]
        x, y = (F(p)-F(q) for p, q in zip(a, b))
        # Directions 0 and 1 are the same direction modulo a quarter turn.
        for _ in range(4):
            if x >= 0 and y >= 0:
                values.add(y/(x+y))
            x, y = -y, x
    return values, result["finite_list_complete"]


class DirectionTests(unittest.TestCase):
    def verify(self, out):
        boundary = list(edges(out["polygon"]))
        combined = []
        for piece in out["cover"]:
            lo, hi = piece["interval"]
            if combined and lo <= combined[-1][1]:
                self.assertGreater(hi, combined[-1][1])
                combined[-1][1] = hi
            else:
                combined.append([lo, hi])
            for t, end in zip((lo, hi), piece["endpoints"], strict=True):
                x, y = end["center"]
                u, v = end["diagonal"]
                self.assertTrue(u >= 0 and v >= 0 and u+v > 0)
                self.assertEqual(v/(u+v), t)
                for i in piece["edges"]:
                    p = x+u, y+v
                    self.assertEqual(side(*boundary[i], p), 0)
                    self.assertTrue(all(side(a, b, p) >= 0 for a, b in boundary))
                    u, v = -v, u
        self.assertEqual(combined, out["covered"])
        self.assertEqual(out["all_directions"], combined == [[0, 1]])
        self.assertEqual(out["verified"], not out["all_directions"])
        if out["verified"]:
            missing = out["missing"]
            a, b = missing["open_interval"]
            t = missing["t"]
            self.assertTrue(0 <= a < t < b <= 1)
            self.assertEqual(missing["diagonal"], [1-t, t])
            self.assertTrue(all(hi <= a or lo >= b for lo, hi in combined))

    def test_clipped_square(self):
        out = check(sample())
        self.verify(out)
        self.assertEqual(out["status"], "Proof draft")
        self.assertEqual(out["covered"], [[0, F(1, 3)], [F(1, 2)]*2, [F(2, 3), 1]])
        self.assertEqual(out["missing"]["t"], F(5, 12))
        self.assertGreater(out["counts"]["singular"], 0)
        self.assertEqual(out["cover"][1]["endpoints"][0]["center"], [F(7, 4)]*2)

    def test_square_and_octagon_cover_all_directions(self):
        for poly in (rectangle(3, 3),
                     [[1, 0], [2, 0], [3, 1], [3, 2], [2, 3], [1, 3], [0, 2], [0, 1]]):
            out = check({"polygon": poly})
            self.verify(out)
            self.assertTrue(out["all_directions"])
            self.assertIsNone(out["missing"])
            self.assertFalse(out["verified"])

    def test_sharp_aspect_and_moving_center(self):
        square = check({"polygon": rectangle(4, 4)})
        self.assertEqual(square["aspect_squared"], 2)
        long_box = check({"polygon": rectangle(4, 3)})
        self.assertGreater(long_box["aspect_squared"], 2)
        self.assertIsNotNone(long_box["missing"])
        poly = [[4, 0], [3.5, 3], [0, 4], [-2.5, 3],
                [-4, 0], [-2.5, -3], [0, -4], [3.5, -3]]
        out = check({"polygon": poly})
        self.verify(out)
        self.assertTrue(out["all_directions"])
        self.assertEqual(out["aspect_squared"], F(477, 392))

    def test_translating_squares_one_direction(self):
        data = {"polygon": rectangle(4, 2)}
        out = check(data)
        self.verify(out)
        self.assertEqual(out["covered"], [[F(1, 2)]*2])
        self.assertFalse(direct_parameters(data)[1])

    def test_distinct_coordinates_extremely_close_to_square(self):
        eps = F(1, 10**50)
        out = check({"xy": rectangle(1+eps, 1)})
        self.verify(out)
        self.assertEqual(out["covered"], [[F(1, 2)]*2])

    def test_polygon_order_collinear_and_rescaling(self):
        data = sample()
        poly = list(reversed(data["polygon"]))
        self.assertEqual(check(data), check({"xy": poly+[poly[0]]}))
        poly = [[0, 0], [1, 0], [4, 0], [4, 3], [3, 4], [0, 4]]
        scaled = [[F(3, 7)*x+11, F(3, 7)*y-9] for x, y in poly]
        for raw in (poly, scaled):
            out = check({"xy": raw})
            self.verify(out)
            self.assertEqual(out["covered"], check(data)["covered"])

    def test_rotation_exchanges_axis_and_diagonal(self):
        poly = [[x-y, x+y] for x, y in rectangle(7, 3)]
        out = check({"polygon": poly})
        self.verify(out)
        self.assertEqual(out["covered"], [[0, 0], [1, 1]])
        self.assertEqual(out["missing"]["diagonal"], [F(1, 2)]*2)

    def test_independent_segment_search(self):
        for poly in ([[0, 0], [4, 0], [0, 3]],
                     [[0, 0], [1, 0], [3, 2], [2, 3], [-1, 2]],
                     [[0, 0], [2, 1], [3, 5], [1, 8], [-2, 7], [-3, 2]],
                     sample()["polygon"], rectangle(3, 2), rectangle(1, 1)):
            data = {"polygon": poly}
            out = check(data)
            self.verify(out)
            values, complete = direct_parameters(data)
            self.assertTrue(values)
            for t in values:
                self.assertTrue(any(a <= t <= b for a, b in out["covered"]))
            if complete:
                self.assertEqual(out["covered"], [[t, t] for t in sorted(values)])

    def test_pruning_against_all_assignments(self):
        for poly in (sample()["polygon"], [[0, 0], [3, 0], [1, 2]], rectangle(1, 1)):
            data = {"polygon": poly}
            out = check(data)
            with patch("directions._eligible", return_value=(0, 1)):
                full = check(data)
            self.assertEqual(full["counts"]["systems"], len(poly)**4)
            self.assertLess(out["counts"]["systems"], full["counts"]["systems"])
            self.assertEqual(out["covered"], full["covered"])

    def test_bad_input(self):
        for data in (None, [], {}, {"xy": [], "polygon": []}, {"xy": [[0, 0]]},
                     {"polygon": [[0, 0], [1, 1], [2, 2]]},
                     {"polygon": [[0, 0], [1, 0], [0, True]]},
                     {"polygon": [[0, 0], [1, 0], [0, "3/0"]]},
                     {"polygon": [[0, 0], [3, 0], [1, 1], [3, 3], [0, 3]]},
                     {"polygon": [[0, 0], [0, 1], [1, 1], [0, 1], [1, 0]]}):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data)

    def test_cli(self):
        def run(source, raw=None):
            return subprocess.run([sys.executable, "-B", str(BASE/"directions.py"), source],
                                  input=raw, text=True, capture_output=True)

        output = run(str(EXAMPLE))
        self.assertEqual(output.returncode, 0)
        self.assertEqual(json.loads(output.stdout)["missing"]["t"], "5/12")
        raw = '{"xy":[[0,0],[1,0],[1,1],[0,1]]}'
        self.assertEqual(run("-", raw).returncode, 1)
        narrow = raw.replace("[1,", "[1.000000000000000000000000001,")
        self.assertEqual(run("-", narrow).returncode, 0)
        self.assertEqual(run("-", "null").returncode, 2)
        self.assertEqual(run("-", "{").returncode, 2)


if __name__ == "__main__":
    unittest.main()
