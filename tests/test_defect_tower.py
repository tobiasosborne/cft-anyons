"""Finite corners of L52–L54. No annular gap or continuum claim is tested."""
from itertools import product
from math import sqrt
import unittest

import numpy as np

from tests.test_diagonal_net import s3_frames


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2e-13, rtol=2e-13)


def unitary(n, rng):
    return np.linalg.qr(rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)))[0]


class PinnedSectors(unittest.TestCase):
    def test_one_singular_gram_for_two_sectors(self):
        # The finite physical cutoffs have different ranks. One shared
        # multiplicity space permits nonzero off-diagonal matrix elements.
        rng = np.random.default_rng(16)
        d, multiplicity, ranks = 4, 3, (2, 1)
        p = sum(ranks)
        xi = np.zeros((d, multiplicity, p), complex)
        xi[:2, :, :2] = unitary(6, rng)[:, :2].reshape(2, 3, 2)
        xi[2:, :, 2] = unitary(6, rng)[:, 0].reshape(2, 3)
        gram = np.einsum("ixa,jxb->iajb", xi.conj(), xi).reshape(d*p, d*p)
        val, basis = np.linalg.eigh(gram)
        self.assertEqual(sum(val > 1e-12), multiplicity)
        root = (basis*np.sqrt(np.where(val > 1e-12, val, 0)))@basis.conj().T
        t = root.reshape(d*p, d, p).transpose(1, 0, 2)
        close(t[:2, :, 2], 0)
        close(t[2:, :, :2], 0)
        close(t.reshape(-1, p).conj().T@t.reshape(-1, p), np.eye(p))

        def compress(v, m):
            return np.einsum("ixa,ij,jxb->ab", v.conj(), m, v)

        a = np.zeros((d, d), complex)
        a[2:, :2] = unitary(2, rng)
        for m in (a, a.conj().T, a.conj().T@a):
            close(compress(t, m), compress(xi, m))
        block = compress(t, a)
        self.assertGreater(np.linalg.norm(block), 0.1)
        tagged = np.zeros((d, 2*d*p, p), complex)
        tagged[:2, :d*p] = t[:2]
        tagged[2:, d*p:] = t[2:]
        close(compress(tagged, a), 0)
        close(compress(tagged, a.conj().T@a), compress(t, a.conj().T@a))
        # Losing the outside component would give a false product estimate.
        leakage = a@xi[:, :, 0] - np.einsum("ixa,a->ix", xi, block[:, 0])
        close(np.linalg.norm(leakage)**2, 1 - np.linalg.norm(block[:, 0])**2)
        self.assertGreater(np.linalg.norm(leakage), 0.1)

    def test_one_pinned_position_and_no_offset_average(self):
        for n in range(3, 10):
            delta = n**-2
            history = np.array([1.] + [delta]*(2*n-1))
            z = history@history
            close(z, 1 + (2*n-1)*delta**2)
            close(history[-1]**2/z*(z/delta**2), 1)
            zero = [bits for bits in product(range(2), repeat=n)
                    if 1 - bits[0] + sum(bits[1:]) == 0]
            self.assertEqual(zero, [(1,) + (0,)*(n-1)])
        k = np.diag([0., 2., 4.])
        offsets = 4
        pin = np.diag([1.] + [0.]*(offsets-1))
        program = np.kron(pin, k) + 32*np.kron(np.eye(offsets)-pin, np.eye(3))
        close(np.linalg.eigvalsh(program), [0, 2, 4] + [32]*9)

    def test_same_detail_copies_across_the_marked_pair(self):
        rng = np.random.default_rng(52)
        qz, qw = (unitary(6, rng) for _ in range(2))
        a, b = unitary(2, rng), unitary(2, rng)
        shared = unitary(7, rng)
        i, other = shared[:, :3], shared[:, 3:6]
        first = np.kron(np.eye(2), i)@qz
        last = np.kron(np.eye(2), i)@qw
        bad = np.kron(np.eye(2), other)@qw
        fine = last.conj().T@np.kron(a, np.eye(7))@first
        close(fine, qw.conj().T@np.kron(a, np.eye(3))@qz)
        close(first.conj().T@np.kron(b, np.eye(7))@last@fine,
              qz.conj().T@np.kron(b@a, np.eye(3))@qz)
        close(bad.conj().T@np.kron(a, np.eye(7))@first, 0)
        close(bad.conj().T@np.kron(a, np.eye(7))@bad, qw.conj().T@np.kron(a, np.eye(3))@qw)

    def test_rectangular_legs_and_adjoint_in_rep_s3(self):
        # Forget to ordinary Hilbert spaces, so Fz can be reducible.
        # A general input f is a d_z by d_z matrix with the Hilbert–Schmidt
        # inner product, not just a scalar multiple of I.
        dims = [1, 1, 2]
        _, frames = s3_frames()
        for (q, z, w), u in frames.items():
            dq, dz, dw = dims[q], dims[z], dims[w]
            phase = np.exp(0.61j)
            v = phase*u
            cols = [sqrt(dz/dw)*u.conj().T@np.kron(np.eye(dq), f)@v
                    for f in np.eye(dz**2).reshape(-1, dz, dz)]
            t = np.stack(cols).reshape(dz**2, dw**2).T
            sz = np.eye(dz).reshape(-1)/sqrt(dz)
            sw = np.eye(dw).reshape(-1)/sqrt(dw)
            close(t@sz, phase*sw)
            close(t.conj().T@sw, phase.conjugate()*sz)

    def test_change_the_parenthesisation(self):
        _, frames = s3_frames()
        # Three plane representations with output the plane have three
        # independent channels. Compare left and right tree contractions.
        eye = np.eye(2)
        left = [np.kron(frames[2, 2, f], eye)@frames[f, 2, 2] for f in range(3)]
        right = [np.kron(eye, frames[2, 2, f])@frames[2, f, 2] for f in range(3)]
        recoupling = np.empty((3, 3))
        for i, j in product(range(3), repeat=2):
            t = left[i].T@right[j]
            recoupling[i, j] = np.trace(t)/2
            close(t, recoupling[i, j]*eye)
        close(recoupling.T@recoupling, np.eye(3))
        close(np.abs(recoupling[0]), [0.5, 0.5, 1/sqrt(2)])
