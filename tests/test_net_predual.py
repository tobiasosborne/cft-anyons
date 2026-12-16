"""Finite tests of the analytic estimate and predual matching in L43 and L44."""
from math import pi
import unittest

import numpy as np


def norm1(x):
    return sum(np.linalg.svd(x, compute_uv=False))


class NetPredual(unittest.TestCase):
    def test_strip_doubling_constants(self):
        for p in (1, 2, 4):
            c, r = 3, 1/5
            l = 2*c*(17/(r*(1-2**(-1/p))))**p
            jumps = [8*(2*c/(2**j*l))**(1/p) for j in range(120)]
            self.assertLess(sum(jumps), r/2)
            bad = 1/(2*pi)
            self.assertLess(.5*(1-bad)+2*bad, 1.)

    def test_upper_and_lower_coefficients(self):
        # A nonproduct tensor and complex matrices detect coefficient
        # transposition. Only the two half-plane expansions are tested.
        n = 4
        rng = np.random.default_rng(16)
        a = rng.normal(size=(6, n, n))+1j*rng.normal(size=(6, n, n))
        b = rng.normal(size=a.shape)+1j*rng.normal(size=a.shape)
        x = sum(np.kron(s, t) for s, t in zip(a, b))
        scale = np.linalg.norm(x, 2)
        x /= scale
        for j in range(n):
            upper = sum(s[0, j]*t[j, 0] for s, t in zip(a, b))/scale
            lower = sum(t[0, j]*s[j, 0] for s, t in zip(a, b))/scale
            self.assertAlmostEqual(upper, x[j, j*n])
            self.assertAlmostEqual(lower, x[j*n, j])
            self.assertLessEqual(max(abs(upper), abs(lower)), 1.)
        self.assertGreater(abs(x[1, n]-x[n, 1]), .01)

    def test_commutator_lift_and_trace_distance(self):
        # Reference Q consists of matrices on a three-dimensional space
        # tensored with the identity on the second factor.
        rng = np.random.default_rng(17)
        t = rng.normal(size=(6, 6))+1j*rng.normal(size=(6, 6))
        data = np.einsum("abcb->ac", t.reshape(3, 2, 3, 2))
        optimal = np.kron(data, np.eye(2)/2)
        self.assertAlmostEqual(norm1(optimal), norm1(data))
        # Averaging the second factor by its four Pauli unitaries writes
        # t-optimal explicitly as a sum of commutators.
        x = np.array([[0, 1], [1, 0]])
        z = np.diag([1, -1])
        comm = np.zeros_like(t)
        for pauli in (np.eye(2), x, z, x@z):
            u = np.kron(np.eye(3), pauli)
            comm += ((t@u.T)@u-u@(t@u.T))/4
        np.testing.assert_allclose(t-comm, optimal, atol=1e-12)

    def test_one_unitary_for_a_whole_tuple(self):
        # For finite purifications the optimal common ancillary unitary
        # is computable by an SVD. The tested matching estimate is looser.
        rng = np.random.default_rng(105)
        for rank in (1, 2, 6):
            a = rng.normal(size=(8, rank))+1j*rng.normal(size=(8, rank))
            b = a+.03*(rng.normal(size=a.shape)+1j*rng.normal(size=a.shape))
            u, _, vh = np.linalg.svd(a.conj().T@b)
            residual = np.linalg.norm(a@u@vh-b, "fro")**2
            delta = norm1(a@a.conj().T-b@b.conj().T)
            self.assertLessEqual(residual, 2*delta+1e-12)


if __name__ == "__main__":
    unittest.main()
