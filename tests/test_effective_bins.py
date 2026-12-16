"""Finite diagnostics for the effective choices in L47."""

import itertools
import math
import unittest
from fractions import Fraction

import numpy as np


def moment(powers, length=Fraction(1)):
    """Unnormalised integral on an ordered simplex."""
    denominators = itertools.accumulate(power + 1 for power in powers)
    return length ** (len(powers) + sum(powers)) / math.prod(denominators)


class EffectiveBins(unittest.TestCase):
    def test_ordered_moments(self):
        # Sorting the cube and permuting monomials must give the box moment,
        # including repeated powers and repeated contributions to the sum.
        for powers in ((), (3,), (2, 0), (3, 0, 3), (0, 2, 1, 5)):
            a = Fraction(3, 11)
            box = math.prod(a ** (p + 1) / (p + 1) for p in powers)
            pieces = sum(moment(b, a) for b in itertools.permutations(powers))
            self.assertEqual(pieces, box)

    def test_split_with_repeated_colours(self):
        # Remove the common exponential. Splitting a fixed word according
        # to which points are in the first child introduces no factorial.
        a, b = Fraction(1, 17), Fraction(2, 17)
        rates = (1, 6, 11)
        for s in range(6):
            total = 0
            for word in itertools.product(rates, repeat=s):
                whole = math.prod(word) * moment((0,) * s, a + b)
                split = sum(
                    math.prod(word[:i]) * moment((0,) * i, a)
                    * math.prod(word[i:]) * moment((0,) * (s - i), b)
                    for i in range(s + 1)
                )
                self.assertEqual(whole, split)
                total += whole
            self.assertEqual(total, ((a + b) * sum(rates)) ** s / math.factorial(s))

    def test_cyclic_polar_with_both_signs(self):
        # Five points on an orbit with a three-dimensional internal space.
        # Equal residues may carry different energies.
        n = 5
        p = np.array([0, 1, -1, 4, -4, 6])
        r = np.exp(2j * np.pi * p / n)
        rng = np.random.default_rng(20261216)
        x = rng.normal(size=(n, 3, len(p))) + 1j * rng.normal(size=(n, 3, len(p)))
        y = sum(np.roll(x, j, axis=0) * r ** (-j) for j in range(n)) / n
        u, s, vh = np.linalg.svd(y.reshape(-1, len(p)), full_matrices=False)
        self.assertGreater(min(s), 0.01)
        t = u @ vh
        np.testing.assert_allclose(t.conj().T @ t, np.eye(len(p)), atol=1e-13)
        np.testing.assert_allclose(np.roll(t, 3, axis=0), t * r, atol=1e-13)
        self.assertGreater(np.linalg.norm(t * (r - r.conj())), 1.0)
        k = t @ np.diag([0, 1, 1, 4, 6, 8]) @ t.conj().T
        k += 100 * (np.eye(n * 3) - t @ t.conj().T)
        np.testing.assert_allclose(np.roll(k, (3, 3), axis=(0, 1)), k, atol=1e-11)
