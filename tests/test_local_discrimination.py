"""Localised optimisation and sector discrimination, L80–82 and L86–87."""

import unittest

import numpy as np

from scripts.local_reconstruction import (
    local_half_distance,
    local_polar,
    projection_test,
)


def marked_pair(inside_probability):
    """One location qubit compressed to inside/outside, with two mark types."""
    v = np.zeros((3, 3, 2))
    v[1:, 0] = np.sqrt(inside_probability)*np.eye(2)
    v[0, 1:] = np.sqrt(1-inside_probability)*np.eye(2)
    return v.reshape(9, 2)


class Discrimination(unittest.TestCase):
    def test_two_commuting_measurements_on_a_finite_band(self):
        # L87.1 with the two factors acting on different rows of a
        # rectangular tensor product. Neither action has to be exact.
        rng = np.random.default_rng(8701)
        probabilities = np.array([0.6, 0.25, 0.1, 0.05])
        rho = np.diag(probabilities)

        def frame(m, r):
            return np.linalg.qr(rng.normal(size=(m, r)) + 1j*rng.normal(size=(m, r)))[0]

        for _ in range(10):
            v = frame(6, 4)
            swapped = v.reshape(2, 3, 4).transpose(1, 0, 2).reshape(6, 4)
            a, b = frame(4, 2), frame(4, 1)
            e, f = a @ a.conj().T, b @ b.conj().T
            left, _ = projection_test(v, e, rho, [(2, 3)])
            right, _ = projection_test(swapped, f, rho, [(3, 2)])
            for k, w in enumerate(probabilities, start=1):
                gamma = np.linalg.norm((e @ f - f @ e)[:k, :k], 2)
                self.assertGreaterEqual(np.sqrt(left) + np.sqrt(right), np.sqrt(w)*gamma/2)

    def test_wrong_projection_cannot_use_phase_freedom(self):
        # Finite control only. The physical projections are on the
        # second qubit. The exterior has a perfect detector there.
        rho = np.eye(4)/4
        exterior = np.diag([1., 0., 1., 0.])
        swapped = np.eye(4)[[0, 2, 1, 3]]
        right, _ = projection_test(swapped, exterior, rho, [(2, 2)])
        self.assertAlmostEqual(right, 0.)
        for phase in np.exp(2j*np.pi*np.arange(11)/11):
            direction = np.array([1., phase])/np.sqrt(2)
            e = np.kron(np.eye(2), np.outer(direction, direction.conj()))
            gamma = np.linalg.norm(e @ exterior - exterior @ e, 2)
            self.assertAlmostEqual(gamma, 0.5)
            left, _ = projection_test(np.eye(4), e, rho, [(2, 2)])
            self.assertAlmostEqual(left, 0.5)
            self.assertGreaterEqual(left, gamma**2/16)

    def test_weak_reachability_does_not_give_a_common_repair(self):
        # L86.3. Acting on either side suffices for any weak matrix.
        # Neither side can measure the physical bit without loss.
        v = marked_pair(0.5)
        x = np.array([[1., 1j], [-2j, -1.]])
        a = np.zeros((3, 3), complex)
        a[1:, 1:] = 2*x
        for b in (np.kron(a, np.eye(3)), np.kron(np.eye(3), a)):
            np.testing.assert_allclose(v.T @ b @ v, x)
        error, _ = projection_test(v, np.diag([1., 0.]), np.eye(2)/2, [(3, 3)])
        self.assertAlmostEqual(error, 0.25)

    def test_idempotent_must_sample_the_physical_copy(self):
        # L86.2. The two left inverses split the same embedding. Only the
        # sample aligned to the physical comparison gives the right action.
        eye = np.eye(4)
        v, spare = eye[:, :2], eye[:, 2:]
        a = np.diag([1., -1., -1., 1.])

        def repair(b, frame):
            return np.kron(np.eye(2), frame.T @ b @ frame)

        for frame in (v, spare):
            out = repair(a, frame)
            np.testing.assert_array_equal(repair(out, frame), out)
            np.testing.assert_array_equal(repair(eye, frame), eye)
        np.testing.assert_array_equal(repair(a, v) @ v, a @ v)
        np.testing.assert_array_equal(repair(a, spare) @ v, -a @ v)

    def test_support_inequality_for_complex_bras(self):
        # All entries share one inside unitary, including different sectors.
        rng = np.random.default_rng(20261217)

        def sample(*shape):
            return rng.normal(size=shape) + 1j*rng.normal(size=shape)

        coeff = sample(3, 2, 2)
        u = np.empty((3, 12, 2), complex)
        v = np.empty_like(u)
        for k in range(3):
            u[k] = np.linalg.qr(sample(12, 2))[0]
            v[k] = u[k] + (np.eye(12) - u[k] @ u[k].T.conj()) @ sample(12, 2)
            np.testing.assert_allclose(v[k].T.conj() @ u[k], np.eye(2), atol=1e-14)
        dual = sum(u[k] @ coeff[k].T @ v[k].T.conj() for k in range(3))
        score, w = local_polar(dual, [(4, 3)])
        entries = np.array([v[k].T.conj() @ w.T.conj() @ u[k] for k in range(3)])
        self.assertAlmostEqual(np.sum(entries*coeff).real, score)
        # Replacing each test bra by a comparison ket changes this functional.
        self.assertGreater(abs(score - np.sum(coeff*np.array(
            [x.T.conj() @ w.T.conj() @ x for x in u])).real), 1e-3)

    def test_binary_optimum_with_noncommuting_density(self):
        rng = np.random.default_rng(79081)
        v = rng.normal(size=(11, 3)) + 1j*rng.normal(size=(11, 3))
        # Deliberately keep a non-isometric and singular comparison.
        v[:, 2] = 0
        v /= 5
        r = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3))
        r /= np.linalg.norm(r)
        rho = r @ r.T.conj()
        e = np.diag([1, 0, 1])
        self.assertGreater(np.linalg.norm(e @ rho - rho @ e), 1e-3)
        error, f = projection_test(v, e, rho, [(2, 4), (3, 1)])
        np.testing.assert_allclose(f @ f, f, atol=1e-13)
        np.testing.assert_allclose(f.T.conj(), f, atol=1e-13)
        self.assertAlmostEqual(error, np.linalg.norm((f @ v - v @ e) @ r)**2)

    def test_unavoidable_error_for_changing_mark(self):
        # A two-label control for the exterior-detector bound in L81 (3).
        # The projection has vacuum corner 1/d. No categorical input is used.
        for d in (2, 5, 35.25):
            for phase in (1, 1j, np.exp(0.7j)):
                p = 1/d
                direction = np.array([np.sqrt(p), phase*np.sqrt(1-p)])
                e = np.outer(direction, direction.conj())
                for alpha in (0, 0.125, 0.5, 1):
                    v = marked_pair(alpha)
                    rho = np.diag([0.75, 0.25])
                    error, _ = projection_test(v, e, rho, [(3, 3)])
                    self.assertGreaterEqual(error + 1e-14, 0.75*(1-alpha)*p*(1-p))
                    prior = np.trace(e @ rho).real
                    self.assertAlmostEqual(error, (1-alpha)*min(prior, 1-prior))

    def test_sector_partition_and_the_common_flag_bound(self):
        # A and C are orthogonal. B overlaps both, preventing a perfect cut.
        states = np.array([[1., 0.], [0.5, 0.5], [0., 1.]])
        for r in (0., 0.25, 0.875, 1.):
            # The inside branch reveals the sector. The outside branch
            # carries the two-dimensional common state on the window.
            local = [np.diag(np.r_[(1-r)*s, r*tag])
                     for s, tag in zip(states, np.eye(3))]
            for i, j in ((0, 1), (0, 2), (1, 2)):
                s = np.linalg.norm(states[i]-states[j], 1)/2
                d = local_half_distance(local[i]-local[j], [(5, 1)])
                self.assertAlmostEqual(d, r + (1-r)*s)
            for i in range(3):
                other = sum(local[j] for j in range(3) if j != i)/2
                d = local_half_distance(local[i]-other, [(5, 1)])
                self.assertEqual(d < 1, r < 1)
