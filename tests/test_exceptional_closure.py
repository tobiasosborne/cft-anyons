"""T26 diagnostics from the H3 forgetful columns and T22 weight formulae.

The first check uses only fusion counts, with a separate sum over cut heights.
The grade-one comparison takes the two vacuum current counts as input.
"""
from fractions import Fraction
import unittest

from scripts.exceptional_sectors import sectors
from tests.test_half_e8 import COLS, E, ONE, X, add, mul, power

CLOSED = {label: image for label, image in COLS if image[ONE]}


class ClosedPaths(unittest.TestCase):
    def test_unit_multiplicities(self):
        self.assertEqual(set(CLOSED), {(0, "1"), (10, "1"), (6, "t"), (12, "t")})
        self.assertTrue(all(image[ONE] == 1 for image in CLOSED.values()))

    def test_sum_over_cut_heights(self):
        # Both separate basis objects and long words in the running site.
        words = list(E) + [power(add(E[ONE], E[X]), n) for n in range(1, 17)]
        for word in words:
            heights = sum(mul(a, word)[i] for i, a in enumerate(E))
            annuli = sum(image[ONE] * sum(x*y for x, y in zip(image, word))
                         for _, image in COLS)
            self.assertEqual(heights, annuli)

    def test_energy_and_momentum(self):
        weights = {s.label: s.weights for s in sectors()}
        low = {}
        for j, e in CLOSED:
            h, k = weights[str(j), "tau" if e == "t" else "1"]
            self.assertEqual((h-k) % 1, 0)
            if 0 < h+k <= 1:
                low[h+k] = low.get(h+k, 0) + (j+1) * (7 if e == "t" else 1)
        self.assertEqual(low, {Fraction(4, 5): 49, 1: 11})
        self.assertEqual(3 + 14 + low[1], 28)


if __name__ == "__main__":
    unittest.main()
