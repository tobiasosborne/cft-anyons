"""Finite models for L28–L30, including a non-real multiplicity gauge.

These matrices test the identities used in reconstruction. They are not
local von Neumann factors of type III or chiral representations.
"""
import unittest

import numpy as np


def unitary(rng, d):
    a = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))
    return np.linalg.qr(a)[0]


def adjoint(a):
    return a.conj().T


def recover(rows, selected):
    g = rows@adjoint(rows)
    e, v = np.linalg.eigh(g[np.ix_(selected, selected)])
    return g[:, selected]@((v / np.sqrt(e))@adjoint(v))


class NetFusion(unittest.TestCase):
    def setUp(self):
        self.rng = np.random.default_rng(20261216)

    def test_charged_column_from_one_rank_one_seed(self):
        # The interior algebra is M_4 times identity on a three-dimensional exterior.
        d, q = 4, 3
        u = unitary(self.rng, d*q)
        def local(a):
            return np.kron(a, np.eye(q))
        matrix_units = np.eye(d*d).reshape(d, d, d, d)
        t = u@local(matrix_units[0, 0])
        v = u@local(unitary(self.rng, d))
        b = np.kron(np.eye(d), unitary(self.rng, q))
        self.assertAlmostEqual(np.linalg.norm(t@b-u@b@adjoint(u)@t), 0)
        row = np.hstack([u@local(matrix_units[i, 0])@adjoint(u)@t for i in range(d)])
        self.assertLess(np.linalg.norm(row@adjoint(row)-np.eye(d*q)), 1e-13)
        for eps in (0.25, 0.02):
            coeffs = adjoint(row)@np.linalg.solve(row@adjoint(row)+eps*np.eye(d*q), v)
            for c in np.vsplit(coeffs, d):
                self.assertLess(np.linalg.norm(c@b-b@c), 1e-13)
            np.testing.assert_allclose(row@coeffs, v/(1+eps), atol=1e-13)

    def test_product_rotation_uses_transported_cocycle(self):
        # Finite inner endomorphisms make the sign/order transparent.
        p, q = [unitary(self.rng, 6) for _ in range(2)]
        weights = np.array([0, 1/3, 5/13, 1, 1, 28/13])
        def rotation(u):
            return np.diag(np.exp(2j*np.pi*u*weights))
        def product(u):
            r = rotation(u)
            z = q@r@adjoint(q)@adjoint(r)
            return p@z@adjoint(p) @ (p@r@adjoint(p))
        np.testing.assert_allclose(product(.8), p@q@rotation(.8)@adjoint(p@q), atol=1e-13)
        np.testing.assert_allclose(product(.7)@product(.1), product(.8), atol=1e-13)
        # Exact trapezoidal rule here since all nonzero frequencies are below 101.
        times = np.arange(101)*39/101
        proj = sum(np.exp(-2j*np.pi*t)*product(t) for t in times)/len(times)
        pq = (p@q)[:, 3:5]
        np.testing.assert_allclose(proj, pq@adjoint(pq), atol=1e-13)

    def test_one_frame_across_grades_and_arbitrary_multiplicity(self):
        d, m, n = 3, 3, 2
        # A different basis per output grade but a common input multiplicity.
        frames = [unitary(self.rng, d*m).reshape(d*m, d, m) for _ in range(n)]
        rows = np.vstack([v.reshape(-1, m) for v in frames])
        chosen = [0, 3, 6]
        target = recover(rows, chosen)
        gauge = unitary(self.rng, m)
        np.testing.assert_allclose(recover(rows@gauge, chosen), target, atol=1e-13)
        columns = target.reshape(n, d*m, d*m)
        for i in range(n):
            np.testing.assert_allclose(adjoint(columns[i])@columns[i], np.eye(d*m), atol=1e-13)
        # Off-diagonal grade transition must also be unchanged.
        a = np.kron(unitary(self.rng, d), np.eye(m))
        raw = rows.reshape(n, d*m, d*m)
        np.testing.assert_allclose(columns[0]@a@adjoint(columns[1]),
                                   raw[0]@a@adjoint(raw[1]), atol=1e-13)
        wrong = rows.reshape(n, -1, m).copy()
        wrong[1] = wrong[1]@gauge
        self.assertGreater(np.linalg.norm(recover(wrong.reshape(-1, m), chosen)-target), 1)

    def test_braided_gauge_residual_has_an_exclusion_gap(self):
        # One-dimensional, nontrivial channel of the semion vs anti-semion.
        # The input and output gauges coincide for an identical pair.
        for _ in range(8):
            phase = unitary(self.rng, 1).item()
            trial = 1j+1e-5
            self.assertLess(abs(1j*phase-phase*trial), 2e-5)
            self.assertGreater(abs(-1j*phase-phase*trial), 1.99)


if __name__ == "__main__":
    unittest.main()
