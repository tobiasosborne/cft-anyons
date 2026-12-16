"""Small independent Fourier checks for R26–R27. No CFT estimates are tested."""

import unittest
from itertools import product

import numpy as np


def sampled_fourier(n, m):
    """Normalise the modulated boxes with the bump of R26, by quadrature."""
    points, weights = np.polynomial.legendre.leggauss(120)
    weights *= np.exp(-1 / (1 - points**2))
    weights /= weights.sum()

    def g(j):
        return ((weights @ np.cos(np.pi * points * j / n))
                * np.prod(np.sinc((j - np.arange(-m, m + 1)) / n)))

    nodes = np.arange(m + 1) ** 2
    p = np.polynomial.Polynomial.fit(nodes, [1/g(r) for r in range(m + 1)], m)
    return lambda j: g(j) * p(j**2)


def mode(v, r):
    roots = np.exp(2j * np.pi * r * np.arange(len(v)) / len(v))
    return np.tensordot(roots, v, axes=(0, 0))


class StressSampling(unittest.TestCase):
    def test_selected_aliases_and_first_unprotected_frequency(self):
        for n, m in ((16, 2), (32, 3)):
            f = sampled_fourier(n, m)
            for r, k in product(range(-m, m+1), range(-3, 4)):
                self.assertAlmostEqual(f(r + k*n), float(k == 0), places=11)
            self.assertGreater(abs(f(m + 1)), 0.1)
            self.assertGreater(abs(f(m + 1 - n)), 1e-10)

    def test_stride_correction(self):
        n, R, m = 16, 3, 2
        e, d = np.random.default_rng(20261216).normal(size=(2, n*R))
        x = e - d
        for r in range(1, m + 1):
            c = 2*np.cos(2*np.pi*r/n)
            x = (np.roll(x, -2*R) - c*np.roll(x, -R) + x)/(2 - c)
        h = d + x
        self.assertAlmostEqual(h.sum(), e.sum(), places=10)
        for r in (-2, -1, 1, 2):
            self.assertAlmostEqual(mode(h, r), mode(d, r), places=10)
        self.assertGreater(abs(mode(h, 3) - mode(d, 3)), .1)

    def test_offset_selection_seam_and_adjoints(self):
        # The input is a coherent sum of all offset fibres. The final shift
        # on the coarse spin index occurs only on crossing the last fibre.
        n, R = 15, 5
        labels = np.arange(-3, 4)
        l = len(labels)
        S = np.diag(np.exp(2j*np.pi*labels/n))
        Z = np.diag(np.exp(2j*np.pi*labels/(n*R)))
        E = np.vstack([np.linalg.matrix_power(Z, -s) for s in range(R)]) / np.sqrt(R)
        U = np.roll(np.eye(l*R), l, axis=0).astype(complex)
        U[:l, -l:] = S
        np.testing.assert_allclose(U @ E, E @ Z, atol=1e-14)
        rng = np.random.default_rng(1002)
        b = rng.normal(size=(l, l)) + 1j*rng.normal(size=(l, l))
        b += b.conj().T
        x = np.zeros_like(U)
        x[:l, :l] = b/n
        terms = []
        for _ in range(n*R):
            terms.append(x)
            x = U @ x @ U.conj().T
        for r in range(-3, 4):
            expected = E @ (b * (labels[None, :] - labels[:, None] == r))
            got = mode(terms, r)
            np.testing.assert_allclose(got @ E, expected, atol=3e-14)
            np.testing.assert_allclose(got.conj().T, mode(terms, -r), atol=1e-14)
            self.assertLessEqual(np.linalg.norm(got, 2), np.linalg.norm(b, 2)+1e-13)

    def test_split_equal_time_density_using_actual_energy(self):
        # Two truncated chiral oscillators. Each gives the vacuum norm c/2
        # for stress index -2 at c=8. No Virasoro assertion at the truncation.
        lower = np.diag([2., 3., 4.], 1)
        left = np.kron(lower, np.eye(4))
        right = np.kron(np.eye(4), lower.T)
        energy = np.add.outer(2*np.arange(4), 2*np.arange(4)).ravel()
        y = left + right
        def bracket(a):
            return a @ a.conj().T - a.conj().T @ a

        self.assertAlmostEqual(bracket(y)[0, 0], 0.)
        for n in (16, 128, 4096):
            gamma = 4*np.pi/n
            evolution = np.exp(2j*np.pi*energy/n)
            z = np.exp(1j*gamma)
            yt = y * np.outer(evolution, evolution.conj())
            l = (z*y - yt)/(z - z.conjugate())
            r = (yt - z.conjugate()*y)/(z - z.conjugate())
            np.testing.assert_allclose(l, left, atol=3e-12)
            np.testing.assert_allclose(r, right, atol=3e-12)
            self.assertAlmostEqual(bracket(l)[0, 0], 4.)
            self.assertAlmostEqual(bracket(r)[0, 0], -4.)


if __name__ == "__main__":
    unittest.main()
