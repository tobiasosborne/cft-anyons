"""Finite controls for A15–A17. No convergence is inferred from small rings."""

import unittest

import numpy as np

from scripts.annulus_search import HalfE8, compare, opposite_vacancies, response, step


class HeatSearch(unittest.TestCase):
    def test_complex_refinement_and_local_stationarity(self):
        rng = np.random.default_rng(20261217)

        def random_matrix(n, m):
            return rng.normal(size=(n, m)) + 1j*rng.normal(size=(n, m))

        v = np.linalg.qr(random_matrix(11, 5))[0]
        c = np.exp(-np.arange(5)/2)
        f = np.exp(-np.arange(11)/2)
        c /= np.linalg.norm(c)
        f /= np.linalg.norm(f)
        score = step(c, f, v)
        carried = (v*c) @ v.conj().T
        distance = np.linalg.norm(np.diag(f) - carried)
        self.assertAlmostEqual(distance**2, 2*(1-score.overlap))
        self.assertAlmostEqual(distance**2, score.compressed + score.escape + score.missed)
        self.assertLessEqual(score.missed, 1-score.overlap**2 + 1e-14)
        h, a = np.diag(np.arange(11)), random_matrix(11, 11)
        bracket = h @ a - a @ h
        expectation = np.trace(carried @ carried @ bracket)
        self.assertLessEqual(abs(expectation), 2*distance*np.linalg.norm(bracket, 2))
        with self.assertRaises(ValueError):
            step(c, f, .98*v)
        with self.assertRaises(ValueError):
            step(2*c, f, v)

    def test_extra_copy_without_escape(self):
        c = np.array([.8, .6])
        v = np.eye(4, 2)
        score = step(c, np.tile(c, 2)/np.sqrt(2), v)
        self.assertAlmostEqual(score.overlap, 1/np.sqrt(2))
        self.assertAlmostEqual(score.escape, 0)
        self.assertAlmostEqual(score.missed, .5)

    def test_thermal_response_with_repeated_energies(self):
        # Exchange couples |01> and |10>. In the eigenbasis the two diagonal
        # site probes have just one active frequency pair, +/-4.
        h = np.zeros((4, 4))
        h[1, 2] = h[2, 1] = 2.
        a = np.diag([1., 1., -1., -1.])
        b = np.diag([1., -1., 1., -1.])
        energies, u = np.linalg.eigh(h)
        l = np.exp(-energies/2)
        l /= np.linalg.norm(l)
        root = (u*l) @ u.T
        score = response(root, a, b)
        self.assertAlmostEqual(score, -l[0]*l[-1]*(l[0]-l[-1])**2)
        evolution = (u*np.exp(1j*np.pi*energies/8)) @ u.T
        at = evolution @ a @ evolution.conj().T
        actual = np.trace(np.linalg.matrix_power(root, 4) @ (at @ b - b @ at))
        self.assertAlmostEqual(actual, 2j*(l[0]**4-l[-1]**4))
        self.assertGreater(abs(actual), .1)


class CupSearch(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.coarse, cls.fine = HalfE8(2), HalfE8(4)
        cls.v = cls.fine.insert(cls.coarse)

    def test_cups_through_seam(self):
        v, ring = self.v, self.fine
        self.assertEqual(v.shape, (269, 21))
        np.testing.assert_allclose(v.T @ v, np.eye(21), atol=1e-12)
        for j in (1, 3):
            np.testing.assert_allclose(ring.internal[j] @ v, v, atol=1e-12)
        shifted = ring.boundary[2] @ ring.boundary[0]
        np.testing.assert_allclose(v.T @ (shifted @ v), np.eye(21)/ring.d**4,
                                   atol=1e-12)
        rotated = ring.rotate(v, .55)
        np.testing.assert_allclose(rotated.T @ rotated, np.eye(21), atol=1e-12)

    def test_two_signs_of_boundary_gain(self):
        ring = self.fine
        # A normalised all-vacancy state and one trial pair crossing the cut.
        start = np.ones(len(ring.paths))
        for p in ring.internal:
            start = p @ start
        start /= np.linalg.norm(start)
        lam = ring.d**-2
        for a, g in ((1., 1.), (1., -.7), (0., -1.)):
            total = a*sum(ring.internal) + g*sum(ring.boundary)
            t = g/(2*a + abs(g))
            trial = start + t*(ring.boundary[0] @ start)
            trial /= np.linalg.norm(trial)
            gain = trial @ (total @ trial) - start @ (total @ start)
            expected = lam*(1-lam)*(2*g*t+(g-2*a)*t*t)/(1+(2*t+t*t)*lam)
            self.assertAlmostEqual(gain, expected)
            self.assertGreater(gain, 0)

    def test_interaction_and_frozen_control(self):
        bare, rotated = compare(2, 1., 1., [0., .55])
        self.assertAlmostEqual(bare.overlap, .50723399, places=7)
        self.assertAlmostEqual(rotated.overlap, .80183770, places=7)
        self.assertGreaterEqual(bare.missed, (1-self.fine.d**-2)/2 - 1e-12)
        self.assertAlmostEqual(opposite_vacancies(4, 0., 1.), 0.)
        self.assertAlmostEqual(opposite_vacancies(4, 1., 1.), .00074319223, places=10)

    def test_frozen_partition_function(self):
        # Multiplication by x, basis (1,x,y,t).
        nx = np.array([[0, 1, 0, 0], [1, 1, 1, 0],
                       [0, 1, 2, 1], [0, 0, 1, 0]])
        f, _ = self.fine.spectrum(0., .5)
        z = np.trace(np.linalg.matrix_power(np.eye(4) + np.exp(-2)*nx, 4))
        self.assertAlmostEqual(1/f[0]**2, z)
        self.assertEqual(np.count_nonzero(np.isclose(f, f[0])), 4)


if __name__ == "__main__":
    unittest.main()
