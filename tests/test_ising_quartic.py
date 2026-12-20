"""Finite checks for PR111 on two and four cells. They probe signs and constants, not uniformity in n."""
import functools
import unittest

import numpy as np


def majoranas(sites):
    x = np.array([[0, 1], [1, 0]], complex)
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1]).astype(complex)
    kron = lambda f: functools.reduce(np.kron, f)
    out = []
    for a in range(sites):
        for m in (x, y):
            out.append(kron([z] * a + [m] + [np.eye(2)] * (sites - a - 1)))
    return out


def ring(n, eps):
    """Free sum, quartic sum and parity on the full seam space, L=4n."""
    g = majoranas(2 * n)
    e = g + [eps * m for m in g[:3]]
    bond = [-1j * e[j] @ e[j + 1] for j in range(4 * n)]
    quartic = sum(e[j] @ e[j + 1] @ e[j + 2] @ e[j + 3] for j in range(4 * n))
    parity = functools.reduce(np.matmul, [-1j * g[2 * a] @ g[2 * a + 1] for a in range(2 * n)])
    return sum(bond), quartic, parity.real.round().diagonal()


def levels(n, eps, sign, lam):
    free, quartic, parity = ring(n, eps)
    i = np.flatnonzero(parity == sign)
    return np.linalg.eigvalsh((free + lam * quartic)[np.ix_(i, i)])


def wick(n, occupied, grid):
    """Formula (1) for a free occupation list."""
    k = 2 * np.pi * grid / (4 * n)
    w = np.where(np.isin(grid, occupied), -1, 1)
    c1, c2, c3 = (2 / (4 * n) * np.sum(w * np.sin(r * k)) for r in (1, 2, 3))
    return 4 * n * (-c1 ** 2 + c2 ** 2 - c1 * c3)


class IsingQuarticTests(unittest.TestCase):
    def test_exact_ramond_pairing_and_hermiticity(self):
        for lam in (-0.1, 0.07, 0.4):
            np.testing.assert_allclose(levels(2, 1, 1, lam), levels(2, 1, -1, lam), atol=1e-10)
        for eps in (-1, 1):
            quartic = ring(2, eps)[1]
            np.testing.assert_allclose(quartic, quartic.conj().T, atol=1e-12)
            self.assertAlmostEqual(abs(np.trace(quartic)), 0, places=10)

    def test_gap_slope_and_vacuum_formula(self):
        n, step = 4, 1e-4
        # NS even and R even bottoms; the sector of the NS bottom fixes the parity sign.
        sign = min((1, -1), key=lambda p: levels(n, -1, p, 0)[0])
        slope = []
        for eps in (-1, 1):
            up, down = (levels(n, eps, sign, t)[0] for t in (step, -step))
            slope.append((up - down) / (2 * step))
        half = np.arange(2 * n) + 0.5
        whole = np.arange(1, 2 * n)
        self.assertAlmostEqual(slope[0], wick(n, [], half), places=4)
        self.assertAlmostEqual(slope[1], wick(n, [], whole), places=4)
        big = 64
        gap = big * (wick(big, [], np.arange(1, 2 * big)) - wick(big, [], np.arange(2 * big) + 0.5))
        self.assertAlmostEqual(gap, 8 / 3, places=3)

    def test_nonadditive_pair_energy(self):
        n = 8
        grid = np.arange(2 * n) + 0.5
        for a, b in ((0.5, 15.5), (1.5, 6.5), (2.5, 3.5)):
            mixed = wick(n, [a, b], grid) - wick(n, [a], grid) - wick(n, [b], grid) + wick(n, [], grid)
            k, l = 2 * np.pi * a / (4 * n), 2 * np.pi * b / (4 * n)
            self.assertAlmostEqual(mixed, -16 / n * np.sin(k) * np.sin(l) * (np.cos(k) - np.cos(l)) ** 2, places=10)

    def test_low_levels_are_not_a_quadratic_spectrum(self):
        for n in (2, 4):
            length, step, value = 4 * n, 1e-4, []
            for lam in (step, -step):
                low = np.sort(np.concatenate([levels(n, -1, p, lam)[:4] for p in (1, -1)]))
                value.append(low[0] + low[3] - low[1] - low[2])
            slope = (value[0] - value[1]) / (2 * step)
            self.assertAlmostEqual(slope, -64 / length * np.sin(2 * np.pi / length) ** 2, places=5)

    def test_trace_thresholds(self):
        root = (1 + np.sqrt(2 * 0.99 - 1)) / 2
        self.assertGreater(-np.log(max((1 - root) / root, 0.125 / root)) / 4, 0.5)

        def traces(u, v=0.9, count=200):
            half = 2 * np.pi * v * (np.arange(count) + 0.5)
            whole = 2 * np.pi * v * np.arange(1, count)
            a, p = np.prod((1 + np.exp(-u * half)) ** 2), np.prod((1 - np.exp(-u * half)) ** 2)
            return (a + p) / 2, (a - p) / 2, np.exp(-u * v * np.pi / 4) * np.prod((1 + np.exp(-u * whole)) ** 2)

        one, two = traces(4), traces(8)
        self.assertGreater(two[0] / one[0] ** 2, 0.99)
        self.assertLess(max(one[1:]) / one[0], 0.125)


if __name__ == "__main__":
    unittest.main()
