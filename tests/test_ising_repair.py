"""Small one-body diagnostics for the proposed PR109. No asymptotic tests."""

import unittest
from importlib.util import find_spec

from test_ising_wavelet import majorana_bank

if find_spec("numpy"):
    import numpy as np


def shift(length, seam):
    result = np.eye(length, k=1, dtype=np.result_type(1.0, seam))
    result[-1, 0] = seam
    return result


@unittest.skipUnless(find_spec("numpy"), "NumPy required")
class TestIsingRepair(unittest.TestCase):
    def test_fixed_mass_word_changes_the_symmetric_speed(self):
        kappa = 0.1
        for tau in (-0.07, 0.07):
            forward = shift(4, np.exp(1j * kappa))
            forward[[0, 2], [1, 3]] += tau
            symbol = -2j * (forward - forward.conj().T)
            low = np.linalg.eigvalsh(symbol)[2]
            expected = 4 * tau**2 + 16 * (1 + tau) * np.sin(kappa / 4)**2
            self.assertAlmostEqual(low**2, expected, places=13)
            coefficient = (low**2 - 4 * tau**2) / (16 * np.sin(kappa / 4)**2)
            self.assertAlmostEqual(coefficient, 1 + tau, places=12)

    def test_conjugated_bank_order_on_both_seams(self):
        m, n = 8, 18
        # A nontrivial real cell rotation composed with unequal-speed dispersion.
        angle = 0.07
        rotation = np.eye(4)
        rotation[np.ix_([0, 2], [0, 2])] = [
            [np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]
        ]
        coarse_rotation = np.kron(np.eye(m), rotation)
        fine_rotation = np.kron(np.eye(n), rotation)
        for seam in (-1, 1):
            with self.subTest(seam=seam):
                old_bank, retained = majorana_bank(m, n, 0.5 if seam < 0 else 1.0)
                detail = sorted(set(range(4 * n)) - set(retained))
                old_bank = old_bank.real
                # The whole-cup index shift commutes with the detail cost and
                # fixes all retained columns, so it cancels in this test.
                input_rotation = np.eye(4 * n)
                retained_block = np.ix_(retained, retained)
                input_rotation[retained_block] = coarse_rotation
                bank = fine_rotation @ old_bank @ input_rotation.T

                input_energy = np.zeros((4 * n, 4 * n), complex)
                for size, coordinate_change in ((m, coarse_rotation), (n, fine_rotation)):
                    forward = shift(4 * size, seam)
                    skew = forward - forward.T + 0.03 * (forward @ forward - forward.T @ forward.T)
                    energy = coordinate_change @ (-2j * size * skew) @ coordinate_change.T
                    if size == m:
                        input_energy[retained_block] = energy
                    else:
                        fine_energy = energy
                for a, b in zip(detail[::2], detail[1::2]):
                    input_energy[a, b], input_energy[b, a] = -1j * n, 1j * n

                increments, vectors = np.linalg.eigh(input_energy)
                creators = vectors[:, increments > 1e-8]
                if seam > 0:
                    zero = np.zeros(4 * n, complex)
                    zero[retained] = coarse_rotation @ np.tile([1, 1j, 1, 1j], m)
                    creators = np.column_stack((creators, zero / np.linalg.norm(zero)))
                fine_creators = bank @ creators
                residual = fine_energy @ fine_creators
                compressed = fine_creators.conj().T @ residual
                np.testing.assert_allclose(residual, fine_creators @ compressed, atol=1e-9)
                margin = compressed - creators.conj().T @ input_energy @ creators
                self.assertGreaterEqual(np.linalg.eigvalsh(margin).min(), -1e-9)

    def test_vacuum_pair_tail_has_larger_energy_norm(self):
        for n in (256, 512):
            tau = n**-2
            angles = 2 * np.pi * (np.arange(n) + 0.5) / (4 * n)
            mixing = 0.5 * np.arctan(2 * tau / ((4 + 2 * tau) * np.tan(angles)))
            overlap = np.prod(np.cos(mixing))
            patch = (1 / 32 <= angles) & (angles <= 1 / 16)
            coefficients = overlap * np.tan(mixing[patch])
            pair_energy = 4 * n * np.sin(2 * angles[patch])
            self.assertGreater(overlap, 0.999)
            self.assertLess(np.linalg.norm(coefficients), n * tau)
            self.assertGreater(np.linalg.norm(pair_energy * coefficients), 0.1 * n**1.5 * tau)


if __name__ == "__main__":
    unittest.main()
