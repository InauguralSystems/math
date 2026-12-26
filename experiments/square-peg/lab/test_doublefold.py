from fractions import Fraction as F
import unittest

from doublefold import BRACKET, _fold, _minus, _plus, _polynomial, check


class DoubleFoldTests(unittest.TestCase):
    def test_root_and_matching_phases(self):
        a, b = BRACKET
        self.assertLess(_polynomial(a), F("-.008"))
        self.assertGreater(_polynomial(b), F(".001"))
        for q in (a, (a+b)/2, b):
            x, y = _plus(q), _minus(q)
            self.assertEqual(x/(1-x), q)
            self.assertEqual(y/(1-y), q**-19)
            self.assertEqual(x/y-q**16, q*_polynomial(q)/(1+q))

    def test_both_folds(self):
        result = check()
        for name, lower, upper in [("minus", ".025", ".026"), ("plus", ".547", ".549")]:
            a, b = result[name]["x"]
            self.assertTrue(F(lower) < a < b < F(upper))
        self.assertLess(result["minus"]["log_radius_speed"][1], 0)
        self.assertGreater(result["plus"]["log_radius_speed"][0], 0)

    def test_sector_bounds(self):
        report = check()
        phases = report["sectors"]
        self.assertEqual(report["phase_unit"], "pi/2")
        self.assertEqual(phases["W_plus"], [0, F(3, 2)])
        self.assertEqual(phases["Delta"], [F(3, 2), 2])
        self.assertEqual(phases["W_minus"], [3, F(7, 2)])

    def test_fold_rejections(self):
        with self.assertRaises(ArithmeticError):
            _fold((F(1, 3), F(2, 3)), (-2, 2))
        with self.assertRaises(ArithmeticError):
            _fold((F(1, 5), F(1, 4)), (1, 2))


if __name__ == "__main__":
    unittest.main()
