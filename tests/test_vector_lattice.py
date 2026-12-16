"""Finite engineering checks for L41 and L42."""
from itertools import product
import unittest

import numpy as np

from tests.test_sparse_sweep import legal_words, right_shift


def mark_step(r, s):
    q, remainder = divmod(2*s, r)
    assert not remainder
    h = np.zeros(((s+1)**2, r+1))
    h[0, 0] = 1
    for j in range(r):
        for x in range(q*j, q*(j+1)):
            output = (1+x)*(s+1) if x < s else 1+x-s
            h[output, 1+j] = 1/np.sqrt(q)
    return h


def one_mark(n, r):
    # The first word index is the most significant digit.
    v = np.zeros((r+1)**n)
    for k in range(n):
        for x in range(r):
            v[(1+x)*(r+1)**k] = 1/np.sqrt(n*r)
    return v


class VectorLattice(unittest.TestCase):
    def test_return_in_physical_coordinates(self):
        n, r, d = 4, 4, 2
        words = list(legal_words(n, r, d))
        shift = right_shift(words)
        small = right_shift(list(product(range(d), repeat=n)))
        e0 = np.eye(len(words))[:, :d**n]
        # Include a signed imaginary part so transpose or reversal is visible.
        k = 2*np.eye(len(small))-(1+.2j)*small-(1-.2j)*small.T
        fixed = e0@k@e0.T+n*r*(np.eye(len(words))-e0@e0.T)
        np.testing.assert_allclose(np.linalg.matrix_power(shift, r)@e0, e0@small)
        self.assertGreater(np.linalg.norm(shift@fixed-fixed@shift), 1)
        last = []
        for j in range(n*r):
            read = np.linalg.matrix_power(shift.T, j)
            head = read@fixed@read.T
            np.testing.assert_allclose(read.T@head@read, fixed)
            last.append(head)
        for j in range(r, n*r):
            np.testing.assert_allclose(last[j], last[j-r])
        self.assertGreater(np.linalg.norm(last[1]-last[-1]), 1.)
        np.testing.assert_allclose(np.linalg.eigvalsh(fixed),
                                   np.r_[np.linalg.eigvalsh(k), [n*r]*(len(words)-d**n)],
                                   atol=1e-12)

    def test_refine_one_and_only_one_mark(self):
        for r, s in ((2, 2), (2, 4), (3, 6), (4, 8)):
            step = mark_step(r, s)
            np.testing.assert_allclose(step.T@step, np.eye(r+1), atol=1e-13)
            np.testing.assert_allclose(np.kron(step, step)@one_mark(2, r),
                                       one_mark(4, s), atol=1e-13)

    def test_uniform_spin_step_and_local_covariance(self):
        # A pair isometry implemented after adding a product detail vector.
        rng = np.random.default_rng(42)
        u = np.linalg.qr(rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4)))[0]
        v = u[:, ::2]
        a = rng.normal(size=(2, 2))+1j*rng.normal(size=(2, 2))
        alpha = u@np.kron(a, np.eye(2))@u.conj().T
        np.testing.assert_allclose(alpha@v, v@a, atol=1e-12)
        np.testing.assert_allclose(alpha.conj().T@v, v@a.conj().T, atol=1e-12)

    def test_heat_on_old_vectors_versus_extension_by_zero(self):
        for dim in (2, 4, 8):
            low = np.diag(np.exp(-np.arange(dim)))
            carried = np.kron(low, np.eye(3))
            extended = np.kron(low, np.diag([1., 0., 0.]))
            vectors = np.eye(3*dim)[:, ::3]
            np.testing.assert_allclose(carried@vectors, extended@vectors)
            self.assertAlmostEqual(np.trace(carried), 3*np.trace(extended))
            self.assertEqual(np.linalg.norm(carried-extended, 2), 1.)


if __name__ == "__main__":
    unittest.main()
