"""Finite controls for A15–A17. No convergence is inferred from small rings."""

import unittest

import numpy as np
from scipy.linalg import expm

from scripts.annulus_search import (HalfE8, commutator_expectations,
                                    commutator_norm, compare, fit_boundary,
                                    fit_cups, opposite_vacancies, response,
                                    step)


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

    def test_alternating_layers_and_cyclic_seam(self):
        v, ring = self.v, self.fine
        lam = ring.d**-2

        def generator(boundary, internal):
            q, p = (ring.projector(i).toarray() for i in (boundary, internal))
            return (q @ p - p @ q)/np.sqrt(lam*(1-lam))

        # Explicit path sites: new internal sites 3, 7; site 0 closes the ring.
        left = generator(2, 3) + generator(6, 7)
        right = generator(4, 3) + generator(0, 7)
        angles = (.31, -.47, .23)
        expected = v
        for angle, k in zip(angles, (left, right, left)):
            expected = expm(angle*k) @ expected
        rotated = ring.rotate(v, angles)
        np.testing.assert_allclose(rotated, expected, atol=1e-11)
        np.testing.assert_allclose(rotated.T @ rotated, np.eye(21), atol=1e-12)
        self.assertGreater(np.linalg.norm(rotated - ring.rotate(v, angles[::-1])), .01)
        np.testing.assert_allclose(ring.rotate(v, .31), ring.rotate(v, [.31, 0.]),
                                   atol=1e-12)

        # K at the seam takes a cup to the normalised (q-lambda) direction.
        k = ring.skew(3, 1).toarray()
        np.testing.assert_allclose(k, generator(0, 7), atol=1e-12)
        np.testing.assert_allclose(k.T, -k, atol=1e-12)
        np.testing.assert_allclose(
            k @ v, (ring.projector(0) @ v - lam*v)/np.sqrt(lam*(1-lam)), atol=1e-12)

    def test_commutators_against_direct_trace_and_energy_slope(self):
        ring, g = self.fine, .7
        roots, u = self.coarse.spectrum(g, 1.)
        inserted = self.v @ u
        carried = ring.rotate(inserted, [.25, .4])
        value = commutator_expectations(ring, g, carried, roots)
        h = ring.hamiltonian(g).toarray()
        rho = (carried*roots**2) @ carried.T
        self.assertAlmostEqual(np.trace(rho), 1)
        for j in range(4):
            for side in (0, 1):
                k = ring.skew(j, side).toarray()
                self.assertAlmostEqual(value[j, side],
                                       np.trace(rho @ (h @ k - k @ h)), places=10)
        np.testing.assert_allclose(value[2:], value[:2], atol=1e-10)

        # d/dangle Tr(rho_angle H) is the sum over the new cells, sign included.
        def energy(angles):
            w = ring.rotate(inserted, angles)
            return np.trace((w*roots**2) @ w.T @ h)

        eps = 1e-5
        slopes = ((energy([eps]) - energy([-eps]))/(2*eps),
                  (energy([0., eps]) - energy([0., -eps]))/(2*eps))
        bare = commutator_expectations(ring, g, inserted, roots)
        for side, slope in enumerate(slopes):
            self.assertAlmostEqual(slope, bare[1::2, side].sum(), places=6)
            self.assertLess(slope, 0)

    def test_frozen_control_and_stationarity_bound(self):
        angles = [0., .55, (.25, .4)]
        ring = self.fine
        steps, values = compare(2, 0., 1., angles, stationary=True)
        np.testing.assert_allclose(values[0], 0, atol=1e-10)
        self.assertGreater(np.abs(values[2]).max(), 1.)
        for g in (0., 1.):
            norm = commutator_norm(ring, g)
            for j in range(4):
                for side in (0, 1):
                    self.assertAlmostEqual(commutator_norm(ring, g, j, side), norm)
            steps, values = compare(2, g, 1., angles, stationary=True)
            for s, value in zip(steps, values):
                self.assertLessEqual(np.abs(value).max()/(2*norm),
                                     np.sqrt(2*(1-s.overlap)) + 1e-12)

    def test_two_sided_choice(self):
        one, padded, two = compare(2, 1., 1., [.55, (.55, 0.), (.25, .4)])
        self.assertAlmostEqual(one.overlap, .80183770, places=7)
        self.assertAlmostEqual(padded.overlap, one.overlap)
        self.assertAlmostEqual(two.overlap, .93046396, places=7)

    def test_relative_entropy_fit(self):
        beta, ring = 1., self.fine
        bare, one, two = fit_cups(1., beta, [0., .55, (.25, .4)])
        self.assertAlmostEqual(bare.threshold, .252898, places=6)
        self.assertEqual(bare.coupling, 0.)
        self.assertAlmostEqual(bare.mean, ring.d**-2, places=12)
        self.assertGreater(bare.threshold - bare.mean, 1e-5)
        self.assertAlmostEqual(one.coupling, .962664, places=6)
        self.assertAlmostEqual(two.coupling, 1.030894, places=6)

        # A25.3 (4) from the 4 by 4 cell matrix on the even heights.
        adjacency = np.zeros((8, 8))
        for a, b in [(i, i+1) for i in range(6)] + [(4, 7)]:
            adjacency[a, b] = adjacency[b, a] = 1
        m = (adjacency @ adjacency)[np.ix_((0, 2, 4, 6), (0, 2, 4, 6))]
        t = m + (np.exp(4*beta) - 1)*np.eye(4)
        excess = np.trace((m - m @ m/ring.d**2) @ t @ t)
        self.assertAlmostEqual(
            bare.threshold, ring.d**-2 + excess/np.trace(np.linalg.matrix_power(t, 4)),
            places=12)

        # Phi again from dense exponentials, and the bound A25.1 (2).
        roots, u = self.coarse.spectrum(1., beta)
        carried = ring.rotate(self.v @ u, .55)
        sigma = (carried*roots**2) @ carried.T

        def phi(g):
            h = ring.hamiltonian(g).toarray()
            return (np.sum(roots**2*np.log(roots**2)) + beta*np.trace(sigma @ h)
                    + np.log(np.trace(expm(-beta*h))))

        self.assertAlmostEqual(one.objective, phi(one.coupling), places=9)
        for shift in (-.01, .01):
            self.assertGreater(phi(one.coupling + shift), one.objective)
        f, w = ring.spectrum(one.coupling, beta)
        overlap = step(roots, f, w.T @ carried).overlap
        self.assertLessEqual(-2*np.log(overlap), one.objective)

        # A smaller box clips the same minimiser to its upper end.
        clipped = fit_boundary(ring, beta, carried, roots, upper=.5)
        self.assertEqual(clipped.coupling, .5)
        self.assertAlmostEqual(clipped.objective, phi(.5), places=9)
        self.assertGreater(clipped.objective, one.objective)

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
