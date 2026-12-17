"""Finite regressions for the faithful permutation-site example."""

from itertools import permutations, product
from math import pi, sin, sqrt
import unittest

from scripts.spin_selection import (
    cut_string,
    edge_energy,
    full_turn,
    group_action,
    hamiltonian_action,
    inverse,
    permute_height,
    positive_shift,
    site_action,
)


class SpinSelectionTests(unittest.TestCase):
    def setUp(self):
        self.seam = (1, 2, 0)
        self.word = (1, 2, 4, 0, 7, 3)

    def test_seam_orientation_and_covariance(self):
        seam, word = self.seam, self.word
        forward = positive_shift(word, seam)
        self.assertEqual(forward, (5, 1, 2, 4, 0, 7))
        self.assertNotEqual(forward, positive_shift(word, inverse(seam)))
        expected = {positive_shift(output, seam): coefficient
                    for output, coefficient in hamiltonian_action(word, 3, seam)}
        self.assertEqual(dict(hamiltonian_action(forward, 3, seam)), expected)
        shifted = word
        for _ in word:
            shifted = positive_shift(shifted, seam)
        self.assertEqual(shifted, full_turn(word, seam))
        self.assertNotEqual(shifted, word)
        translated_seam, translated = group_action(word, seam, (1, 0, 2))
        expected = {group_action(output, seam, (1, 0, 2))[1]: coefficient
                    for output, coefficient in hamiltonian_action(word, 3, seam)}
        self.assertEqual(dict(hamiltonian_action(translated, 3, translated_seam)), expected)

    def test_unit_multiplicity_and_stabilisers(self):
        group = tuple(permutations(range(3)))
        images = {tuple(permute_height(1 << bit, element) for bit in range(3))
                  for element in group}
        self.assertEqual(len(images), len(group))
        self.assertTrue(all(permute_height(height, element) == height
                            for height in (0, 7) for element in group))
        orbit = {permute_height(1, element) for element in group}
        self.assertEqual(orbit, {1, 2, 4})
        self.assertEqual(sum(permute_height(1, element) == 1 for element in group), 2)
        # Both the empty state and the normalised singleton orbit sum are invariant.
        action = dict(site_action(0, 3))
        self.assertAlmostEqual(sum(action[height] for height in orbit) / sqrt(len(orbit)),
                               -sqrt(3))

    def test_bare_cut_changes_only_the_crossing_edge(self):
        seam, word = self.seam, self.word
        element, cut = (1, 0, 2), 3
        new_seam, updated = cut_string(word, seam, element, cut)
        self.assertEqual((new_seam, updated), ((2, 1, 0), (2, 1, 4, 0, 7, 3)))
        self.assertEqual(cut_string(updated, new_seam, inverse(element), cut), (seam, word))
        self.assertEqual(permute_height(updated[0], new_seam), permute_height(word[0], seam))
        expected_change = (edge_energy(updated[cut - 1], updated[cut])
                           - edge_energy(word[cut - 1], word[cut]))
        self.assertEqual(next(hamiltonian_action(updated, 3, new_seam))[1]
                         - next(hamiltonian_action(word, 3, seam))[1], expected_change)

    def test_open_chain_and_even_bit_count(self):
        # F23 works at even m too. Odd m is used to classify the A36 solutions.
        word = (1, 0, 3)
        open_chain = dict(hamiltonian_action(word, 2))
        ring = dict(hamiltonian_action(word, 2, (0, 1)))
        self.assertEqual(open_chain.pop(word), 12)
        self.assertEqual(ring.pop(word), 14)
        self.assertEqual(open_chain, ring)
        self.assertEqual(len(open_chain), 6)
        self.assertEqual(set(open_chain.values()), {-1})
        with self.assertRaises(ValueError):
            cut_string(word, (0, 1), self.seam, 1)


try:
    import numpy as np
except ImportError:
    np = None


@unittest.skipIf(np is None, "requires NumPy")
class SpinMultiplicityTests(unittest.TestCase):
    @staticmethod
    def one_bit_hamiltonian(sites, ring):
        size = 1 << sites
        matrix = np.zeros((size, size))
        seam = (0,) if ring else None
        for column in range(size):
            word = tuple((column >> site) & 1 for site in range(sites))
            for output, coefficient in hamiltonian_action(word, 1, seam):
                row = sum(bit << site for site, bit in enumerate(output))
                matrix[row, column] = coefficient
        return matrix

    def test_one_site_state_and_transition_energy(self):
        for sites in (4, 8):
            with self.subTest(sites=sites):
                matrix = self.one_bit_hamiltonian(sites, ring=True)
                values, vectors = np.linalg.eigh(matrix)
                amplitudes = vectors[:, 0].reshape(-1, 2)
                density = amplitudes.T @ amplitudes
                flip_mean = 1 / (sites * sin(pi / (2 * sites)))
                expected_bit = np.array([[1, flip_mean], [flip_mean, 1]]) / 2
                actual = np.kron(density, np.kron(density, density))
                expected = np.kron(expected_bit, np.kron(expected_bit, expected_bit))
                np.testing.assert_allclose(actual, expected, atol=1e-12)

                plus, minus = np.array([[1, 1], [1, -1]]) / sqrt(2)
                exterior = amplitudes @ plus
                # P gives three plus outputs. A gives their symmetric one-minus replacement.
                outputs = [np.outer(exterior, state).ravel() for state in (plus, minus)]
                physical = (matrix - values[0] * np.eye(len(matrix))) * sites / (4 * pi)
                p = ((1 + flip_mean) / 2) ** 3
                projected = ((0, 0, 0),)
                created = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

                def product_moment(terms, operators):
                    return sum(np.prod([outputs[a] @ op @ outputs[b]
                                        for a, b, op in zip(left, right, operators)])
                               for left, right in product(terms, repeat=2)) / len(terms)

                identity = np.eye(len(matrix))

                def mean_energy(terms):
                    return sum(product_moment(
                        terms, [physical if bit == active else identity for bit in range(3)])
                        for active in range(3))

                self.assertAlmostEqual(product_moment(created, [identity] * 3), p)
                self.assertAlmostEqual(mean_energy(created) - mean_energy(projected),
                                       sites * p / (2 * pi))
                vacuum_projector = np.outer(vectors[:, 0], vectors[:, 0])
                self.assertAlmostEqual(product_moment(created, [vacuum_projector] * 3), 0)

    def test_ring_and_strip_energy_references(self):
        sites = 8
        ring = np.linalg.eigvalsh(self.one_bit_hamiltonian(sites, ring=True))[0]
        strip = np.linalg.eigvalsh(self.one_bit_hamiltonian(sites, ring=False))[0]
        ring_reference = 2 * sites - 2 / sin(pi / (2 * sites))
        strip_reference = ring_reference - 1 + (1 - 2 / pi)
        self.assertAlmostEqual(ring, ring_reference)
        self.assertAlmostEqual(strip - strip_reference,
                               2 / pi + 2 / sin(pi / (2 * sites))
                               - 1 / sin(pi / (4 * sites + 2)))
