from fractions import Fraction as F
import unittest

from spiralgates import _box, _exp, _out, _trig, check


class SpiralGatesTests(unittest.TestCase):
    def test_full_enclosures(self):
        report = check()
        self.assertEqual(report["time"], (F(".429"), F(".432")))
        self.assertEqual(report["rate"], (F("2.266"), F("2.267")))
        margins = dict(x=(".856", ".869"), y=("1.268", "1.279"),
                       kernel_rate=("2.26618006", "2.26618009"),
                       F_X_start=(".042", ".051"), F_X_end=("-.039", "-.030"),
                       F_W=("1.477", "1.503"))
        for key, (a, b) in margins.items():
            lo, hi = report[key]
            self.assertIsInstance(lo, F)
            self.assertIsInstance(hi, F)
            self.assertTrue(F(a) < lo <= hi < F(b), key)

    def test_outward_rounding(self):
        self.assertEqual(_out(-F(1, 3), -F(1, 4), 10), (F("-.4"), F("-.2")))
        self.assertEqual(_out(F(1, 3), F(1, 3), 10), (F(".3"), F(".4")))

    def test_series_brackets(self):
        t = F(1, 2)
        for bounds, value in [(_exp(t), "1.648721270700128"),
                              (_trig(t, 0), ".877582561890373"),
                              (_trig(t, 1), ".479425538604203")]:
            self.assertLess(bounds[0], F(value))
            self.assertGreater(bounds[1], F(value))

    def test_domain(self):
        with self.assertRaises(ValueError):
            _box(F(".4"), F(".5"))
        with self.assertRaises(ArithmeticError):
            _box(F(".1"), F(".12"))


if __name__ == "__main__":
    unittest.main()
