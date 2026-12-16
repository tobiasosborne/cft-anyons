"""Finite tests of the homogeneous selector, angular lift and endpoint losses."""
from itertools import combinations
import unittest

import numpy as np

from scripts.exceptional_sectors import sectors


def shift(n, twist):
    u = np.roll(np.eye(n, dtype=complex), 1, axis=0)
    u[0, -1] = twist
    return u


def adjacency(n, k):
    states = list(combinations(range(n), k))
    index = {x: j for j, x in enumerate(states)}
    matrix = np.zeros((len(states), len(states)))
    for i, state in enumerate(states):
        for j in state:
            nxt = (j+1) % n
            if nxt not in state:
                moved = tuple(sorted(set(state) - {j} | {nxt}))
                matrix[index[moved], i] = 1
    return matrix + matrix.T


def clock(n, sector, stagger=False):
    """Idle wave and hopping operator with the translated wrapped bond."""
    t = float(sector.spin_correction)
    p = np.exp(-2j*np.pi*t/n)
    if stagger:
        p *= (-1)**sector.spin
    u = shift(n, np.exp(2j*np.pi*t))
    first = np.zeros_like(u)
    first[1, 0] = 1
    d = sum(np.linalg.matrix_power(u, j) @ first @
            np.linalg.matrix_power(u.conj().T, j) for j in range(n))
    wave = p**np.arange(n) / np.sqrt(n)
    return p, u, d, wave


def recut_endpoint(n, start, m, source, target):
    """Build the same cut change on both sides of L13 (1)."""
    p, u, _, _ = source
    q, v, _, _ = target
    a = np.zeros((n, n), dtype=complex)
    a[range(m), range(m)] = (q/p)**np.arange(start, start+m)
    return np.linalg.matrix_power(v, start) @ a @ np.linalg.matrix_power(u, -start)


class MobileSelector(unittest.TestCase):
    def test_multi_mark_energy(self):
        for n in range(4, 10):
            for k in range(1, n+1):
                minimum = 2*k - np.linalg.eigvalsh(adjacency(n, k))[-1]
                momenta = np.arange(k) - (k-1)/2
                predicted = sum(2-2*np.cos(2*np.pi*momenta/n))
                self.assertAlmostEqual(minimum, predicted, places=11)
                if k > 1:
                    self.assertGreater(minimum - (k-1)/n**2, 1/n**2)

    def test_unique_momentum_for_every_sector(self):
        for a in sectors():
            for n in (8, 16):
                for stagger in (False, True):
                    p, u, d, wave = clock(n, a, stagger)
                    z = 1 + n**-3
                    np.testing.assert_allclose(d, u, atol=1e-13)
                    kinetic = 2*np.eye(n) - (p*d + (p*d).conj().T) / z
                    values = np.linalg.eigvalsh(kinetic)
                    self.assertAlmostEqual(values[0], 2*(1-1/z), places=12)
                    self.assertGreaterEqual(values[1]-values[0], 16/(z*n*n))
                    np.testing.assert_allclose(p*u @ wave, wave, atol=1e-13)
                    np.testing.assert_allclose(kinetic @ wave, values[0]*wave, atol=1e-13)
                    # On the retained space every flip on the direct branch
                    # brings a factor -1 under the combined translation.
                    ell = 3 if stagger else 4
                    h, k = a.weights
                    direct, reflected = a.discarded
                    spin_angle = float(h+direct-k-reflected) * 2*np.pi*ell/n
                    spin = np.exp(1j*spin_angle) * (-1)**(a.spin*ell)
                    expected = np.exp(2j*np.pi*float(h-k)*ell/n)
                    self.assertAlmostEqual(abs(spin*p**(-ell) - expected), 0)

    def test_marker_doubling_on_packets(self):
        n = 16
        rng = np.random.default_rng(42)
        packet = rng.normal(size=n) + 1j*rng.normal(size=n)
        for a in sectors():
            for stagger in (False, True):
                p, _, _, coarse = clock(n, a, stagger)
                q, _, _, fine = clock(2*n, a, stagger)
                steps = np.zeros((2*n, n), dtype=complex)
                for j in range(n):
                    steps[2*j:2*j+2, j] = q**(2*j) / p**j * np.array([1, q])/np.sqrt(2)
                np.testing.assert_allclose(steps.conj().T @ steps, np.eye(n), atol=1e-13)
                np.testing.assert_allclose(steps @ (coarse*packet),
                                           fine*np.repeat(packet, 2), atol=1e-13)

    def test_wrapped_charge_transfer_and_cut_independence(self):
        n, m = 16, 5
        for x, y in ((sectors()[0], sectors()[14]), (sectors()[2], sectors()[5]),
                     (sectors()[15], sectors()[16])):
            for stagger in (False, True):
                source, target = clock(n, x, stagger), clock(n, y, stagger)
                start = n-2
                endpoint = recut_endpoint(n, start, m, source, target)
                e2 = recut_endpoint(n, start+n, m, source, target)
                np.testing.assert_allclose(endpoint, e2, atol=1e-13)
                wave = endpoint @ source[-1]
                self.assertAlmostEqual(abs(np.vdot(target[-1], wave) - m/n), 0)
                self.assertAlmostEqual(np.linalg.norm(wave)**2, m/n)
                self.assertAlmostEqual(np.linalg.norm(wave - m/n*target[-1])**2,
                                       m/n*(1-m/n))
                # Bare disjoint windows require the same single mark twice.
                disjoint = recut_endpoint(n, 5, m, target, source)
                np.testing.assert_allclose(disjoint @ endpoint, 0, atol=1e-13)
                self.assertGreater(abs(np.vdot(source[-1], disjoint @ target[-1])), 0.1)


if __name__ == "__main__":
    unittest.main()
