"""Finite checks for L58 and L59. No convergence or sector existence test."""
import unittest
from math import sqrt

import numpy as np

from scripts.crossing_input import PERMS, compose, random_unitary, s3_simples


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2e-13, rtol=2e-13)


def channel(q, z, w, rng):
    """Project a random map w -> q z to preserve grades and equivariance."""
    grades = [compose(a, b) for a in q.grades for b in z.grades]
    x = rng.normal(size=(len(grades), w.dim)) + 1j*rng.normal(size=(len(grades), w.dim))
    x *= np.array([[g == h for h in w.grades] for g in grades])
    v = sum(np.kron(q.rho[g], z.rho[g])@x@w.rho[g].conj().T for g in PERMS)
    v /= np.linalg.norm(v)/sqrt(w.dim)
    close(v.conj().T@v, np.eye(w.dim))
    for g in PERMS:
        close(np.kron(q.rho[g], z.rho[g])@v, v@w.rho[g])
    return v


def end_basis(s):
    """Every matrix unit of End in Vec_G, including reducible forgotten legs."""
    return np.array([m for m, g, h in zip(
        np.eye(s.dim**2).reshape(-1, s.dim, s.dim),
        [g for g in s.grades for _ in s.grades], s.grades*s.dim) if g == h])


def strand(q, z, w, u, v):
    # Split by u* at the mark and resolve the incoming leg by v.
    outputs = [sqrt(z.dim/w.dim)*u.conj().T@np.kron(np.eye(q.dim), f)@v
               for f in end_basis(z)]
    return np.einsum("aij,bij->ab", end_basis(w).conj(), outputs)


def idle(s):
    return np.trace(end_basis(s), axis1=1, axis2=2)/sqrt(s.dim)


class PinnedTime(unittest.TestCase):
    def test_move_the_localiser_with_arbitrary_phases(self):
        rng = np.random.default_rng(58)
        # One shared vacuum isometry, then different exterior frames.
        w = random_unitary(rng, 6)[:, :3]
        g = random_unitary(rng, 12)[:, ::2]
        next_w = g@w
        old, new = [[random_unitary(rng, 3) for _ in range(2)] for _ in range(2)]
        a = random_unitary(rng, 3)
        new_operators = []
        for j in range(2):
            d = new[j].conj().T@old[j]
            gate = next_w@d@next_w.conj().T + np.eye(12)-next_w@next_w.conj().T
            close(gate.conj().T@gate, np.eye(12))
            x = gate@g@w@old[j].conj().T
            close(x, next_w@new[j].conj().T)
            new_operators.append(x)
        left, right = new_operators
        m = next_w@new[1].conj().T@a@new[0]@next_w.conj().T
        close(m@left, right@a)
        close(m.conj().T@right, left@a.conj().T)
        self.assertGreater(np.linalg.norm(m@g@w@old[0].conj().T-right@a), .5)

    def test_nonabelian_channels_and_unfiltered_products(self):
        rng = np.random.default_rng(59)
        s = s3_simples()
        phase = np.exp(.713j)
        for q, z, w in [(s[3], s[4], s[6]), (s[4], s[7], s[3]),
                        (s[3], s[3], s[2]), (s[2], s[2], s[1])]:
            u = channel(q, z, w, rng)
            t = strand(q, z, w, u, phase*u)
            close(t@idle(z), phase*idle(w))
            close(t.conj().T@idle(w), phase.conjugate()*idle(z))
            # Add multiplicities for the prefix and suffix together. Embed an
            # old register by the same detail, then unrelated gates per mark.
            a = random_unitary(rng, 4)
            x = np.kron(a, t)
            iz = np.kron(np.eye(4), idle(z)[:, None])
            iw = np.kron(np.eye(4), idle(w)[:, None])
            rz, rw = (random_unitary(rng, 8) for _ in range(2))
            gz = np.kron(rz, np.eye(t.shape[1]))
            gw = np.kron(rw, np.eye(t.shape[0]))
            detail = np.array([[1.], [0.]])
            vz = np.kron(rz@np.kron(np.eye(4), detail), np.eye(t.shape[1]))
            vw = np.kron(rw@np.kron(np.eye(4), detail), np.eye(t.shape[0]))
            refined = gw@np.kron(np.kron(a, np.eye(2)), t)@gz.conj().T
            close(refined@vz, vw@x)
            close(refined.conj().T@vw, vz@x.conj().T)
            jz, jw = vz@iz, vw@iw
            # Evolve under distinct energies on either side. Give the
            # complementary directions arbitrary high phases.
            uz = np.diag(np.exp(.27j*np.array([0, 1, 2, 4])))
            uw = np.diag(np.exp(-.6j*np.array([.5, 1, 5, 8])))
            ez = np.eye(len(jz))-jz@jz.conj().T
            ew = np.eye(len(jw))-jw@jw.conj().T
            hz = jz@uz@jz.conj().T+np.exp(12j)*ez
            hw = jw@uw@jw.conj().T+np.exp(53j)*ew
            close(hw@refined@hz@jz, phase*jw@uw@a@uz)
            close(refined.conj().T@hw@refined@hz@jz, jz@a.conj().T@uw@a@uz)

    def test_a_grade_preserving_leg_can_fail_on_the_return(self):
        # Restrict the transposition pair to a single grade-preserving
        # input pair for each distinct 3-cycle. This still gives an
        # isometry, but it breaks equivariance and makes the partial trace
        # non-scalar. The forward test alone sees nothing wrong.
        s = s3_simples()
        q, z, w = s[3], s[4], s[6]
        v = np.zeros((q.dim*z.dim, w.dim))
        for j, g in enumerate(w.grades):
            i = next(i for i, h in enumerate(q.grades) if compose(h, z.grades[0]) == g)
            v[i*z.dim, j] = 1
        close(v.T@v, np.eye(w.dim))
        t = strand(q, z, w, v, v)
        close(t@idle(z), idle(w))
        self.assertGreater(np.linalg.norm(t.conj().T@idle(w)-idle(z)), 1.)
