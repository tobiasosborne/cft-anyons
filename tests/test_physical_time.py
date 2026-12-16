"""Physical time compared with stage time, finite diagnostics for L57."""
import unittest

import numpy as np


def unitaries(energies, t):
    return np.diag(np.exp(1j*t*energies))


def evolved_average(energies, matrix, t, width):
    """Average of Ad exp(itH) on [t-width,t+width], including the endpoints."""
    difference = energies[:, None] - energies
    return matrix*np.exp(1j*t*difference)*np.sinc(width*difference/np.pi)


def isometry(columns):
    gram, v = np.linalg.eigh(columns.conj().T@columns)
    return (columns@v/np.sqrt(gram))@v.conj().T


class PhysicalTime(unittest.TestCase):
    def test_independent_averages_remove_leakage(self):
        # The third vector escapes. A transition through it survives in A^2
        # even though A has zero physical compression.
        eye = np.eye(3)
        p = eye[:, :2]
        a = eye[[2, 1, 0]].copy()
        a[1, 1] = 0
        start = eye[:, 0]
        self.assertEqual(np.linalg.norm(p.T@a@p), 0)
        for n in (16, 64, 256):
            levels = np.array([0, 3, n*n])
            once = evolved_average(levels, a, .7, 1/n)
            self.assertLessEqual(np.linalg.norm(once@p), 1/n)
            self.assertLessEqual(np.linalg.norm(once@once@start), 1/n**2)
            np.testing.assert_array_equal(evolved_average(levels, a@a, .7, 1/n)@start, start)
            # Width tending to zero too fast leaves essentially the full error.
            too_fast = evolved_average(levels, a, 0, n**-3)
            self.assertGreater(np.linalg.norm(too_fast@start), .99)

    def test_times_and_heat_only_on_the_physical_part(self):
        # Explicit model of an inclusion by tensoring with a fresh vector.
        h = np.array([0, 2, 5])
        j = np.kron(np.eye(3), np.array([[1.], [0.]]))
        a = np.eye(3)[[1, 2, 0]]
        for t in (0., .24, 2.4):
            observed = j@unitaries(h, t)@j.T
            carried = np.kron(unitaries(h, t), np.eye(2))
            np.testing.assert_allclose(observed@j, carried@j)
            self.assertAlmostEqual(np.linalg.norm(observed-carried, ord=2), 1.)
            transported = carried@np.kron(a, np.eye(2))@carried.conj().T
            np.testing.assert_allclose(transported@j, j@unitaries(h, t)@a@unitaries(h, -t))
        heat = np.diag(np.exp(-h))
        self.assertAlmostEqual(np.trace(j@heat@j.T), np.trace(heat))
        self.assertAlmostEqual(np.trace(np.kron(heat, np.eye(2))), 2*np.trace(heat))

    def test_last_band_with_a_growing_physical_cutoff(self):
        rng = np.random.default_rng(57)
        l = np.eye(10)[:, :4]
        for n in (8, 24, 64):
            d = np.diag([0, 1, 2, n])
            a0 = l@d@l.T + np.diag([0.]*4 + [n**2]*3 + [n**3]*3)
            g = rng.normal(size=(10, 10))
            residual = g+g.T
            residual /= n*np.linalg.norm(residual, 2)
            eta = np.linalg.norm(residual, 2)
            a = a0+residual
            eigen, u = np.linalg.eigh(a)
            low = u[:, eigen < n*n/2]
            self.assertEqual(low.shape[1], 4)
            q = low@low.T
            v = isometry(q@l)
            self.assertLessEqual(np.linalg.norm((np.eye(10)-l@l.T)@q, 2),
                                 eta/(n*n-n-eta))
            self.assertLessEqual(np.linalg.norm(v.T@a@v-d, 2),
                                 (2*n+eta)*np.linalg.norm(v-l, 2)+eta)
