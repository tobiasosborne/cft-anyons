"""Finite diagnostics for the four-particle cluster and its twisted bands."""

import unittest
from functools import reduce

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None

from scripts import variable_bank as bank


TOL = 1e-10
TWISTS = (-0.25, 0, 0.25, 0.5)


def tensor(*factors):
    return reduce(np.kron, factors)


def rotate(vector, length, steps=1):
    order = np.roll(np.arange(length), steps)
    return vector.reshape((2,) * length).transpose(order).ravel()


def cluster_line():
    """The cup-orthogonal line from the standard real plane of S3."""
    c, s = -0.5, np.sqrt(3) / 2
    r = np.array([[c, -s], [s, c]])
    f = np.diag([1, -1])
    group = [np.linalg.matrix_power(r, k) @ g for k in range(3) for g in (np.eye(2), f)]
    invariant = np.mean([tensor(g, g, g, g) for g in group], axis=0)
    cup = np.eye(2).ravel() / np.sqrt(2)
    pair = tensor(cup, cup)
    cups = np.column_stack((pair, rotate(pair, 4)))
    line = invariant - cups @ np.linalg.solve(cups.T @ cups, cups.T)
    _, basis = np.linalg.eigh(line)
    return invariant, line, cup, basis[:, -1]


def patterns(beta, length):
    for left in range(4):
        clusters, right = divmod(length - left, 4)
        yield tensor(np.eye(2 ** left), *([beta[:, None]] * clusters), np.eye(2 ** right))


def waves(n, indices):
    return np.exp(2j * np.pi * np.outer(np.arange(n), indices) / n) / np.sqrt(n)


def sea_phase(n, alpha):
    m = 2 * n
    coarse, filled, _ = bank.layout(n, m)
    q = bank.ring_operator(n, m, alpha, balanced=True)
    coarse_sea = waves(n, np.arange(-n // 4, n // 4) + alpha)
    fine_sea = waves(m, np.arange(-m // 4, m // 4) + alpha)
    transport = np.column_stack((q[:, coarse] @ coarse_sea, q[:, filled]))
    return np.linalg.det(fine_sea.conj().T @ transport)


def ramp_phase_ratio(n, u):
    a, h = n // 4, n / 32
    delta = sum(bank._cutoff((k + 0.5 + u) / h) - bank._cutoff((k + 0.5) / h)
                for k in range(-a, a))
    return np.exp(-1j * np.pi * ((2 * a - 1) * u + delta))


@unittest.skipIf(np is None, "NumPy not installed")
class ClusterDiagnostics(unittest.TestCase):
    def test_canonical_line_and_shifted_overlap(self):
        invariant, line, cup, beta = cluster_line()
        np.testing.assert_allclose(np.linalg.eigvalsh(invariant), [0] * 13 + [1] * 3, atol=TOL)
        np.testing.assert_allclose(np.linalg.eigvalsh(line), [0] * 15 + [1], atol=TOL)
        for offset in range(4):
            np.testing.assert_allclose(cup @ rotate(beta, 4, offset).reshape(4, 4), 0, atol=TOL)
        adjacent = tensor(beta, beta)
        overlaps = [np.linalg.norm(np.einsum("ijk,j->ik", adjacent.reshape(2 ** t, 16, 2 ** (4 - t)), beta))
                    for t in (1, 2, 3)]
        np.testing.assert_allclose(overlaps, [0.5, np.sqrt(11) / 6, 0.5], atol=TOL)
        # The middle split has an invertible sign channel, yet the overlaps are strict.
        sign_vector = np.array([0, 1, -1, 0]) / np.sqrt(2)
        self.assertAlmostEqual(np.linalg.norm(sign_vector @ beta.reshape(4, 4)) ** 2, 2 / 3)

    def test_polar_pattern_gate_and_cyclic_eigenvectors(self):
        _, _, _, beta = cluster_line()
        errors = []
        for length in (8, 12):
            with self.subTest(length=length):
                ranges = list(patterns(beta, length))
                joined = np.column_stack(ranges)
                values, vectors = np.linalg.eigh(joined.T @ joined)
                self.assertGreater(values[0], 0.2)
                orthogonal = joined @ ((vectors / np.sqrt(values)) @ vectors.T)
                np.testing.assert_allclose(orthogonal.T @ orthogonal, np.eye(joined.shape[1]), atol=TOL)
                phase = np.concatenate([np.repeat(1j ** s, v.shape[1]) for s, v in enumerate(ranges)])

                def discriminate(v):
                    return v + orthogonal @ ((phase[:, None] - 1) * (orthogonal.T @ v))

                np.testing.assert_allclose(discriminate(orthogonal), orthogonal * phase, atol=TOL)
                cyclic = np.column_stack([rotate(ranges[0], length, j) for j in range(4)])
                modes = cyclic @ (1j ** np.outer(np.arange(4), np.arange(4)))
                modes /= np.linalg.norm(modes, axis=0)
                np.testing.assert_allclose(modes.conj().T @ modes, np.eye(4), atol=TOL)
                for r, mode in enumerate(modes.T):
                    np.testing.assert_allclose(rotate(mode, length), (-1j) ** r * mode, atol=TOL)
                shifted = np.roll(modes, -1, axis=1)
                errors.append(np.linalg.norm(discriminate(modes) - shifted, axis=0).max())
        self.assertLess(errors[0], 0.36)
        self.assertLess(errors[1], 0.65 * errors[0])

    def test_seam_rotation_and_reference_gaps(self):
        for n in (16, 128):
            gaps = {}
            a = n // 4
            for u in TWISTS:
                with self.subTest(n=n, u=u):
                    indices = np.arange(-n // 2, n // 2) + 0.5 + u
                    angles = 2 * np.pi * indices / n
                    rotation_phase = np.exp(-1j * angles)
                    one_particle = np.roll(np.eye(n, dtype=complex), 1, axis=0)
                    one_particle[0, -1] = -np.exp(-2j * np.pi * u)
                    basis = waves(n, indices)
                    np.testing.assert_allclose(one_particle @ basis, basis * rotation_phase, atol=TOL)

                    filled = slice(a, 3 * a)
                    sea_rotation = np.prod(rotation_phase[filled])
                    np.testing.assert_allclose(sea_rotation, np.exp(-1j * np.pi * u), atol=TOL)
                    np.testing.assert_allclose(sea_rotation ** 8, 1, atol=TOL)
                    # A particle-hole excitation on the right branch has spin one.
                    moved = sea_rotation * rotation_phase[3 * a] / rotation_phase[3 * a - 1]
                    np.testing.assert_allclose(moved ** 8, np.exp(-2j * np.pi * 8 / n), atol=TOL)
                    # Two particles on each branch give charge four and spin 4u.
                    charged = sea_rotation * np.prod(rotation_phase[[a - 2, a - 1, 3 * a, 3 * a + 1]])
                    np.testing.assert_allclose(charged ** 8, np.exp(-2j * np.pi * 8 * 4 * u / n), atol=TOL)

                    energies = -2 * np.cos(angles)
                    self.assertLessEqual(energies[filled].max(), TOL)
                    self.assertGreaterEqual(energies[:a].min(), -TOL)
                    self.assertGreaterEqual(energies[3 * a:].min(), -TOL)
                    gaps[u] = n / (4 * np.pi) * (energies[filled].sum() + 2 / np.sin(np.pi / n))
                    exact_gap = n * np.sin(np.pi * u / n) ** 2 / (np.pi * np.sin(np.pi / n))
                    self.assertAlmostEqual(gaps[u], exact_gap, places=10)
                    if u == 0.5:
                        # The occupied right endpoint and vacant left endpoint are both zero modes.
                        np.testing.assert_allclose(energies[[3 * a - 1, a - 1]], 0, atol=TOL)
                    if u == 0:
                        ns_first = n / (2 * np.pi) * np.min(np.abs(energies)) * 2
            q_four = min(gaps[-0.25], gaps[0.25], gaps[0.5], ns_first)
            q_two = min(gaps[0.5], ns_first)
            self.assertAlmostEqual(q_four, 1 / 16, delta=0.1 / n ** 2)
            self.assertAlmostEqual(q_two, 1 / 4, delta=0.25 / n ** 2)

    def test_balanced_doubling_phase_ratio(self):
        for n, bound in ((16, 0.75), (48, 0.031), (128, 0.0008)):
            ns = sea_phase(n, 0.5)
            self.assertAlmostEqual(ns, bank.reference_phase(n, 2 * n))
            for u in (-0.25, 0.25, 0.5):
                with self.subTest(n=n, u=u):
                    ratio = sea_phase(n, 0.5 + u) / ns
                    np.testing.assert_allclose(ratio, ramp_phase_ratio(n, u), atol=TOL)
                    self.assertLess(abs(ratio - 1), bound)
                    if n == 16 and abs(u) == 0.25:
                        self.assertGreater(abs(ratio - 1), 0.7)
        for u in (-0.25, 0.25):
            self.assertLess(abs(ramp_phase_ratio(512, u) - 1), 2e-9)


@unittest.skipIf(np is None, "NumPy not installed")
class ClusterInsertion(unittest.TestCase):
    def test_local_projector_between_cluster_phases(self):
        _, _, _, beta = cluster_line()
        pair = tensor(beta, beta)
        contractions = [np.einsum("abc,b->ac", pair.reshape(2 ** t, 16, 2 ** (4 - t)), beta)
                        for t in (3, 2, 1)]
        expected = np.array([1] + [np.linalg.norm(c) ** 2 for c in contractions])
        fourier = 1j ** np.arange(4)
        limit = np.vdot(fourier, expected) / 4
        self.assertAlmostEqual(limit, 25 / 144)
        errors = []
        for p in (8, 12):
            clusters = [beta] * (p // 4)
            raw = [rotate(tensor(*clusters), p, h) for h in range(4)]
            projected = [beta @ word.reshape(16, -1) for word in raw]
            np.testing.assert_allclose([np.linalg.norm(v) ** 2 for v in projected], expected, atol=TOL)
            middle = tensor(np.ones(1), *clusters[2:])
            for h, contraction in enumerate(contractions, 1):
                # The remainder begins with the next cluster's tail of h labels.
                want = np.einsum("ab,c->bca", contraction, middle).ravel()
                np.testing.assert_allclose(projected[h], want, atol=TOL)
            raw = np.column_stack(raw)
            projected = np.column_stack(projected)
            projected_chi0 = projected.sum(axis=1) / np.linalg.norm(raw.sum(axis=1))
            projected_chi1 = (projected @ fourier) / np.linalg.norm(raw @ fourier)
            errors.append(abs(np.vdot(projected_chi1, projected_chi0) - limit))
        self.assertLess(errors[0], 0.1)
        self.assertLess(errors[1], 0.5 * errors[0])

    @staticmethod
    def log_overlap(n, u):
        l = np.arange(1, n // 2)
        s = np.sin(np.pi * u / n) ** 2
        return l @ np.log1p(-s / np.sin(np.pi * l / n) ** 2) + n / 4 * np.log1p(-s)

    def test_sea_overlap_and_quarter_twist_exponent(self):
        for u in (-0.25, 0.25):
            for n in (16, 64, 128):
                with self.subTest(n=n, u=u):
                    indices = np.arange(-n // 4, n // 4) + 0.5
                    s, r = waves(n, indices), waves(n, indices + u)
                    phase, log_abs = np.linalg.slogdet(r.conj().T @ s)
                    self.assertAlmostEqual(phase, np.exp(-1j * np.pi * u * (n - 1) / 2))
                    self.assertAlmostEqual(log_abs, self.log_overlap(n, u))
            # Subtracting the harmonic divergence gives this convergent series.
            l = np.arange(1, 8193, dtype=float)
            a = (u / l) ** 2
            log_limit = -u ** 2 * (1 + np.euler_gamma - np.log(np.pi)) + l @ (np.log1p(-a) + a)
            coarse = self.log_overlap(16, u) + np.log(16) / 16
            fine = self.log_overlap(4096, u) + np.log(4096) / 16
            self.assertGreater(abs(coarse - log_limit), 1e-4)
            self.assertLess(abs(fine - log_limit), 2e-8)

    def test_occupied_insertion_by_slater_minors(self):
        from itertools import combinations

        n = 16
        indices = np.arange(-n // 4, n // 4) + 0.5
        s = waves(n, indices)
        block = s[:4]
        for u in (-0.25, 0.25):
            with self.subTest(u=u):
                r = waves(n, indices + u)
                overlap = r.conj().T @ s
                ratio = np.linalg.det(block @ np.linalg.solve(overlap, r[:4].conj().T))
                inserted = 0j
                for tail in combinations(range(4, n), n // 2 - 4):
                    sites = [0, 1, 2, 3, *tail]
                    inserted += np.linalg.det(r[sites]).conjugate() * np.linalg.det(s[sites])
                self.assertAlmostEqual(ratio, inserted / np.linalg.det(overlap))
                lower = np.cos(np.pi * u) ** 4 * np.linalg.det(block @ block.conj().T).real
                self.assertGreater(lower, 0)
                self.assertGreater(abs(ratio), lower)
                np.testing.assert_allclose(ratio / abs(ratio), 1j * np.sign(u), atol=TOL)


if __name__ == "__main__":
    unittest.main()
