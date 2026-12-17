"""Finite regressions for the faithful permutation-site example."""

from itertools import permutations
from math import sqrt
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
