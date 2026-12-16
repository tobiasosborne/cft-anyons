"""Finite sparse decoder and multiplicity checks for L36 and HJ16.

These test matrix identities on small words. They do not simulate the
Haagerup tower or establish the scale estimates.
"""
import unittest

import numpy as np

from tests.test_sparse_sweep import offset_matrix


def heat(h, t):
    e, v = np.linalg.eigh(h)
    return (v*np.exp(-t*e))@v.conj().T


def trace_word(h, times, operators):
    out = np.eye(len(h))
    for t, a in zip(times, operators):
        out = out@heat(h, t)@a
    return np.trace(out)/np.trace(heat(h, sum(times)))


class HaagerupReturn(unittest.TestCase):
    def test_return_in_every_cyclic_order(self):
        big, s, root, e = offset_matrix(4, 4, 2)
        shift = np.kron(np.eye(2), big)
        spin = 2*np.eye(len(s))-s-s.T
        matrix = np.array([[.4, .2j], [-.2j, .7]])
        k = np.kron(matrix, np.eye(len(s)))+np.kron(np.eye(2), spin)
        a = np.kron(np.eye(2), e)
        b = a@k@a.conj().T+16*(np.eye(len(a))-a@a.conj().T)
        np.testing.assert_allclose(shift@a, a@np.kron(np.eye(2), root), atol=1e-12)
        for pos in range(16):
            turn = np.linalg.matrix_power(shift, pos)
            np.testing.assert_allclose(turn.T@b@turn, b, atol=1e-12)
        np.testing.assert_allclose(a.conj().T@b@a, k, atol=1e-12)
        np.testing.assert_allclose(np.linalg.eigvalsh(b),
                                   np.r_[np.linalg.eigvalsh(k), [16.]*(len(b)-len(k))],
                                   atol=1e-12)

    def test_failed_prefix_cannot_escape_through_particle_space(self):
        # Restrict to one spin word. At its first failed prefix the next
        # register is absent. The emission still has two orthogonal inputs
        # and a five-dimensional target. No factorisation of amplitudes
        # between particle and prefix entries is imposed.
        rng = np.random.default_rng(116)
        emission = np.linalg.qr(rng.normal(size=(5, 2))+1j*rng.normal(size=(5, 2)))[0]
        n, delta = 8, 8**-2
        for fail in range(2, n+2):
            steps = min(fail-1, n-1)
            cols = 2+5*(fail-2)
            a = np.zeros((5*steps, cols), dtype=complex)
            a[:5, :2] = -delta*emission
            for j in range(fail-2):
                start = 2+5*j
                a[5*j:5*j+5, start:start+5] = np.eye(5)
                if j+1 < steps:
                    a[5*j+5:5*j+10, start:start+5] = -np.eye(5)
            vals = np.linalg.eigvalsh(a.conj().T@a)
            nullity = 2 if fail > n else 0
            self.assertEqual(np.count_nonzero(vals < 1e-12), nullity)
            self.assertGreater(vals[nullity], n**-6)
            if nullity:
                w = np.vstack([np.eye(2)]+[delta*emission]*(n-1))
                np.testing.assert_allclose(a@w, 0., atol=1e-12)

    def test_trace_changes_but_every_tested_local_word_agrees(self):
        # Equal spin actions for all unit channels. Use noncommuting
        # insertions, a complex rotated multiplicity basis and unequal times.
        rng = np.random.default_rng(16)
        spin = np.diag([0., .3, 1., 1.5, 2.])
        ops = [rng.normal(size=spin.shape)+1j*rng.normal(size=spin.shape) for _ in range(3)]
        times = [.1, .7, .35]
        t = sum(times)
        v = np.array([3j, 4.])/5
        p = np.outer(v, v.conj())
        for gap in (0., .6, 3.):
            h = np.kron(gap*p, np.eye(5))+np.kron(np.eye(2), spin)
            ratio = np.trace(heat(h, t))/np.trace(heat(spin, t))
            self.assertAlmostEqual(ratio, 1+np.exp(-t*gap))
            common = [np.kron(np.eye(2), a) for a in ops]
            self.assertAlmostEqual(trace_word(h, times, common), trace_word(spin, times, ops))
            # A global channel measurement would resolve the splitting.
            resolved = trace_word(h, [t], [np.kron(p, np.eye(5))])
            self.assertAlmostEqual(resolved, 1/(1+np.exp(t*gap)))


if __name__ == "__main__":
    unittest.main()
