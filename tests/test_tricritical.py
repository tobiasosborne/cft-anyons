"""Finite diagnostics of the current-filter identities and the first current grade."""

import itertools
import math
import unittest
from fractions import Fraction

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None


TOL = 1e-10


def momenta(n, offset):
    return 2 * np.pi * (np.arange(-n // 2, n // 2) + offset) / n


def majority(kappa, eps, degree):
    if degree < 1 or degree % 2 == 0:
        raise ValueError("majority filter degree must be positive and odd")
    prob = (1 + eps * np.sin(kappa)) / 2
    return sum(math.comb(degree, j) * prob ** j * (1 - prob) ** (degree - j)
               for j in range(degree // 2 + 1, degree + 1))


def site_densities(kappa, filt, flavour):
    n = len(kappa)
    waves = np.exp(1j * np.outer(np.arange(n), kappa)) / np.sqrt(n)
    smeared = (waves * filt) @ waves.conj().T
    return waves, np.array([np.kron(np.outer(v, v.conj()), flavour) for v in smeared.T])


def fourier(densities, eps):
    return np.fft.fft(densities, axis=0)[eps * np.arange(len(densities)) % len(densities)]


def cyclic_distance(n):
    t = np.arange(n)
    return np.minimum(t, n - t)


def fermionic_lift(matrix, particles):
    """The number-conserving one-body lift, on one fixed exterior power."""
    words = list(itertools.combinations(range(len(matrix)), particles))
    index = {word: i for i, word in enumerate(words)}
    lifted = np.zeros((len(words), len(words)), dtype=complex)
    for col, word in enumerate(words):
        for source in word:
            lifted[col, col] += matrix[source, source]
            for target in range(len(matrix)):
                if target not in word:
                    low, high = sorted((source, target))
                    crossed = sum(low < i < high for i in word)
                    moved = tuple(sorted(set(word) - {source} | {target}))
                    lifted[index[moved], col] += (-1) ** crossed * matrix[target, source]
    return lifted


@unittest.skipIf(np is None, "NumPy not installed")
class CurrentFilters(unittest.TestCase):
    def test_one_body_symbol_filter_support_and_wrong_edge(self):
        n, degree = 24, 3
        kappa = momenta(n, 0.5)
        periodic = momenta(n, 0)
        flavour = np.array([[2, 1 + 2j], [1 - 2j, -1]])
        distance = cyclic_distance(n)
        for eps in (-1, 1):
            filt = majority(kappa, eps, degree)
            waves, densities = site_densities(kappa, filt, flavour)
            np.testing.assert_allclose(densities[0, distance.repeat(2) > degree], 0, atol=TOL)
            _, periodic_density = site_densities(periodic, majority(periodic, eps, degree), flavour)
            # Away from the cut both twists give the same site operator.
            np.testing.assert_allclose(densities[degree:-degree], periodic_density[degree:-degree], atol=TOL)
            orbitals = np.kron(waves, np.eye(2))
            currents = fourier(densities, eps)
            for m in (-3, 0, 3, n // 2 + 2):
                expected = np.zeros((n, n))
                source = np.arange(n)
                target = (source - eps * m) % n
                expected[target, source] = filt[target] * filt[source]
                np.testing.assert_allclose(orbitals.conj().T @ currents[m % n] @ orbitals,
                                           np.kron(expected, flavour), atol=TOL)

            filled = np.cos(kappa) > 0
            blocks = []
            for m in (-1, 1):
                lifted = (waves.conj().T @ currents[m % n][::2, ::2] @ waves) / flavour[0, 0]
                blocks.append(lifted[np.ix_(~filled, filled)])
            # J_{-1} creates at the chosen Fermi edge. J_1 can only create at the other edge.
            self.assertGreater(np.linalg.norm(blocks[0]), 0.99)
            self.assertLess(np.linalg.norm(blocks[1]), 1e-8)

        weight = np.cos(np.pi * np.arange(n) / n) ** (2 * degree)
        kernel = np.fft.fft(weight)
        want = [n * math.comb(2 * degree, degree + d) / 4 ** degree if d <= degree else 0
                for d in distance]
        np.testing.assert_allclose(kernel, want, atol=TOL)

    def test_positive_penalty_local_recombination_on_even_fock(self):
        n, degree, eps = 8, 1, -1
        kappa = momenta(n, 0.5)
        filt = majority(kappa, eps, degree)
        _, one_body = site_densities(kappa, filt, np.ones((1, 1)))
        mean = (filt[np.cos(kappa) > 0] ** 2).sum() / n
        density = np.array([fermionic_lift(j, 4) for j in one_body])
        density -= mean * np.eye(density.shape[1])
        current = fourier(density, eps)
        weight = np.cos(np.pi * np.arange(n) / n) ** (2 * degree)
        positive = current[0] @ current[0] / 2
        for m in range(1, n // 2):
            positive += weight[m] * current[m].conj().T @ current[m]
        self.assertGreaterEqual(np.linalg.eigvalsh(positive)[0], -TOL)

        phase = np.exp(2j * np.pi * eps * np.outer(np.arange(n), np.arange(n)) / n)
        symmetric = weight @ phase / 2
        commutator = weight[1:n // 2] @ phase[1:n // 2] / 2
        raw, correction = np.zeros_like(positive), np.zeros_like(positive)
        for y, z in itertools.product(range(n), repeat=2):
            difference = (y - z) % n
            dist = min(difference, n - difference)
            product = density[y] @ density[z]
            comm = product - density[z] @ density[y]
            if dist <= degree:
                raw += symmetric[difference] * product
            if dist <= 2 * degree:
                correction += commutator[difference] * comm
            else:
                np.testing.assert_allclose(comm, 0, atol=TOL)
        np.testing.assert_allclose(positive, raw + correction, atol=TOL)
        self.assertGreater(np.linalg.norm(positive - (raw - correction)), 0.1)

    def test_cyclic_normal_order_and_local_adjoint_correction(self):
        n, degree, eps = 24, 1, 1
        kappa = momenta(n, 0.5)
        _, density = site_densities(kappa, majority(kappa, eps, degree), np.ones((1, 1)))
        weight = np.cos(np.pi * np.arange(n) / n) ** (2 * degree)
        kernel = np.fft.ifft(weight).real
        b = np.array([sum(kernel[(y - z) % n] * density[z] for z in range(n)) for y in range(n)])
        current = fourier(b, eps)
        np.testing.assert_allclose(current, weight[:, None, None] * fourier(density, eps), atol=TOL)
        negative = np.arange(n // 2 + 1, n)
        sign_kernel = np.exp(-2j * np.pi * eps * np.outer(negative, np.arange(n)) / n).sum(axis=0)
        local = n * (b @ b)
        for y, z in itertools.product(range(n), repeat=2):
            d = (y - z) % n
            comm = b[y] @ b[z] - b[z] @ b[y]
            if min(d, n - d) <= 4 * degree:
                local[z] += sign_kernel[d] * comm
            else:
                np.testing.assert_allclose(comm, 0, atol=TOL)
        by_site = fourier(local, eps)

        def ordered(m):
            return (sum(current[r] @ current[(m - r) % n] for r in negative)
                    + sum(current[(m - r) % n] @ current[r] for r in range(n // 2 + 1)))

        for m in (0, 1, 4, n // 2 - 1, n // 2 + 2):
            with self.subTest(m=m):
                actual = ordered(m)
                np.testing.assert_allclose(actual, by_site[m], atol=TOL)
                zero_commutator = current[0] @ current[m] - current[m] @ current[0]
                np.testing.assert_allclose(ordered(-m).conj().T - actual, zero_commutator, atol=TOL)
                if m == 1:
                    self.assertGreater(np.linalg.norm(zero_commutator), 0.1)

    def test_odd_periodic_zero_count(self):
        n, degree = 24, 3
        totals = []
        for offset in (0, 0.5, 0.23):
            kappa = momenta(n, offset)
            f = majority(kappa, 1, degree)
            g = majority(kappa, -1, degree)
            np.testing.assert_allclose(f + g, 1, atol=TOL)
            diagonal = f ** 2 + g ** 2
            np.testing.assert_allclose(diagonal[:n // 2], diagonal[n // 2:], atol=TOL)
            totals.append(diagonal[n // 4:3 * n // 4].sum())
        np.testing.assert_allclose(totals, totals[0], atol=TOL)

        # At zero energy the periodic reference fills +pi/2 and omits -pi/2.
        # Removing or adding either zero-mode changes the centred count by one.
        kappa = momenta(n, 0)
        count = majority(kappa, 1, degree) ** 2 + majority(kappa, -1, degree) ** 2
        filled = (kappa > -np.pi / 2 + TOL) & (kappa <= np.pi / 2 + TOL)
        self.assertAlmostEqual(count[filled].sum() - totals[1], 0)
        self.assertEqual(int(filled.sum()) % 2, 0)
        for edge, change in ((np.pi / 2, -1), (-np.pi / 2, 1)):
            occupation = filled.copy()
            slot = int(np.argmin(abs(kappa - edge)))
            occupation[slot] = not occupation[slot]
            self.assertEqual(int(occupation.sum()) % 2, 1)
            self.assertAlmostEqual(count[occupation].sum() - totals[1], change)

    def test_six_flavour_current_levels_and_weight_one_kernel(self):
        pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]) / np.sqrt(2)
        spin = [np.kron(a, np.eye(3)) for a in pauli]
        colour = [np.kron(np.eye(2), np.pad(a, ((0, 1), (0, 1)))) for a in pauli]
        numbers = [np.kron(np.eye(2), np.diag(labels)) for labels in ([1, 1, 0], [0, 0, 1])]
        generators = spin + colour + numbers
        levels = [round(np.trace(a @ a).real) for a in generators]
        self.assertEqual(levels, [3] * 3 + [2] * 3 + [4, 2])
        central_charge = 6 - sum(Fraction(3 * k, k + 2) for k in (levels[0], levels[3])) - 2
        self.assertEqual(central_charge, Fraction(7, 10))

        # At weight one a particle-hole label is a 6x6 matrix B.
        # The zero modes act by commutators and J_1 maps to the vacuum by trace pairing.
        grade = np.eye(36).reshape(36, 6, 6)
        zero_modes = np.vstack([(a @ grade - grade @ a).reshape(36, 36).T for a in generators])
        vacuum_rows = np.array([np.trace(a @ grade, axis1=1, axis2=2) for a in generators])
        self.assertEqual(np.linalg.matrix_rank(zero_modes), 34)
        self.assertEqual(np.linalg.matrix_rank(np.vstack((zero_modes, vacuum_rows))), 36)


if __name__ == "__main__":
    unittest.main()
