"""T28 equations (1)–(5) on the all-unit letter summands of an Ising ring.

The marks carry either the trivial character or the nontrivial character
of the Ising grading. Their underlying objects are units in both cases.
In the normalised path basis the cut weights are (1, 1, sqrt(2)) / 2.
This checks finite packet normalisations, not a half-E8 scaling theorem.
"""
import unittest

import numpy as np


class HeightPackets(unittest.TestCase):
    n = 8
    # The window straddles the original cut. Its first gap is now the cut.
    inside = (6, 7, 0)
    outside = (1, 2, 3, 4, 5)
    heights = np.array([1., 1., np.sqrt(2)]) / 2  # 1, psi, sigma
    sign = np.array([1, 1, -1])

    def setUp(self):
        self.rows = 1 + 2 * len(self.inside)
        self.cols = 1 + 2 * len(self.outside)
        self.shape = (3, self.rows, self.cols, 2, 2)
        self.alpha = len(self.inside) / self.n
        self.indicator = np.array([j in self.inside for j in range(self.n)])
        self.phase = np.exp(2j * np.pi / self.n)

    def wave(self, z, envelope=None):
        """Columns embed a two-state spin on the window, with all heights."""
        if envelope is None:
            envelope = np.ones(self.n)
        wave = np.zeros(self.shape, complex)
        weights = self.heights * self.sign**z / np.sqrt(self.n)
        for j in range(self.n):
            row = col = 0  # all R on that side
            if j in self.inside:
                row = 1 + 2 * self.inside.index(j) + z
            else:
                col = 1 + 2 * self.outside.index(j) + z
            wave[:, row, col] = (weights[:, None, None] * np.eye(2)
                                 * self.phase**(z*j) * envelope[j])
        return wave.reshape(-1, 2)

    def apply_window(self, t, wave):
        # t[height, output letter, output spin, input letter, input spin]
        return np.einsum("ahsib,aijbc->ahjsc", t, wave.reshape(self.shape)).reshape(-1, 2)

    def test_external_mark_and_cut_weights(self):
        rng = np.random.default_rng(26)
        shape = (3, self.rows, 2, self.rows, 2)
        t = rng.normal(size=shape) + 1j * rng.normal(size=shape)
        h = (~self.indicator) / (1 - self.alpha)
        expected = np.einsum("a,ajk->jk", self.heights**2, t[:, 0, :, 0, :])
        self.assertGreater(np.linalg.norm(expected - t[:, 0, :, 0, :].mean(0)), .01)
        for z in range(2):
            for w in range(2):
                block = (w == z) * expected
                for bra, ket in [(self.wave(w, h), self.wave(z)),
                                 (self.wave(w), self.wave(z, h))]:
                    actual = bra.conj().T @ self.apply_window(t, ket)
                    np.testing.assert_allclose(actual, block, atol=2e-14)

    def test_external_detector_even_with_large_local_norm(self):
        rng = np.random.default_rng(28)
        t = 1e6 * rng.normal(size=(3, self.rows, 2, self.rows, 2))
        for z in range(2):
            # Select columns with the opposite mark outside. This test on
            # the full output is stronger than a zero matrix coefficient.
            opposite = slice(1 + (1-z), None, 2)
            output = self.apply_window(t, self.wave(z)).reshape(self.shape)
            self.assertGreater(np.linalg.norm(output), 1e5)
            np.testing.assert_array_equal(output[:, :, opposite], 0)
            target = self.wave(1-z).reshape(self.shape)
            detected = target[:, :, opposite].reshape(-1, 2)
            np.testing.assert_allclose(detected.conj().T @ detected,
                                       (1-self.alpha)*np.eye(2), atol=2e-14)

    def test_transfer_and_leakage(self):
        t = np.zeros((3, self.rows, 2, self.rows, 2), complex)
        spin = np.array([[0, -1j], [1j, 0]])
        for i, j in enumerate(self.inside):
            t[:, 2+2*i, :, 1+2*i, :] = self.sign[:, None, None] * self.phase**j * spin
        t_star = t.conj().transpose(0, 3, 4, 1, 2)
        self.assertAlmostEqual(max(np.linalg.norm(a.reshape(2*self.rows, -1), 2)
                                   for a in t), 1)
        for a, z in [(t, 0), (t_star, 1)]:
            w = 1 - z
            target = self.wave(w)
            output = self.apply_window(a, self.wave(z))
            np.testing.assert_allclose(output, self.wave(w, self.indicator) @ spin,
                                       atol=2e-14)
            np.testing.assert_allclose(self.apply_window(a, target), 0, atol=2e-14)
            np.testing.assert_allclose(target.conj().T @ output, self.alpha * spin,
                                       atol=2e-14)
            # A bare return leaves the mark in the same window. With an
            # intermediate physical projection the two amplitudes multiply.
            projected = target @ (target.conj().T @ output)
            np.testing.assert_allclose(output.conj().T @ output,
                                       self.alpha * np.eye(2), atol=2e-14)
            np.testing.assert_allclose(output.conj().T @ projected,
                                       self.alpha**2 * np.eye(2), atol=2e-14)
            leak = output / self.alpha - target @ spin
            np.testing.assert_allclose(leak.conj().T @ leak,
                                       (1/self.alpha - 1) * np.eye(2), atol=2e-14)


if __name__ == "__main__":
    unittest.main()
