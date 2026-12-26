"""Numerical controls for the square crossings in spiraljump.py."""
import cmath
import math
import unittest

from spiraljump import DIRECTION, OMEGA, _arm, _offset, _order, _phase, _points, _root, _small, check


class SpiralJumpTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = check(details=True)["rows"]

    def test_brackets_and_arm_phases(self):
        for row in self.rows:
            t = row["t"]
            self.assertTrue(row["bracket"][0] < t < row["bracket"][1])
            self.assertTrue(row["bracket_values"][0] > 0 > row["bracket_values"][1])
            ell = t*DIRECTION
            rate = (math.pi/4+ell.imag)/(math.log(2)/2+ell.real)
            self.assertAlmostEqual(rate, OMEGA, places=14)
            direct = _phase(2*cmath.exp(ell)-1)
            self.assertLess(abs(direct-row["delta_offset"]), 1e-15)
            self.assertLess(row["phase_error"], 1e-12)
            self.assertLess(row["square_error"], 1e-12)
        for a, b in zip(self.rows, self.rows[1:]):
            self.assertTrue(15.99 < a["t"]/b["t"] < 16.01)
        with self.assertRaisesRegex(ValueError, "sign change"):
            _root(lambda x: x*x+1, -1, 1)

    def test_squared_lengths_order_and_angles(self):
        for row in self.rows:
            vertices = [complex(*v) for v in row["vertices"]]
            v, s, q, r = vertices
            clocks = row["clocks"]
            self.assertTrue(clocks[0] < 0 < clocks[1] < clocks[2] < clocks[3] < 2)
            self.assertEqual(row["fixed_gap"], clocks[3]-clocks[0])
            sides = [b-a for a, b in zip(vertices, vertices[1:]+vertices[:1])]
            for a, b in zip(sides, sides[1:]+sides[:1]):
                self.assertLess(abs(b-1j*a), 1e-14)
            self.assertAlmostEqual(abs(q-v)**2, 2*abs(r-v)**2)
            self.assertAlmostEqual(abs(s-r)**2, 2*abs(r-v)**2)
            self.assertTrue(-math.pi < cmath.phase(s) < 0 < cmath.phase(r)
                            < math.pi/2 < cmath.phase(v) < math.pi)
            with self.assertRaisesRegex(ArithmeticError, "incoming"):
                _order((v, -s, q, r), row["delta"])

    def test_opposite_branch(self):
        for row in self.rows:
            t, other = row["t"], row["other_t"]
            self.assertTrue(-2*t < other < -t/2)
            self.assertLess(abs(row["other_offset_error"]), 1e-12*abs(row["delta_offset"]))
            # Compare the actual points at the other radius, on both arms.
            s = _points(other)[1]
            for psi in (0, row["delta"]):
                self.assertGreater(abs(_arm(abs(s), psi)-s), abs(s))

    def test_phase_derivatives(self):
        for row in self.rows:
            t = row["t"]
            h = t*1e-5
            for f, name in ((_offset, "delta_rate"), (lambda u: _phase(_small(u)), "phase_rate")):
                finite = (f(t+h)-f(t-h))/(2*h)
                self.assertLess(finite, 0)
                self.assertAlmostEqual(finite/row[name], 1, places=8)

    def test_signed_distance_derivative(self):
        # Independently move the base along both arms at fixed gap and project
        # the two target velocities onto the oriented inward unit normals.
        for row in self.rows:
            p, _, _, r_clock = row["clocks"]
            t, delta = row["t"], row["delta"]
            v, s, q, r = _points(t)
            h = 1e-5
            vp = (_arm(-p-h, delta)-_arm(-p+h, delta))/(2*h)
            rp = (_arm(r_clock+h)-_arm(r_clock-h))/(2*h)
            dt = t*1e-4
            # Subtract phase offsets before adding pi/2 for the tiny rotation.
            turn = (_offset(t+dt)-_offset(t-dt))/2
            mid = (_offset(t+dt)+_offset(t-dt))/2-_offset(t)
            vt = 1j*v*cmath.exp(1j*mid)*math.sin(turn)/dt

            def project(z, velocity):
                tangent = z*(1+1j*OMEGA)
                return (tangent.conjugate()*velocity).imag/abs(tangent)

            a = project(s, vp-1j*(rp-vp))
            b = project(s, vt+1j*vt)
            c = project(q, rp-1j*(rp-vp))
            d = project(q, 1j*vt)
            determinant = a*d-b*c
            self.assertGreater(determinant, 0)
            self.assertAlmostEqual(determinant/row["signed_distance_determinant"], 1, places=6)
            self.assertGreater(row["phase_determinant"], 43)
            self.assertEqual(row["local_sign"], 1)
