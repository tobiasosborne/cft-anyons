"""Finite diagnostics of the spectral vertex, its multiplication and seam."""
from functools import cache
from itertools import product
from math import sqrt
import unittest

import numpy as np

from scripts import haagerup_overlap as h
from scripts import sum_vertex as sv


@cache
def coefficient(a, b, c):
    """The three entries of A102 (2) in the exact HJ10 coefficient field."""
    if a in h.G or b in h.G:
        return h.ONE
    return h.U if c in h.G else h.V / 6


@cache
def numeric(x):
    basis = (sqrt(13), sqrt(sv.RHO_DIM), sqrt(6 + 6 * sqrt(13)))
    value = 0
    for mask, coeff in x:
        assert mask < 8
        term = float(coeff)
        for i, root in enumerate(basis):
            if mask & (1 << i):
                term *= root
        value += term
    return value


def three_sites(total):
    """Represent both adjacent pairs on Hom(total, Y^3) in the left tree."""
    left, right = [], []
    for a, b, c in product(h.ALL, repeat=3):
        left.extend((a, b, c, p) for p in h.fusion(a, b) if total in h.fusion(p, c))
        right.extend((a, b, c, q) for q in h.fusion(b, c) if total in h.fusion(a, q))
    index = {x: i for i, x in enumerate(right)}
    change = np.zeros((len(left), len(right)))
    for i, (a, b, c, p) in enumerate(left):
        for q in h.fusion(b, c):
            if total in h.fusion(a, q):
                change[i, index[a, b, c, q]] = numeric(h.f(a, b, c, total, p, q))

    def adjacent(first, t, s):
        blocks = [sv.vertex(label, t, s) for label in h.ALL]
        operator = np.zeros(change.shape, dtype=complex)
        basis = left if first else right
        lookup = {x: i for i, x in enumerate(basis)}
        for j, (a, b, c, pair_total) in enumerate(basis):
            labels = sv.pairs(pair_total)
            k = labels.index((a, b) if first else (b, c))
            for l, (x, y) in enumerate(labels):
                key = (x, y, c, pair_total) if first else (a, x, y, pair_total)
                operator[lookup[key], j] = blocks[pair_total][l, k]
        return operator if first else change @ operator @ change.T

    return change, adjacent


class SumVertex(unittest.TestCase):
    def test_exact_multiplication(self):
        for a, b, c in product(h.ALL, repeat=3):
            for q in h.fusion(b, c):
                for out in h.fusion(a, q):
                    left = sum((h.f(a, b, c, out, p, q) * coefficient(a, b, p)
                                * coefficient(p, c, out) for p in h.fusion(a, b)
                                if out in h.fusion(p, c)), h.ZERO)
                    self.assertEqual(left, coefficient(b, c, q) * coefficient(a, q, out))
        for c in h.ALL:
            table = [coefficient(a, b, c) for a, b in sv.pairs(c)]
            self.assertEqual(sum((x * x for x in table), h.ZERO), 3 * (1 + h.D))
            for (a, b), x in zip(sv.pairs(c), table):
                self.assertAlmostEqual(numeric(x), sv.multiplication(a, b, c))

    def test_real_and_imaginary_parameters(self):
        for c in h.ALL:
            n = len(sv.pairs(c))
            self.assertEqual(n, 6 if c in h.G else 15)
            self.assertGreater(sv.vertex(c, sv.CROSSING / 2).min(), 0)
            for s in (0, 0.32j, 0.5j * np.pi):
                np.testing.assert_allclose(sv.vertex(c, 0, s), np.eye(n), atol=1e-12)
                w = sv.vertex(c, 0.2j, s)
                np.testing.assert_allclose(w.conj().T @ w, np.eye(n), atol=1e-12)
                v = sv.vertex(c, 0.2, s)
                np.testing.assert_allclose(v, v.conj().T, atol=1e-12)
                self.assertGreater(np.linalg.eigvalsh(v).min(), 0)
                np.testing.assert_allclose(v @ sv.vertex(c, -0.2, s), np.eye(n), atol=1e-12)
                eps = 2e-6
                slope = (sv.vertex(c, -eps, s) - sv.vertex(c, eps, s)) / (2 * eps)
                np.testing.assert_allclose(slope, sv.bond(c, s), atol=2e-9)
            parity = np.array([(-1) ** ((a == 0) + (b == 0)) for a, b in sv.pairs(c)])
            mask = parity[:, None] != parity
            np.testing.assert_allclose(sv.bond(c, 0.5j * np.pi)[mask], 0, atol=1e-12)
            self.assertGreater(np.abs(sv.bond(c)[~np.eye(n, dtype=bool)]).min(), 0.1)

    def test_three_site_yang_baxter(self):
        for total in h.ALL:
            f, op = three_sites(total)
            np.testing.assert_allclose(f @ f.T, np.eye(len(f)), atol=1e-12)
            for t, v, s in ((0.21, 0.17, 0), (0.25, -0.11j, 0.55j),
                            (-0.23j, 0.1, 0.26 - 0.13j)):
                left = op(True, t, s) @ op(False, t + v, s) @ op(True, v, s)
                right = op(False, v, s) @ op(True, t + v, s) @ op(False, t, s)
                np.testing.assert_allclose(left, right, atol=1e-11, rtol=2e-12)


class RowWithSeam(unittest.TestCase):
    """Exercise A104 separately in Vec(Z/3), with Y the sum of grades 0 and 1."""

    def test_auxiliary_closure(self):
        n = 6
        size = 2 ** n
        swap = np.eye(4)[[0, 2, 1, 3]]
        phase = np.exp(-2j * np.pi / 3)
        shift = np.zeros((size, size), complex)
        for j in range(size):
            first, rest = divmod(j, size // 2)
            shift[2 * rest + first, j] = phase ** first

        def w(t):
            return (np.eye(4) + t * swap) / (1 + t)

        def row(t, shifts):
            x = np.eye(2 * size)
            for i, xi in enumerate(shifts):
                face = np.kron(np.kron(np.eye(2 ** i), w(t - xi)), np.eye(2 ** (n - i - 1)))
                x = x @ face
            return np.einsum("aija,a->ij", x.reshape(2, size, size, 2), [1, phase])

        t = 0.31
        xi = [0, t] * (n // 2)
        for offsets in (xi, [0.07, 0, -0.08, 0.03, 0.24, 0.14]):
            r, s = row(0.13, offsets), row(0.28, offsets)
            np.testing.assert_allclose(r @ s, s @ r, atol=1e-12)
        plain = [0] * n
        np.testing.assert_allclose(row(0, plain), shift, atol=1e-12)
        odd = np.kron(w(t), np.kron(w(t), w(t)))
        even = shift.conj().T @ odd @ shift
        np.testing.assert_allclose(np.linalg.solve(row(0, xi), row(t, xi)),
                                   even @ odd, atol=1e-12)
        bond = np.kron(np.eye(4) - swap, np.eye(size // 4))
        hamiltonian = np.zeros_like(shift)
        for _ in range(n):
            hamiltonian += bond
            bond = shift.conj().T @ bond @ shift
        eps = 1e-6
        derivative = (row(eps, plain) - row(-eps, plain)) / (2 * eps)
        np.testing.assert_allclose(-shift.conj().T @ derivative, hamiltonian, atol=2e-9)
