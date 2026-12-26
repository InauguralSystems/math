"""Proof draft A62 / L85. Splitting by the three arcs."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

from insertions import insertions, main

SAMPLE = Path(__file__).parent / "examples/insertions.json"
BENT = [[0, 0], [4, 0], [1, 1], [0, 4]]


def run_gap(h, polygon=None):
    return insertions(dict(gap=h, polygon=polygon or json.loads(SAMPLE.read_text())["polygon"]))


class InsertionTests(unittest.TestCase):
    def test_cancellation(self):
        result = insertions(json.loads(SAMPLE.read_text()))
        self.assertEqual(result["status"], "Proof draft")
        self.assertEqual(result["verified"], 18)
        y = result["rows"]["y"]
        self.assertEqual(y["mixed"], dict(AB=-1, BD=0, DA=1))
        self.assertEqual(y["square_sums"], y["mixed"])
        self.assertEqual(y["interior_degree"], 0)
        reverse = run_gap("9/10")["rows"]["y'"]
        self.assertEqual(reverse["mixed"], dict(AD=-1, DB=0, BA=1))

    def test_signed(self):
        for gap, key, expected in [
                ("7/40", "x", dict(AB=-1, BD=2, DA=0)),
                ("33/40", "z", dict(AB=0, BD=-2, DA=1)),
                ("13/20", "z'", dict(AD=0, DB=0, BA=1))]:
            row = run_gap(gap)["rows"][key]
            self.assertEqual(row["mixed"], expected)
            self.assertEqual(sum(expected.values()), row["interior_degree"])
            self.assertEqual(row["square_sums"], expected)

    def test_bends_and_vertices(self):
        for h in ["1/1000", "1/3", "999/1000"]:
            result = run_gap(h, BENT)
            self.assertEqual(result["verified"], 18)
            row = result["rows"]["x"]
            self.assertEqual(row["mixed"]["BD"], -2 if h == "1/3" else 0)
        self.assertTrue(any(not e["degree"] for group in
                            run_gap("1/3", BENT)["rows"]["y"]["labelings"].values() for e in group))

    def test_witness(self):
        result = run_gap("1/2", BENT)
        self.assertEqual(result["verified"], 15)
        y = result["rows"]["y"]
        self.assertEqual(y["comparison"], "inconclusive")
        self.assertEqual((y["witness"]["times"]["D"]-y["witness"]["times"]["B"]) % 1, F(1, 2))
        self.assertNotIn("mixed", y)

    def test_continuum(self):
        result = run_gap("1/3", [[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]])
        self.assertEqual(result["verified"], 0)
        for row in result["rows"].values():
            self.assertIn("continuous_square_family", row["reasons"])
            self.assertIn("mixed", row)
            self.assertNotIn("square_sums", row)

    def test_stdin(self):
        stream = StringIO()
        with patch.object(sys, "stdin", StringIO(SAMPLE.read_text())), redirect_stdout(stream):
            self.assertEqual(main(["-"]), 0)
        self.assertEqual(json.loads(stream.getvalue())["verified"], 18)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            run_gap("0")
        with self.assertRaises(ValueError):
            run_gap("1/4", BENT[::-1])
