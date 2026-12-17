"""Finite diagnostics for L60–L61 and the HJ24 vacuum cutoff."""
from fractions import Fraction
import unittest

import numpy as np


def time_box(energies, a, centre, radius):
    gaps = energies[:, None] - energies
    return np.exp(1j*centre*gaps)*np.sinc(radius*gaps/np.pi)*a


def thermal_test(e_in, e_out, a, beta, radius):
    gaps = e_out[:, None] - e_in
    weights = np.exp(-beta*e_in)
    return 2*np.sum(weights*np.abs(a)**2*(1-np.sinc(radius*gaps/np.pi)))


class ThermalProbes(unittest.TestCase):
    def test_compressed_clock_subtraction_can_exclude_the_vacuum(self):
        # L41, uniform position wave and a spin vacuum. Only the idle
        # component hops. In the plane (idle, equal nonidle coordinates)
        # the two basis vectors have squared lengths 1 and r. The history
        # is (n**2, 1). Any positive clock form killing that history is a
        # positive multiple of (x - n**2*y)**2 on this plane.
        for n in (4, 8, 24):
            r = 2*n - 1
            b = Fraction(2*r, n**4 + r)
            for weight in (1, n**68):
                aa = weight - b
                ab = -weight*n**2
                bb = weight*n**4 + r*(2-b)
                self.assertEqual(n**4*aa + 2*n**2*ab + bb, 0)
                # The exact sign is lost by subtracting two large floats.
                self.assertLess(aa*bb - ab**2, 0)

        # A regular cutoff inside a gap. The scalar correction restores
        # the missing ground state without changing a single frequency.
        e = np.array([-1.e-7, 1., 8.])
        shifted = e - e.min()
        band = lambda h: (0 <= h) & (h <= .5)
        self.assertFalse(band(e).any())
        np.testing.assert_array_equal(band(shifted), [True, False, False])
        np.testing.assert_allclose(shifted[:, None]-shifted, e[:, None]-e)

    def test_autocorrelation_in_unequal_sectors(self):
        rng = np.random.default_rng(60)
        e_in = np.array([0., .5, .5, 1., 7.])
        e_out = np.array([.5, 1., 41.])
        a = rng.normal(size=(3, 5))+1j*rng.normal(size=(3, 5))
        a /= np.linalg.norm(a, 2)
        beta, radius, r = .8, .2, 1.
        delta = thermal_test(e_in, e_out, a, beta, radius)
        self.assertGreaterEqual(delta, np.exp(-beta*r)*np.linalg.norm(a[2:, :4], 2)**2)
        # Compare with direct positive-time weighted matrix norms.
        nodes, weights = np.polynomial.legendre.leggauss(32)
        direct = 0.
        for x, w in zip(nodes, weights):
            t = x*radius
            b = np.diag(np.exp(1j*t*e_out))@a@np.diag(np.exp(-1j*t*e_in))-a
            direct += w/2*np.trace(np.diag(np.exp(-beta*e_in))@b.conj().T@b).real
        self.assertAlmostEqual(delta, direct, places=12)

    def test_one_way_and_two_way_thermal_test(self):
        # The forward map vanishes on the ground state, but its adjoint
        # makes an escaping state. Weak compression alone sees neither.
        a = np.array([[0., 1.], [0., 0.]])
        for gap in (100., 500., 2000.):
            e = np.array([0., gap])
            self.assertLess(thermal_test(e, e, a, 1., .1), 1.e-30)
            self.assertGreater(thermal_test(e, e, a.T, 1., .1), 1.8)
            self.assertEqual((a@a.T)[0, 0], 1)
            self.assertEqual(a[0, 0], 0)

    def test_one_smeared_commutator_needs_two_projections(self):
        # Two strictly disjoint microscopic probes. The intermediate
        # excited states share an energy, so one time average cannot
        # suppress a zero-frequency transition between them.
        flip = np.array([[0., 1.], [1., 0.]])
        a, b = np.kron(flip, np.eye(2)), np.kron(np.eye(2), flip)
        np.testing.assert_array_equal(a@b, b@a)
        eye = np.eye(4)
        for gap in (100., 500., 2000.):
            e = np.array([0., gap, gap, gap])
            aa = time_box(e, a, .4, .1)
            bb = time_box(e, b, .2, .1)
            once = (aa@b-b@aa)@eye[:, 0]
            twice = (aa@bb-bb@aa)@eye[:, 0]
            self.assertEqual(once[0], 0)
            self.assertGreater(abs(once[-1]), .9)
            self.assertLessEqual(np.linalg.norm(twice), 20/gap)

    def test_independent_smearing_works_even_for_moving_probes(self):
        rng = np.random.default_rng(61)
        for gap in (25., 250., 2500.):
            energies = np.array([0., 1., gap, gap+.25, 2*gap])
            # Oscillate the entire high sector and keep the compression fixed.
            a, b = rng.normal(size=(5, 5)), rng.normal(size=(5, 5))
            a[:2, :2] = np.array([[0., .5], [1., .1]])
            b[:2, :2] = np.array([[1., .25], [-.5, -.8]])
            for m in (a, b):
                m[2:, :] /= 5
                m[:2, 2:] /= 5
            aa = time_box(energies, a, .25, .6)
            bb = time_box(energies, b, -.2, .3)
            limit = np.eye(5)[:, :2]@aa[:2, :2]@bb[:2, :2]
            lhs = (aa@bb)[:, :2]
            bound = (1/.6+1/.3)*np.linalg.norm(a)*np.linalg.norm(b)/(gap-1)
            self.assertLessEqual(np.linalg.norm(lhs-limit), bound)
