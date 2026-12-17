"""Small exact spectral controls for the order of limits in L83 and L84."""
import unittest

import numpy as np


class LocalTimeLimit(unittest.TestCase):
    def test_changing_the_representative_recovers_ordered_products(self):
        # The cycle leaks in both directions. Its compression has only the
        # first step. Averaging at a width between the two time scales
        # damps transitions into and out of level n.
        cycle = np.roll(np.eye(3), 1, axis=0)
        v = np.eye(3)[:, :2]
        target = v.T @ cycle @ v
        self.assertEqual(np.linalg.norm(v.T @ cycle.T @ cycle @ v - target.T @ target), 1.)
        for n in (16, 100, 1600):
            energy = np.array([0., 1., n])
            gaps = energy[:, None] - energy
            width = 1/np.sqrt(n)
            averaged = np.sinc(gaps*width/np.pi)*cycle
            for b, a in ((averaged, target), (averaged.T, target.T)):
                self.assertLess(np.linalg.norm(b @ v - v @ a, 2), 2*width)
                self.assertLess(np.linalg.norm(b.T @ b @ v - v @ a.T @ a, 2), 4*width)

    def test_temperature_boundary_in_the_spectral_extraction(self):
        # At beta=1 one unit of heat escapes in the tail. For t>1 it vanishes.
        for n in (4, 16, 256):
            levels = np.r_[0., np.full(n, np.log(n))]
            z = np.exp(-levels).sum()
            self.assertAlmostEqual(z, 2.)
            for t in (1.25, 2., 3.):
                heat = np.exp(-t*levels)
                self.assertAlmostEqual(heat[1:].sum(), n**(1-t))
                for k in (1, 3, n//2):
                    self.assertLessEqual(heat[k:].sum(), z*(z/(k+1))**(t-1))

    def test_initial_cancellation_and_the_cost_of_a_distant_bit(self):
        # The operation commutes with detection. The Hamiltonian breaks
        # the cancellation, with equality in L84's escaping-tail bound.
        ground, eta, high = np.eye(3)
        for q in (0.05, 0.25, 0.5, 0.9):
            b = np.sqrt(q)*eta + np.sqrt(1-q)*high
            sent = np.sqrt(1-q)*eta - np.sqrt(q)*high
            detector = np.outer(b, b)
            kick = np.outer(ground, sent) + np.outer(sent, ground) + detector
            np.testing.assert_allclose(kick.T @ kick, np.eye(3), atol=1e-14)
            np.testing.assert_allclose(detector @ kick, kick @ detector, atol=1e-14)
            self.assertAlmostEqual(np.linalg.norm(detector @ kick @ ground), 0.)
            a = eta @ kick @ ground
            self.assertAlmostEqual((high @ sent)**2, q*a*a/(1-q))
            for s in (1., 1e-5):
                # Full periods give zero cross term. Sample away from
                # endpoints and without aliasing the relative frequency.
                t = (np.arange(127)+0.5)*s/127
                for cycles in (1, 11, 59):
                    gap = 2*np.pi*cycles/s
                    states = sent*np.exp(-1j*np.outer(t, [0., 1., 1+gap]))
                    mean = np.mean(np.abs(states @ b)**2)
                    self.assertAlmostEqual(mean, 2*q*(1-q))
                    self.assertGreater(mean, q*a*a)
                    # A shrinking time interval cannot be used in (2).
                    early = sent*np.exp(-1j*np.array([0., 1., 1+gap])/gap**2)
                    ratio = abs(early @ b)**2/(q*(1-q)/gap**2)
                    self.assertAlmostEqual(ratio, np.sinc(1/(2*np.pi*gap))**2)


if __name__ == "__main__":
    unittest.main()
