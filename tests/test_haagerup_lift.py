"""Exact equations and a wrong-phase control for the two-site lift (HJ20)."""

import unittest

from scripts import haagerup_lift as lift
from scripts import haagerup_overlap as h


class HaagerupLift(unittest.TestCase):
    def test_six_roots(self):
        # Multiplying by the conjugate modulus gives Phi_13.
        a = lift.MODULUS + (h.ONE,)
        b = tuple(h.Scalar((m, -x if m & 1 else x) for m, x in k) for k in a)
        c = [h.ZERO] * 13
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i+j] += x*y
        self.assertEqual(c, [h.ONE]*13)
        self.assertEqual(set(lift.RESIDUES), {i*i % 13 for i in range(1, 13)})
        self.assertEqual(lift.reduce_powers([h.ZERO]*13 + [h.ONE]), lift.ONE)

    def test_unit_and_vacancy(self):
        self.assertEqual(h.fusion(3, 3), h.B)
        for y in h.ALL:
            self.assertEqual(lift.crossing(y, y, 0, 0), lift.ONE)
            for i in h.R:
                self.assertEqual(lift.crossing(y, y, 0, i), lift.ZERO)
                self.assertEqual(lift.crossing(y, y, i, 0), lift.ZERO)
        for i in h.B:
            self.assertEqual(lift.crossing(0, i, i, i), lift.ONE)

    def test_equations(self):
        self.assertEqual(lift.check_unitarity(), 123)
        self.assertEqual(lift.check_hexagons(), 4275)

    def test_twist_by_partial_trace(self):
        for i in h.R:
            twist = lift.ZERO
            for t in h.fusion(i, i):
                entry = h.f(i, i, i, i, 0, t)
                twist = lift.add(twist, lift.scale(
                    h.D*entry*entry, lift.crossing(i, t, i, i)))
            self.assertEqual(twist, lift.power(2))
        self.assertEqual({2*r % 13 for r in lift.RESIDUES}, {2, 5, 6, 7, 8, 11})

    def test_opposite_phase_alone_fails(self):
        def perturbed(y, t, i, j):
            c = lift.crossing(y, t, i, j)
            return lift.adjoint(c) if y in h.R and t in h.G else c

        self.assertEqual(lift.check_unitarity(perturbed), 123)
        with self.assertRaisesRegex(AssertionError, "hexagon"):
            lift.check_hexagons(perturbed)
