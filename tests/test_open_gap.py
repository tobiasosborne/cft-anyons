"""Finite regressions for A40 and A41 on small graphs and strips."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations, product
from math import pi, prod, sin
import unittest

try:
    import numpy as np
except ImportError:
    np = None


class FreeRowTests(unittest.TestCase):
    def test_exact_colour_conditionals_and_wiring(self):
        colours = 3
        # A two-site, three-time rectangle with nonuniform edge weights.
        edges = ((0, 1, 1), (2, 3, 2), (4, 5, 1), (0, 2, 3),
                 (1, 3, 2), (2, 4, 4), (3, 5, 3))
        pins = list(product(range(colours), repeat=2))
        spin_bonds = defaultdict(Counter)
        rows = Counter()
        for word in product(range(colours), repeat=6):
            equal = [i for i, (x, y, _) in enumerate(edges) if word[x] == word[y]]
            rows[word[:2], word[-2:]] += prod(1 + edges[i][2] for i in equal)
            for opened in product((0, 1), repeat=len(equal)):
                mask = sum(bit << i for i, bit in zip(equal, opened))
                spin_bonds[word[:2]][mask] += prod(
                    edges[i][2] for i, bit in zip(equal, opened) if bit
                )

        free, wired, hit = Counter(), Counter(), set()
        for mask in range(1 << len(edges)):
            labels = list(range(6))
            weight = 1
            for i, (x, y, v) in enumerate(edges):
                if mask & (1 << i):
                    keep, merge = labels[x], labels[y]
                    labels = [keep if label == merge else label for label in labels]
                    weight *= v
            components = set(labels)
            touched = set(labels[:2])
            unfixed = len(components - touched)
            free[mask] = weight * colours ** len(components)
            wired[mask] = weight * colours ** (unfixed + 1)
            if touched.intersection(labels[-2:]):
                hit.add(mask)
            for pin in pins:
                compatible = len(touched) == 2 or pin[0] == pin[1]
                self.assertEqual(spin_bonds[pin][mask], weight * colours ** unfixed * compatible)

        def probability(weights, predicate):
            return Fraction(sum(w for mask, w in weights.items() if predicate(mask)),
                            sum(weights.values()))

        free_hit = probability(free, hit.__contains__)
        wired_hit = probability(wired, hit.__contains__)
        self.assertLess(free_hit, wired_hit)
        self.assertLessEqual(wired_hit, colours * free_hit)

        # Compare next-edge probabilities with two examined edges and ordered histories.
        def next_edge(weights, history, edge):
            matching = {mask: w for mask, w in weights.items() if mask & 3 == history}
            if sum(matching.values()):
                return probability(matching, lambda mask: mask & (1 << edge))
            return None

        for lower in [free, *spin_bonds.values()]:
            for low, high in product(range(4), repeat=2):
                if low & high != low:
                    continue
                for edge in range(2, len(edges)):
                    opening = next_edge(lower, low, edge)
                    if opening is not None:
                        self.assertLessEqual(opening, next_edge(wired, high, edge))

        # Check the coupling bound for every test of the second row via total variation.
        total = sum(rows.values())
        marginal = {b: Fraction(sum(rows[a, b] for a in pins), total) for b in pins}
        for a in pins:
            prescribed_total = sum(rows[a, b] for b in pins)
            variation = sum(abs(Fraction(rows[a, b], prescribed_total) - marginal[b])
                            for b in pins) / 2
            self.assertLessEqual(variation, wired_hit)

        # Equality of the two colours gives a whole-row observable in each row.
        first = Fraction(sum(w for (a, b), w in rows.items() if a[0] == a[1]), total)
        last = Fraction(sum(w for (a, b), w in rows.items() if b[0] == b[1]), total)
        joint = Fraction(sum(w for (a, b), w in rows.items()
                             if a[0] == a[1] and b[0] == b[1]), total)
        covariance = joint - first * last
        self.assertGreater(covariance, 0)
        self.assertLessEqual(covariance, 2 * colours * free_hit)


def potts_hamiltonian(colours, length, field, edge, *, pinned):
    sites = length - int(pinned)
    words = np.array(list(product(range(colours), repeat=sites)))
    changes = np.count_nonzero(words[:, None, :] != words[None, :, :], axis=2)
    bonds = np.pad(words, ((0, 0), (1, 1))) if pinned else words
    equal = np.count_nonzero(bonds[:, :-1] == bonds[:, 1:], axis=1)
    return words, -field * (changes == 1) - np.diag(field * sites + colours * edge * equal)


@unittest.skipIf(np is None, "requires NumPy")
class StripSpectrumTests(unittest.TestCase):
    def test_pinned_spectrum_matches_dual_translation_block(self):
        for colours, length in ((2, 4), (3, 4), (8, 2)):
            with self.subTest(colours=colours, length=length):
                words, free = potts_hamiltonian(colours, length, 0.7, 1.4, pinned=False)
                _, pinned = potts_hamiltonian(colours, length, 1.4, 0.7, pinned=True)
                reps = words[words[:, 0] == 0]
                orbits = (reps.T[:, :, None] + np.arange(colours)) % colours
                indices = np.ravel_multi_index(orbits, (colours,) * length)
                basis = np.eye(len(words))[indices].sum(axis=1).T / np.sqrt(colours)
                block = basis.T @ free @ basis
                np.testing.assert_allclose(free @ basis, basis @ block, atol=1e-12)
                np.testing.assert_allclose(np.linalg.eigvalsh(block),
                                           np.linalg.eigvalsh(pinned), atol=1e-12)

    def test_cube_invariant_excitation_on_both_strips(self):
        # Three cube coordinates with their faithful S3 action, at N = 2.
        length, coordinates = 2, 3
        for pinned in (False, True):
            with self.subTest(pinned=pinned):
                sites = length - int(pinned)
                words = np.array(list(product(range(2), repeat=sites * coordinates)))
                changes = np.count_nonzero(words[:, None, :] != words[None, :, :], axis=2)
                heights = words.reshape(-1, sites, coordinates)
                bonds = np.pad(heights, ((0, 0), (1, 1), (0, 0))) if pinned else heights
                equal = np.count_nonzero(bonds[:, :-1] == bonds[:, 1:], axis=(1, 2))
                hamiltonian = -(changes == 1).astype(float) - np.diag(sites * coordinates + 2 * equal)
                transformed = [
                    np.ravel_multi_index(heights[:, :, axes].reshape(words.shape).T,
                                         (2,) * words.shape[1])
                    for axes in permutations(range(coordinates))
                ]
                orbits = {tuple(sorted(set(orbit))) for orbit in zip(*transformed)}
                basis = np.zeros((len(words), len(orbits)))
                for column, orbit in enumerate(sorted(orbits)):
                    basis[list(orbit), column] = len(orbit) ** -0.5
                block = basis.T @ hamiltonian @ basis
                np.testing.assert_allclose(hamiltonian @ basis, basis @ block, atol=1e-12)
                levels = np.linalg.eigvalsh(block)
                self.assertAlmostEqual(levels[0], np.linalg.eigvalsh(hamiltonian)[0])
                costs = [4 * sin(pi * (j + 0.5) / (2 * length + 1)) for j in range(length)]
                self.assertLess(np.min(np.abs(levels - levels[0] - sum(costs))), 1e-12)
                self.assertAlmostEqual(levels[1] - levels[0], sum(costs) if pinned else costs[0])
