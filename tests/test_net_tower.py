"""Finite tests of the two-sided row estimate, purification and carrier identities.

The factor-density and centrality arguments themselves are infinite-dimensional
or categorical and are not tested by these matrices.
"""
import unittest

import numpy as np


def gaussian(rng, rows, cols):
    return rng.normal(size=(rows, cols)) + 1j*rng.normal(size=(rows, cols))


def isometry(rng, rows, cols):
    return np.linalg.qr(gaussian(rng, rows, cols))[0]


def root(matrix):
    values, vectors = np.linalg.eigh(matrix)
    return (vectors*np.sqrt(np.maximum(values, 0))) @ vectors.conj().T


def purified(vectors, d):
    """G[ia,jb] with inner product linear in b. Do not select pivot columns."""
    r = vectors.shape[1]
    blocks = vectors.reshape(d, -1, r)
    gram = np.einsum("iua,jub->iajb", blocks.conj(), blocks).reshape(d*r, d*r)
    columns = root(gram).reshape(d*r, d, r).transpose(1, 0, 2)
    return columns.reshape(d*d*r, r), gram


class NetTower(unittest.TestCase):
    def setUp(self):
        self.rng = np.random.default_rng(20261216)

    def test_polar_correction_on_both_sides(self):
        u, v = (isometry(self.rng, 9, 9) for _ in range(2))
        b = (u*np.array([0, 0, 0.1, 0.4, 0.99, 1, 1.01, 1.4, 2])) @ v.conj().T
        completed = u @ v.conj().T
        for a, w in ((b, completed), (b.conj().T, completed.conj().T)):
            for x in gaussian(self.rng, 23, 9):
                self.assertLessEqual(np.linalg.norm((a-w)@x),
                                     np.linalg.norm(x-a.conj().T@a@x)+1e-13)

    def test_rank_deficient_purification_and_leakage(self):
        d, multiplicity, r = 4, 2, 3
        v = isometry(self.rng, d*multiplicity, r)
        b, g = purified(v, d)
        self.assertEqual(np.linalg.matrix_rank(g), multiplicity)
        self.assertAlmostEqual(np.trace(g).real, r)
        a = gaussian(self.rng, d, d)
        moments = []
        for x in (np.eye(d), a, a.conj().T, a.conj().T@a):
            expected = v.conj().T @ np.kron(x, np.eye(multiplicity)) @ v
            got = b.conj().T @ np.kron(x, np.eye(d*r)) @ b
            np.testing.assert_allclose(got, expected, atol=1e-12)
            moments.append(got)
        identity, first, adjoint, square = moments
        np.testing.assert_allclose(identity, np.eye(r), atol=1e-12)
        # Merely compressing, without a reducing subspace, loses this much.
        self.assertGreater(np.linalg.eigvalsh(square-adjoint@first)[0], 0.1)

    def test_flag_twist_and_matrix_action(self):
        # The data shift S swaps the two cells. The auxiliary flag alternates
        # between them and carries a multiplicity coordinate.
        d, r, t = 4, 3, 5/13
        s = np.eye(d)[[0, 2, 1, 3]]
        plus = np.array([0, 1, 1, 0])/np.sqrt(2)
        minus = np.array([0, 1, -1, 0])/np.sqrt(2)
        v = np.column_stack((np.eye(d)[0], minus, plus))
        b, _ = purified(v, d)
        rotation = np.diag(np.exp(1j*np.pi*(t+np.arange(r))))
        shift = np.kron(s, np.eye(d*r))
        terms = [b, np.exp(1j*np.pi*t)*shift@b@rotation.conj().T]
        code = np.vstack(terms)/np.sqrt(2)
        joint_shift = np.kron(np.array([[0, 1], [1, 0]]), shift)
        np.testing.assert_allclose(joint_shift@code,
                                   np.exp(-1j*np.pi*t)*code@rotation, atol=1e-13)
        a = gaussian(self.rng, d, d)
        for term in terms:
            image = term.conj().T@np.kron(a, np.eye(d*r))@term
            np.testing.assert_allclose(image, v.conj().T@a@v, atol=1e-13)

    def test_one_step_carrier_and_multiplicity(self):
        # The reference coarse copy has dimension two in a four-dimensional
        # space. A child pair has W dimension four, with three extra indices.
        tau = isometry(self.rng, 4, 2)
        q = isometry(self.rng, 4, 4)
        detail = isometry(self.rng, 9, 2*3)
        encoded = np.kron(tau, detail) @ np.kron(q, np.eye(3))
        a = gaussian(self.rng, 4, 4)
        for x in (a, a.conj().T, a.conj().T@a):
            actual = encoded.conj().T @ np.kron(x, np.eye(9)) @ encoded
            target = q.conj().T @ np.kron(tau.conj().T@x@tau, np.eye(2)) @ q
            np.testing.assert_allclose(actual, np.kron(target, np.eye(3)), atol=1e-12)
        b = gaussian(self.rng, 2, 2)
        lifted = tau@b@tau.conj().T
        target = q.conj().T @ np.kron(b, np.eye(2)) @ q
        np.testing.assert_allclose(np.kron(lifted, np.eye(9))@encoded,
                                   encoded@np.kron(target, np.eye(3)), atol=1e-13)

    def test_alignment_at_gram_rank_jump(self):
        u = isometry(self.rng, 8, 3)
        v = isometry(self.rng, 5, 3)
        z = isometry(self.rng, 3, 3)
        limit = u@np.diag([2, 1, 0])@z
        polar = u@z
        for eps in (0.5, 0.1, 1e-4):
            microscopic = v@np.diag([2, 1, eps])@z
            g = microscopic.conj().T@microscopic
            aligned = polar@root(g)
            np.testing.assert_allclose(aligned.conj().T@aligned, g, atol=1e-13)
            self.assertAlmostEqual(np.linalg.norm(aligned-limit), eps, places=9)


if __name__ == "__main__":
    unittest.main()
