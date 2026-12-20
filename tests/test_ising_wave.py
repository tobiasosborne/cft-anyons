"""Small signed Fourier diagnostics for PR110. The estimates are analytic."""
import unittest

import numpy as np

from test_refinement_complex import BASE, MASS, TILT, symbol


DIVERGENCE = MASS.copy()
DIVERGENCE[4:, 4:] -= MASS[:4, :4]
FRAME = np.array([[1, 1], [1, -1], [1, 1], [1, -1]]) / 2
PHASE = np.diag([1, 1j])
G = np.diag([1, -1])
H = np.array([[0, 1], [1, 0]])


def two_momentum(word, outgoing, incoming):
    blocks = word.reshape(2, 4, 2, 4)
    left = np.exp(-1j * outgoing * np.arange(2))
    right = np.exp(1j * incoming * np.arange(2))
    return -2j * np.einsum("a,asbt,b->st", left, blocks, right)


def angle(n, offset):
    return 2 * np.pi * offset / n


def low_creator(word, n, offset, reference=None):
    levels, vectors = np.linalg.eigh(symbol(word, angle(n, offset)))
    energy, vector = n * levels[2], vectors[:, 2]
    if reference is not None:
        overlap = np.vdot(reference, vector)
        vector *= np.conjugate(overlap) / abs(overlap)
    return energy, vector


def pair_coefficient(word, n, p, r, references=(None, None)):
    ep, up = low_creator(word, n, p, references[0])
    er, ur = low_creator(word, n, r, references[1])
    block = two_momentum(word, angle(n, p), -angle(n, r))
    return ep + er, n * np.vdot(up, block @ ur.conj())


class IsingWaveTests(unittest.TestCase):
    def test_divergence_keeps_energies_and_changes_first_harmonic(self):
        weight = .05
        changed = BASE + weight * DIVERGENCE
        for offset in (-3.5, -.5, 0, 1, 2.5):
            kappa = angle(32, offset)
            np.testing.assert_allclose(symbol(changed, kappa), symbol(BASE, kappa),
                                       atol=1e-14)
        for sign in (-1, 1):
            p, r = sign * 1.5, -sign * .5
            energy, base = pair_coefficient(BASE, 512, p, r)
            new_energy, improved = pair_coefficient(changed, 512, p, r)
            self.assertAlmostEqual(new_energy, energy, places=12)
            self.assertLess(abs(base), .01)
            self.assertAlmostEqual(abs(improved), 4 * np.pi * weight, delta=.01)

    def test_second_harmonics_resolve_the_tilt(self):
        tilt = .03
        word = BASE + tilt * TILT
        for sign in (-1, 1):
            speed = 1 + sign * 2 * tilt
            energy, amplitude = pair_coefficient(word, 128, sign * 1.5, sign * .5)
            self.assertAlmostEqual(energy, 4 * np.pi * speed, delta=.01)
            self.assertAlmostEqual(abs(amplitude), np.pi * speed, delta=.01)

    def test_mass_and_improvement_in_separate_components(self):
        n = 256
        tilt = .03
        weight = .05
        for mass in (-1.2, 0., 1.2):
            # In the oriented real frame n T(0)|low = i mass J.
            word = BASE + mass / (2 * n) * MASS + tilt * TILT + weight * DIVERGENCE
            for sign in (-1, 1):
                p, r = sign * 1.5, -sign * .5
                values = []
                coordinates = []
                for offset in (p, r):
                    block = 2 * np.pi * offset * (G + 2 * tilt * np.eye(2))
                    eigenvalues, eigenvectors = np.linalg.eigh(block - mass * H)
                    values.append(eigenvalues[-1])
                    coordinates.append(eigenvectors[:, -1])
                zp, zr = coordinates
                reference = tuple(FRAME @ PHASE @ z for z in coordinates)
                _, amplitude = pair_coefficient(word, n, p, r, reference)
                mass_part = .5 * (values[0] - values[1]) * (zp @ G @ zr)
                improvement_part = -4 * np.pi * sign * weight * (zp @ H @ G @ zr)
                self.assertAlmostEqual(amplitude.real, mass_part, delta=.03)
                self.assertAlmostEqual(amplitude.imag, improvement_part, delta=.03)


if __name__ == "__main__":
    unittest.main()
