"""Finite star turns and scalar subdivisions from A37–A38."""
from itertools import product
from math import comb, sqrt
import unittest

try:
    import numpy as np
except ImportError:
    np = None


def star_turn(heights, half_width, start_at_leaf, entry):
    """Contract both cups in path coordinates. The centre has label -1."""
    d = sqrt(heights)
    vertices = [
        tuple(range(heights)) if (i + start_at_leaf) % 2 else (-1,)
        for i in range(2 * half_width + 1)
    ]
    blocks = {}
    for start, end in product(vertices[0], vertices[-1]):
        paths = [(start, *middle, end) for middle in product(*vertices[1:-1])]
        cup = 1.0 if half_width % 2 == 0 else d ** (0.5 if start_at_leaf else -0.5)
        turned = np.empty((len(paths), len(paths)))
        vacuum = np.zeros(len(paths))
        for i, row in enumerate(paths):
            if row == row[::-1]:
                vacuum[i] = cup / d ** (half_width / 2)
            for j, col in enumerate(paths):
                # Join the reflected row half to the column half at each endpoint.
                source = row[:half_width + 1][::-1] + col[1:half_width + 1]
                target = row[half_width:] + col[half_width:-1][::-1]
                turned[i, j] = cup**2 * entry(target, source)
        complement = np.eye(len(paths)) - np.outer(vacuum, vacuum)
        blocks[start, end] = turned, complement @ turned @ complement
    return blocks


def transverse_heat(generator, time):
    energies, vectors = np.linalg.eigh(generator)
    return (vectors * np.exp(-time * energies)) @ vectors.T


def fit_edge(edge, face, adjacent):
    log_face = np.log(face)
    width = (log_face[0, 0] - log_face[0, adjacent]) / (
        edge[0, adjacent] - edge[0, 0]
    )
    log_scale = log_face[0, 0] + width * edge[0, 0]
    return width, log_face - log_scale + width * edge


@unittest.skipIf(np is None, "NumPy is not installed")
class SpinCutsTest(unittest.TestCase):
    def test_direct_turns_and_compressed_signs(self):
        q = 3
        d = sqrt(q)
        centred = np.eye(q) - np.ones((q, q)) / q
        hopping = np.diag([2., 2., -4.]) - (np.ones((q, q)) - np.eye(q))
        # The subgroup exchanging heights 0 and 1 leaves both inputs invariant.
        for sign in (1, -1):
            with self.subTest(sign=sign):
                edge = -sign * centred
                blocks = star_turn(q, 1, False, lambda a, b: -edge[b[0], b[-1]])
                turned, compressed = blocks[-1, -1]
                np.testing.assert_allclose(turned, -edge / d)
                np.testing.assert_allclose(compressed, turned, atol=1e-14)
                self.assertEqual(np.linalg.eigvalsh(compressed)[0] >= -1e-14, sign > 0)

                blocks = star_turn(q, 1, True, lambda a, b: -sign * hopping[a[1], b[1]])
                for (x, y), (turned, compressed) in blocks.items():
                    self.assertAlmostEqual(turned.item(), -sign * d * hopping[y, x])
                    expected = 0 if x == y else sign * d
                    self.assertAlmostEqual(compressed.item(), expected)

        # A nonsymmetric matrix detects a transposition error in the reverse turn.
        matrix = np.arange(q * q).reshape(q, q)
        blocks = star_turn(q, 1, True, lambda a, b: matrix[a[1], b[1]])
        for (x, y), (turned, _) in blocks.items():
            self.assertAlmostEqual(turned.item(), d * matrix[y, x])

    def test_distance_two_interaction_fails_the_between_heights_cut(self):
        # The period-one range-three density Z ⊗ I ⊗ Z is invariant under bit flip.
        # Both outer traces vanish, and every translate in the strip is included.
        def negative_strip(target, source):
            if target != source:
                return 0
            spins = [1 - 2 * height for height in source if height != -1]
            return -sum(left * right for left, right in zip(spins, spins[2:]))

        blocks = star_turn(2, 6, False, negative_strip)
        _, compressed = blocks[-1, -1]
        np.testing.assert_allclose(compressed, compressed.T, atol=1e-14)
        self.assertLess(np.linalg.eigvalsh(compressed)[0], -0.1)

    def test_cube_subdivision(self):
        distance = np.array([[(x ^ y).bit_count() for y in range(8)] for x in range(8)])
        generator = -(distance == 1).astype(float)
        time = 2.0 ** -15  # Keep the width resolvable through all 16 doublings.
        width = -np.log(np.tanh(time))
        face = np.exp(-width * distance)
        p = 4
        samples = 1 + comb(p + 2, 3) - p
        for step in range(samples):
            with self.subTest(step=step):
                # Reset only the scalar after each multiplication.
                face /= face[0, 0]
                heat = transverse_heat(generator, time)
                np.testing.assert_allclose(face, heat / heat[0, 0], atol=1e-12)
                width, residual = fit_edge(distance, face, 1)
                self.assertGreater(width, 0)
                np.testing.assert_allclose(residual, 0, atol=5e-12)
                face = face @ face
                time *= 2

    def test_one_sample_can_pass_both_cuts_but_fail_subdivision(self):
        # On four heights increase the hopping rate for one matching by 20 percent.
        difference = np.bitwise_xor.outer(np.arange(4), np.arange(4))
        generator = -((difference != 0) + 0.2 * (difference == 1))
        first = transverse_heat(generator, 0.3)
        edge = -np.log(first)
        self.assertTrue(np.all(generator[np.triu_indices(4, 1)] < 0))
        centred = edge - edge.mean(axis=0) - edge.mean(axis=1)[:, None] + edge.mean()
        np.testing.assert_allclose(centred.sum(axis=0), 0, atol=1e-14)
        self.assertGreater(np.linalg.eigvalsh(-centred)[1], 0.1)
        width, residual = fit_edge(edge, first, 1)
        self.assertAlmostEqual(width, 1)
        np.testing.assert_allclose(residual, 0, atol=1e-14)

        blocked = first @ first
        np.testing.assert_allclose(blocked, transverse_heat(generator, 0.6))
        width, residual = fit_edge(edge, blocked, 1)
        self.assertGreater(width, 0)
        self.assertGreater(np.max(np.abs(residual)), 1e-3)
