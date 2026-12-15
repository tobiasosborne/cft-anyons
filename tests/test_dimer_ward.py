"""Finite orbital diagnostics for W38, W40, and W41 at n=32,64.

The Slater determinants use increasing levels and positive-exponent waves.
The tests compare orbital quantities, without constructing fusion spaces.
"""
import cmath
import math
import unittest

try:
    import numpy as np
except ImportError:
    np = None


def waves(n, occupied):
    angles = 2 * math.pi * np.array(sorted(occupied)) / n
    return np.exp(1j * np.arange(n)[:, None] * angles) / math.sqrt(n)


def seas(n):
    edge = n // 4
    indices = range(-edge, edge)
    return {i + 1 for i in indices}, {i + 0.5 for i in indices}


def root(n, level):
    return cmath.exp(2j * math.pi * level / n)


def change_set_ratio(n, ramond, ns, ramond_sea, ns_sea):
    """W40 item 2, using the determinant on the changed levels."""
    reference = {x: 1 for x in ramond_sea} | {x: -1 for x in ns_sea}
    occupied = {x: 1 for x in ramond} | {x: -1 for x in ns}
    changes = {x: occupied.get(x, 0) - reference.get(x, 0)
               for x in reference.keys() ^ occupied.keys()}
    weights = {}
    for x, delta in changes.items():
        environment = math.prod(abs(root(n, x) - root(n, y)) ** sign
                                for y, sign in reference.items() if y != x)
        exponent = 0.5 if x in occupied else -0.5
        weights[x] = (2 / n) ** exponent * environment ** delta
    plus = sorted(x for x, delta in changes.items() if delta == 1)
    minus = sorted(x for x, delta in changes.items() if delta == -1)
    matrix = [[weights[a] * weights[b] / (root(n, a) - root(n, b))
               for b in minus] for a in plus]
    return abs(np.linalg.det(matrix)) if matrix else 1.0


def orbital_modes(n, twist, k, chirality):
    """Twisted hopping, commutator current, and number current in site basis."""
    sites = np.arange(n)
    phase = np.exp(2j * math.pi * k * (sites + 0.5) / n)
    forward = np.zeros((n, n))
    forward[sites, (sites + 1) % n] = 1
    forward[-1, 0] = twist
    bonds = []
    for y in sites:
        hop = np.zeros((n, n))
        hop[y] = forward[y]
        bonds.append(-(hop + hop.T))
    energy = n / (4 * math.pi) * np.einsum("y,yab->ab", phase, bonds)
    current = np.zeros((n, n), dtype=complex)
    for y in sites:
        a, b = bonds[y], bonds[(y + 1) % n]
        weight = np.exp(2j * math.pi * k * (y + 1) / n)
        current += weight * (a @ b - b @ a)
    current *= 1j * n / (8 * math.pi)
    density = np.diag(np.exp(2j * math.pi * k * sites / n))
    # Both orientations of a hop carry the same midpoint phase.
    antisymmetric = phase[:, None] * forward
    number_current = density / 2 + chirality * (antisymmetric - antisymmetric.T) / (4j)
    return (energy + chirality * current) / 2, number_current


@unittest.skipIf(np is None, "NumPy not installed")
class TestDimerWard(unittest.TestCase):
    def test_ns_two_site_projection_norm(self):
        for n in (32, 64):
            _, ns = seas(n)
            orbitals = waves(n, ns)
            covariance = (orbitals @ orbitals.conj().T)[:2, :2]
            # n0 n1 is a projection. The orbital probability multiplies label leakage.
            expected = 0.25 - 1 / (n * math.sin(math.pi / n)) ** 2
            self.assertAlmostEqual(np.linalg.det(covariance), expected, places=12)
            self.assertGreater(expected, 0.14)

    def test_cross_band_orbitals(self):
        for n in (32, 64):
            r0, s0 = seas(n)
            edge = n // 4
            base = abs(np.linalg.det(waves(n, r0).conj().T @ waves(n, s0)))
            cases = [
                (r0, s0),
                ((r0 - {edge}) | {-edge}, s0),
                ((r0 - {-edge + 1}) | {edge + 1}, s0 - {edge - 0.5} | {edge + 0.5}),
                (r0 | {-edge, edge + 1}, s0 | {-edge - 0.5, edge + 0.5}),
                (r0 - {edge, -edge + 1}, s0 - {edge - 0.5, edge - 1.5}),
            ]
            for case, (ramond, ns) in enumerate(cases):
                with self.subTest(n=n, case=case):
                    self.check_orbitals(n, ramond, ns, r0, s0, base, control=case == 0)

    def check_orbitals(self, n, ramond, ns, r0, s0, base, control):
        r, s = waves(n, ramond), waves(n, ns)
        overlap = r.conj().T @ s
        ratio = abs(np.linalg.det(overlap)) / base
        self.assertAlmostEqual(ratio / change_set_ratio(n, ramond, ns, r0, s0), 1, places=11)
        density = s @ np.linalg.solve(overlap, r.conj().T)
        z_r = np.array([root(n, x) for x in sorted(ramond)])
        z_s = np.array([root(n, x) for x in sorted(ns)])
        rho = np.prod(z_s) / np.prod(z_r)
        tau = z_s.sum() - z_r.sum()
        tau2 = (z_s ** 2).sum() - (z_r ** 2).sum()
        insertion = np.linalg.det(density[:2, :2])
        self.assertAlmostEqual(insertion, ((1 - rho) ** 2 + rho * abs(tau) ** 2) / 4, places=11)
        if control:
            wrong = ((1 - rho.conjugate()) ** 2 + rho.conjugate() * abs(tau) ** 2) / 4
            self.assertGreater(abs(insertion - wrong), 0.45)

        np.testing.assert_allclose(
            [density[-1, 0], density[0, -1], density[0, -2], density[-2, 0]],
            [-tau.conjugate() / 2, -tau / 2, (tau ** 2 - tau2) / 4,
             -((tau ** 2 + tau2).conjugate()) / 4],
            rtol=0, atol=1e-11,
        )
        for chirality in (-1, 1):
            zero_r, _ = orbital_modes(n, 1, 0, chirality)
            zero_s, _ = orbital_modes(n, -1, 0, chirality)
            for m in (-2, 1):
                k = -chirality * m
                stress_r, current_r = orbital_modes(n, 1, k, chirality)
                stress_s, current_s = orbital_modes(n, -1, k, chirality)
                stress = np.trace(((stress_r - zero_r) - (stress_s - zero_s)) @ density)
                current = np.trace((current_r - current_s) @ density)
                phase = cmath.exp(-1j * math.pi * k / n)
                a_energy = -n / (2 * math.pi) * (phase - 1)
                a_current = 1j * n / (4 * math.pi) * (phase ** 2 - 1)
                energy_term = -a_energy * tau.real / 2
                current_term = chirality * a_current * ((tau ** 2).real - 1j * tau2.imag) / 4
                self.assertAlmostEqual(stress, energy_term + current_term, places=11)
                self.assertAlmostEqual(current, -chirality * phase * tau.imag / 2, places=11)
                if control:
                    self.assertGreater(abs(stress - (energy_term - current_term)), 0.2)


if __name__ == "__main__":
    unittest.main()
