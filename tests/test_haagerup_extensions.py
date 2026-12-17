"""Independent arithmetic checks of the inputs and multiplicity counts of HJ29."""
from collections import Counter
from fractions import Fraction
import unittest

import numpy as np

from scripts import haagerup_extensions as ext
from scripts.haagerup_defects import WEIGHTS
from tests.test_haagerup_defects import central_s


class ExtensionData(unittest.TestCase):
    def test_vacuum_column_filter(self):
        self.assertEqual(list(ext.vacuum_candidates()), [
            (0, 0, 0), (1, 0, 0), (1, 0, 2), (1, 1, 1), (1, 2, 0)])
        # Field norm of 1-b+mu from both the integral coordinates and (4a).
        for b in range(4):
            for m in range(b, 4):
                x, y = 1 - b + 5*m, 3*m
                self.assertEqual(ext.multiply((x, y), (x+y, -y)),
                                 ((1-b)**2 + 13*m*(1+m-b), 0))

    def test_s_and_t_constraints(self):
        s = central_s()
        candidates = list(ext.modular_invariants())
        self.assertEqual(len(candidates), 28)
        self.assertEqual(len(set(candidates)), 28)
        for z in candidates:
            self.assertEqual(z[0][0], 1)
            self.assertGreaterEqual(min(map(min, z)), 0)
            for i, j in zip(*np.nonzero(z)):
                self.assertEqual((WEIGHTS[i] - WEIGHTS[j]) % 1, 0)
            np.testing.assert_allclose(s@z, z@s, atol=1e-14, rtol=0)

    def test_restrictions_and_identifications(self):
        self.assertEqual(len(set(ext.isometries())), 4)
        # Commuting with T would miss a simultaneous interchange of c1,c2.
        for x, y in ext.PLANE:
            support = ext.restriction((x, y))
            self.assertEqual({w % 1 for w, m in zip(WEIGHTS, support) if m},
                             {Fraction(x*y % 3, 3)})
        counts = Counter(ext.extension_matrices())
        self.assertEqual(Counter((family, n) for (family, _), n in counts.items()), {
            ("diagonal", 1): 1, ("intermediate", 2): 2, ("factorised", 1): 9})
        images = {matrix for _, matrix in counts}
        self.assertEqual((sum(counts.values()), len(images)), (14, 12))
        self.assertTrue(images < set(ext.modular_invariants()))
        self.assertEqual({row[0][1:4] for row in images}, set(ext.vacuum_candidates()))
        # Identify just the equal characters of a and c0, keeping every
        # other variable independent. This forgets the intermediate flip.
        self.assertEqual(len({ext.merge_equal_labels(z) for z in images}), 3)
        intermediate = {z[2][2:4] for family, z in counts if family == "intermediate"}
        self.assertEqual(intermediate, {(2, 0), (0, 2)})

    def test_modular_symmetry_alone_would_overcount(self):
        perm = (0, 1, 3, 2, *range(4, 12))
        swap = tuple(tuple(int(j == i) for j in ext.ALL) for i in perm)
        self.assertIn(swap, set(ext.modular_invariants()))
        self.assertNotIn(swap, {z for _, z in ext.extension_matrices()})


if __name__ == "__main__":
    unittest.main()
