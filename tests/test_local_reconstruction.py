"""Finite diagnostics for the operator and positivity tests in L78–L79."""

import unittest

import numpy as np

from scripts.local_reconstruction import exterior_distance, unitary_test


X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])


class LocalReconstruction(unittest.TestCase):
    def test_singular_comparison_with_multiplicities(self):
        blocks = [(3, 2), (1, 4), (2, 1)]
        rows = sum(a*b for a, b in blocks)
        rng = np.random.default_rng(20261217)

        def sample(n, m):
            return rng.normal(size=(n, m)) + 1j*rng.normal(size=(n, m))

        for rank in (1, 3, 5):
            for _ in range(4):
                v = sample(rows, rank) @ sample(rank, 5) / 10
                u = np.linalg.qr(sample(5, 5))[0]
                r = sample(5, 5)
                r /= np.linalg.norm(r)
                rho = r @ r.conj().T
                score, error_sq, w = unitary_test(v, u, rho, blocks)
                x, y = v @ u @ r, v @ r
                b = np.linalg.norm(x)**2 + np.linalg.norm(y)**2
                self.assertAlmostEqual(b - 2*score, np.linalg.norm(w @ y - x)**2)
                np.testing.assert_allclose(w.conj().T @ w, np.eye(rows), atol=1e-12)
                distance = exterior_distance(x, y, blocks)
                self.assertLessEqual(error_sq, distance + 1e-12)
                self.assertLessEqual(distance**2, 2*b*error_sq + 1e-12)

    def test_reference_detects_mark_even_for_maximally_mixed_input(self):
        # The mark is inside or outside and carries one of two labels.
        for alpha in (0, 0.125, 0.5, 0.9, 1):
            v = np.zeros((3, 3, 2))
            v[1:, 0] = np.sqrt(alpha)*np.eye(2)
            v[0, 1:] = np.sqrt(1-alpha)*np.eye(2)
            v = v.reshape(9, 2)
            r = np.eye(2)/np.sqrt(2)
            for u, expected in ((X, alpha), (Z, alpha), (np.eye(2), 1)):
                x, y = v @ u @ r, v @ r
                np.testing.assert_allclose(x @ x.T.conj(), y @ y.T.conj(), atol=1e-14)
                score, error, _ = unitary_test(v, u, r @ r, [(3, 3)])
                self.assertAlmostEqual(score, expected)
                self.assertAlmostEqual(error, 2*(1-expected))
                self.assertAlmostEqual(exterior_distance(x, y, [(3, 3)]), error)

    def test_positive_lift_can_reverse_order(self):
        def lift(a):
            return np.kron(np.diag([1, 0]), a) + np.kron(np.diag([0, 1]), a.T)

        for t in (0, 1e-3, 0.2, 1):
            v = np.vstack([np.sqrt(1-t*t)*np.eye(2), t*np.eye(2)])
            self.assertAlmostEqual(np.linalg.norm(lift(Y) @ v - v @ Y, 2), 2*t)
            np.testing.assert_allclose(lift(Y) @ lift(Y), lift(Y @ Y))
            actual = v.T @ lift(Y) @ lift(Z) @ v
            self.assertAlmostEqual(np.linalg.norm(actual - Y @ Z, 2), 2*t*t)
            np.testing.assert_allclose(actual, (1-2*t*t)*Y @ Z, atol=1e-14)

    def test_reject_inconsistent_block_dimension(self):
        with self.assertRaises(ValueError):
            unitary_test(X, Y, np.eye(2)/2, [(2, 2)])
