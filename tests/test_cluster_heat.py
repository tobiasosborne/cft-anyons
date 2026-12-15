"""Finite checks of the insertion identities used in W60 (cluster-heat.md).

These test exact finite-n algebra only: the bordered-determinant form of the
occupation insertion and the power-sum polynomial for the window matrix N.
They test no limit, no heat estimate and no categorical input.
"""

import random
import unittest

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None


def columns(levels, n):
    sites = np.arange(n)[:, None]
    return np.exp(2j * np.pi * sites * np.array(levels)[None, :] / n) / np.sqrt(n)


def reference(n, twist):
    return [-n / 4 + 0.5 + twist + i for i in range(n // 2)]


def random_label(rng, n, twist, flips):
    base = reference(n, twist)
    occupied = set(base)
    for side, edge in ((1, base[-1]), (-1, base[0])):
        outside = [edge + side * (i + 1) for i in range(6)]
        inside = [edge - side * i for i in range(6)]
        for level in rng.sample(outside, rng.randint(0, flips)):
            occupied.add(level)
        for level in rng.sample(inside, rng.randint(0, flips)):
            occupied.discard(level)
    return sorted(occupied)


def power_sum_window(bra, ket, n, q, u, v):
    """d0 N_xy = delta_xy - H(0)^{-1} sum e_{j-y+x} g_j (Lemma 2)."""
    zr = np.exp(2j * np.pi * np.array(bra) / n)
    zs = np.exp(2j * np.pi * np.array(ket) / n)
    m = 2 * q
    p = [None] + [(zr**k).sum() - (zs**k).sum() for k in range(1, m + 1)]
    pm = [None] + [(zr ** (-k)).sum() - (zs ** (-k)).sum() for k in range(1, m + 1)]
    e = [1 + 0j] + [0j] * m
    g = [1 + 0j] + [0j] * m
    for k in range(1, m + 1):
        e[k] = -sum(p[i] * e[k - i] for i in range(1, k + 1)) / k
        g[k] = sum(pm[i] * g[k - i] for i in range(1, k + 1)) / k
    h0 = np.prod(-zr) / np.prod(-zs)
    d0 = 1 - np.exp(2j * np.pi * (u - v))
    window = np.zeros((q, q), complex)
    for x in range(q):
        for y in range(q):
            total = sum(e[j - y + x] * g[j] for j in range(y + 1) if j - y + x >= 0)
            window[x, y] = ((1.0 if x == y else 0.0) - total / h0) / d0
    return window


@unittest.skipIf(np is None, "numpy unavailable")
class InsertionIdentities(unittest.TestCase):
    def test_bordered_and_power_sums(self):
        rng = random.Random(7)
        q = 4
        twists = [((r / q + 0.5) % 1) - 0.5 for r in range(q)]
        twists = [0.5 if t == -0.5 else t for t in twists]
        checked = 0
        for n in (32, 64):
            for _ in range(400):
                r1, r2 = rng.sample(range(q), 2)
                v, u = twists[r1], twists[r2]
                bra = random_label(rng, n, v, 3)
                ket = random_label(rng, n, u, 3)
                if len(bra) != len(ket):
                    continue
                rm, sm = columns(bra, n), columns(ket, n)
                overlap = rm.conj().T @ sm
                window = list(range(q))
                direct = (sm @ np.linalg.solve(overlap, rm.conj().T))[np.ix_(window, window)]
                bordered = np.block(
                    [[overlap, rm.conj().T[:, window]], [sm[window, :], np.zeros((q, q))]]
                )
                insertion = (-1) ** q * np.linalg.det(bordered)
                ratio = np.linalg.det(overlap) * np.linalg.det(direct)
                self.assertLess(abs(insertion - ratio), 1e-9 * max(1.0, abs(insertion)) + 1e-14)
                poly = power_sum_window(bra, ket, n, q, u, v)
                self.assertLess(np.max(np.abs(poly - direct)), 1e-6 * max(1.0, np.max(np.abs(direct))))
                checked += 1
        self.assertGreater(checked, 20)


if __name__ == "__main__":
    unittest.main()
