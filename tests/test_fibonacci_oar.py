"""Finite Fibonacci fusion-path checks of two local refinement maps."""

import itertools
import math
import unittest

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None


UNIT, TAU = 0, 1
PHI = (1 + math.sqrt(5)) / 2
C = 1 / PHI
TOL = 1e-10


def bond_projectors(length, total):
    """Adjacent unit projections in the left-comb tree with a fixed total."""
    words = [(UNIT, *internal, total) for internal in itertools.product((UNIT, TAU), repeat=length - 1)]
    paths = [word for word in words if all(a or b for a, b in zip(word, word[1:]))]
    f_move = np.array([[C, math.sqrt(C)], [math.sqrt(C), -C]])
    bonds = np.zeros((length - 1, len(paths), len(paths)))
    for i, bond in enumerate(bonds, start=1):
        for row, left in enumerate(paths):
            if left[i - 1] != left[i + 1]:
                continue  # Fusing the two physical labels to the unit must preserve the outer label.
            # With outer label 1 only the intermediate tau path is available.
            column = (0, 1) if left[i - 1] == UNIT else f_move[:, UNIT]
            for col, right in enumerate(paths):
                if left[:i] == right[:i] and left[i + 1:] == right[i + 1:]:
                    bond[row, col] = column[left[i]] * column[right[i]]
    return bonds


@unittest.skipIf(np is None, "NumPy not installed")
class FibonacciOAR(unittest.TestCase):
    def line(self, projector):
        values, vectors = np.linalg.eigh(projector)
        np.testing.assert_allclose(values, [0] * (len(values) - 1) + [1], atol=TOL)
        vector = vectors[:, -1]
        return vector * np.sign(vector[np.argmax(abs(vector))])

    def ternary(self, t):
        norms, expectations = [], []
        for total in (UNIT, TAU):
            bonds = bond_projectors(6, total)
            # A cup in each triple fixes an intertwiner from the remaining tau labels.
            cup_words = np.column_stack([self.line(bonds[i] @ bonds[j])
                                         for i, j in itertools.product((0, 1), (3, 4))])
            wave = cup_words @ np.array([1, t, t, t * t])
            norm = np.linalg.norm(wave)
            wave /= norm
            norms.append(norm)
            expectations.append(np.einsum("i,kij,j->k", wave, bonds, wave))
        return np.array(norms), np.array(expectations)

    def test_projector_relations_and_binary_compression(self):
        for total in (UNIT, TAU):
            with self.subTest(total=total):
                bonds = bond_projectors(4, total)
                np.testing.assert_allclose(bonds @ bonds, bonds, atol=TOL)
                np.testing.assert_allclose(bonds[0] @ bonds[1] @ bonds[0], C ** 2 * bonds[0], atol=TOL)
                np.testing.assert_allclose(bonds[0] @ bonds[2], bonds[2] @ bonds[0], atol=TOL)
                identity = np.eye(bonds.shape[1])
                # Both pairs use the unique tau summand of tau tensor tau.
                binary = self.line((identity - bonds[0]) @ (identity - bonds[2]))
                compressed = np.einsum("i,kij,j->k", binary, bonds, binary)
                across = C ** 3 + C ** 2 * (total == UNIT)
                np.testing.assert_allclose(compressed, [0, across, 0], atol=TOL)

    def test_ternary_compression_from_cup_words(self):
        for t in (0, -0.5, 0.5, 1):
            with self.subTest(t=t):
                norms, compressed = self.ternary(t)
                d = 1 + t ** 2 + 2 * t * C
                left, right = (1 + t * C) ** 2 / d, (t + C) ** 2 / d
                slope = (1 - 1 / d) * (1 - t ** 2 / d)
                across = C ** 2 + slope * (np.array([1, 0]) - C ** 2)
                np.testing.assert_allclose(norms, d, atol=TOL)
                np.testing.assert_allclose(compressed[:, [0, 1, 3, 4]],
                                           [[left, right, left, right]] * 2, atol=TOL)
                np.testing.assert_allclose(compressed[:, 2], across, atol=TOL)

    def test_tuned_average_and_translation_obstruction(self):
        root_sum = C + math.sqrt(9 * C ** 2 + 3)
        t = (root_sum - math.sqrt(root_sum ** 2 - 4)) / 2
        self.assertTrue(0 < t < 1)
        _, tuned = self.ternary(t)
        self.assertAlmostEqual(tuned[0, 2] - tuned[1, 2], 1 / 3)
        _, wrong_sign = self.ternary(-t)
        self.assertGreater(abs(wrong_sign[0, 2] - wrong_sign[1, 2] - 1 / 3), 0.25)

        # Restrict the averaged channel to the span of 1 and the unit projection.
        basis = np.array([[1, 1], [1, 0]])
        images = np.column_stack((np.ones(2), tuned[:, :3].mean(axis=1)))
        transfer = np.linalg.solve(basis, images)
        np.testing.assert_allclose(np.linalg.eigvals(transfer), [1, 1 / 9], atol=TOL)
        center = transfer[0, 1] / (1 - transfer[1, 1])
        centered = np.array([-center, 1])
        np.testing.assert_allclose(transfer @ centered, centered / 9, atol=TOL)

        # Even the smaller tuned internal expectation exceeds either across value.
        self.assertGreater(tuned[:, :2].min(), tuned[:, 2].max())
        _, aligned = self.ternary(1)
        _, opposed = self.ternary(-1)
        # At |t|=1 the internal expectations agree, but still miss the across range.
        np.testing.assert_allclose(opposed[:, 0], opposed[:, 1], atol=TOL)
        self.assertLess(opposed[:, :2].max(), opposed[:, 2].min())
        floor = (1 + C ** 2) / 2
        ceiling = aligned[:, 2].max()
        self.assertGreater(floor - ceiling, 0.01)
        for angle in (0, t, 0.5, 1, 2):
            with self.subTest(angle=angle):
                _, compressed = self.ternary(angle)
                self.assertGreaterEqual(compressed[:, :2].mean(axis=1).min(), floor - TOL)
                self.assertLessEqual(compressed[:, 2].max(), ceiling + TOL)


if __name__ == "__main__":
    unittest.main()
