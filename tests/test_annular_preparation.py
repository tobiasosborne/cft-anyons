"""Small checks of PR43's two readings and PR52's local Fourier weights."""

from itertools import product
import unittest

import numpy as np


class AnnularPreparationTests(unittest.TestCase):
    def test_reflection_and_twist_with_a_complex_two_site_effect(self):
        # PR43.4. Keep a finite two-layer mesh, before the time limit.
        h = 0.21
        rows = 3
        k = np.array([[np.cosh(h), np.sinh(h)], [np.sinh(h), np.cosh(h)]])
        w = np.exp(h * np.array([[1, -1], [-1, 1]]))
        v = np.array([1, 2j, 3 + 1j, 1 - 1j])
        effect = np.outer(v, v.conj()) / np.vdot(v, v)
        swap = [0, 2, 1, 3]
        mirror = effect.conj()[np.ix_(swap, swap)]

        def time_trace(size, twisted, insertion):
            x = np.array(list(product(range(2), repeat=size)))
            y = np.roll(x, -1, axis=1)
            if twisted:
                y[:, -1] = 1 - y[:, -1]
            layer = np.prod(w[x, y], axis=1)[:, None]
            period = layer * np.prod(k[x[:, None], x[None, :]], axis=2)
            return np.trace(np.linalg.matrix_power(period, rows) @ insertion)

        p = np.array(list(product(range(2), repeat=rows)))
        horizontal = np.prod(w[p[:, None], p[None, :]], axis=2)
        eig, basis = np.linalg.eigh(horizontal)
        root = (basis * np.sqrt(eig)) @ basis.T
        edge = np.prod(k[p[:, :-1], p[:, 1:]], axis=1)
        empty = (root * (edge * k[p[:, -1], p[:, 0]])) @ root
        # The two-site insertion replaces the final time edges of two columns.
        first = 2 * p[:, None, 0] + p[None, :, 0]
        last = 2 * p[:, None, -1] + p[None, :, -1]
        cut = (np.kron(k, k) @ effect)[last, first]
        marked = (root * edge) @ (horizontal * cut) @ (edge[:, None] * root)

        for gap in (0, 2):
            forward = time_trace(4 + gap, False,
                                 np.kron(np.kron(mirror, effect), np.eye(2**gap)))
            turned = np.trace(np.linalg.matrix_power(empty, gap) @ marked.conj().T @ marked)
            np.testing.assert_allclose(turned, forward, rtol=1e-12)
        forward = time_trace(4, True, np.kron(np.eye(4), effect))
        turned = np.trace((empty @ empty)[::-1] @ marked)
        np.testing.assert_allclose(turned, forward, rtol=1e-12)

    def test_symmetric_majorana_weights(self):
        # PR52.1. Compare both Fourier branches before dropping either term.
        for n in (4, 6):
            states = np.arange(2**n)
            z = [1 - 2 * ((states >> j) & 1) for j in range(n)]
            x = [np.eye(len(states))[states ^ (1 << j)] for j in range(n)]
            density = np.array([-np.diag(z[j-1] * z[j]) - (x[j-1] + x[j]) / 2
                                for j in range(n)])
            _, vectors = np.linalg.eigh(density.sum(axis=0))
            grid = np.arange(0.5, n, 1)

            def branch_weight(s):
                return sum((n * np.sin(np.pi * (q-p) / (2*n)) / np.pi)**2
                           for p in grid for q in grid if p < q and (p+q-s) % (2*n) == 0)

            for u in (-2, -1, 1, 2):
                profile = np.exp(2j * np.pi * u * np.arange(n) / n)
                output = n * np.einsum("j,jkl,l->k", profile, density, vectors[:, 0]) / (4*np.pi)
                a = (1 + np.cos(np.pi*u/n)) / 2
                expected = a*a*branch_weight(u) + (1-a)**2*branch_weight(u+n)
                self.assertAlmostEqual(np.linalg.norm(output)**2, expected, places=12)
