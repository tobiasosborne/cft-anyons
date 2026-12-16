"""Finite tests for L55. These use fibre spaces and no conformal net."""
import math
import unittest

import numpy as np

from scripts import crossing_input as cr


def close(a, b):
    np.testing.assert_allclose(a, b, atol=8e-14, rtol=8e-14)


def flip(x, y):
    return np.eye(x*y).reshape(x, y, x*y).transpose(1, 0, 2).reshape(x*y, x*y)


def close_strand(dims, r):
    # r contains crossings with the flip removed. Form actual exchanges,
    # take the two different columns, then close just the travelling leg.
    total = math.sqrt(sum(d*d for d in dims))
    s = np.empty((len(dims), len(dims)), complex)
    for i, di in enumerate(dims):
        for z, dz in enumerate(dims):
            left = (flip(di, dz)@r[i][z]).conj().T
            right = flip(dz, di)@r[z][i]
            u = right@left.conj().T
            created = np.kron(np.eye(di), np.eye(dz).reshape(-1, 1))
            partial = created.T@np.kron(u, np.eye(dz))@created
            s[z, i] = np.trace(u)/total
            close(partial, s[z, i]*total/di*np.eye(di))
    return s


class DefectLoops(unittest.TestCase):
    def test_s3_double_all_frames_and_closure(self):
        sim = cr.s3_simples()
        dims = [x.dim for x in sim]
        plain = close_strand(dims, cr.crossings(sim))
        hidden = close_strand(dims, cr.obscured(sim, seed=55)[0])
        close(plain, hidden)
        close(plain, plain.T)
        close(plain.conj().T@plain, np.eye(len(sim)))
        close(plain[0], np.array(dims)/6)
        loops = plain/plain[0]
        close(np.diag(plain[0])@plain.conj().T@loops, np.eye(len(sim)))

    def test_orientation_matters(self):
        dims, r = cr.c3_pointed()
        s = close_strand(dims, r)
        a = np.arange(3)
        close(s, np.exp(4j*np.pi*np.outer(a, a)/3)/math.sqrt(3))
        self.assertGreater(np.linalg.norm(s - s.conj()), 1)
        close(s@s.conj().T, np.eye(3))
        close((s[1]/s[0])**2, s[2]/s[0])

    def test_return_through_line_is_necessary(self):
        rng = np.random.default_rng(550)
        u, left, mid, right = (cr.random_unitary(rng, 6) for _ in range(4))
        v_left = left.conj().T
        v_right = u.conj().T@right.conj().T
        t = (right@mid.conj().T)@(mid@left.conj().T)
        overlap = v_right.conj().T@v_left
        target = left@u@left.conj().T
        close(t.conj().T@overlap, target)
        self.assertGreater(np.linalg.norm(overlap-target), 1)
