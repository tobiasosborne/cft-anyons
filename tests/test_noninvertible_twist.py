"""Small exact checks for the line transport in PR73, independent of the limits."""

import unittest
from collections import Counter
from itertools import product

from scripts import haagerup_overlap as hg


class TwistTest(unittest.TestCase):
    def test_s3_bend_and_component(self):
        """PR73.1/3. Record phases by their exponents modulo three."""
        # Both endpoints of the list are central crossings. Vary the middle.
        length = 8
        words = [w for w in product((-1, 1), repeat=length) if sum(w) == 0]
        for interior in ((0,)*6, (1, 2, 0, 1, 2, 0), (1, 1, 2, 2, 1, 1)):
            phases = (1,) + interior + (0,)
            entries = {}
            for a, b in product((-1, 1), repeat=2):
                for w in words:
                    # X is the two-element conjugacy class; cap with its dual.
                    if a == b:
                        entries[a, b, w] = (a*sum(k*x for k, x in zip(phases, w))) % 3
            # The input spin vector has unit amplitude on every half-filled word.
            self.assertEqual(len(entries), 2*len(words))
            projected = Counter()
            for (a, b, w), power in entries.items():
                self.assertEqual(power, entries[-a, -b, tuple(-x for x in w)])
                # A1 first-to-last bend acts by g^(-a) on the first spin.
                moved = (power-a*w[0]) % 3
                new = phases[1:] + (0,)
                self.assertEqual(moved, a*sum(k*x for k, x in zip(new, w[1:]+w[:1])) % 3)
                projected[a, w] += 1
            # Projection onto (v_1+v_-1)/sqrt(2) in the last leg has no interference.
            self.assertEqual(set(projected.values()), {1})
            self.assertEqual(len(projected)//2, len(words))

    def test_three_particle_generation(self):
        """PR73.4. Check every nonzero fusion overlap and the block separation."""
        blocks = {}
        for total in hg.ALL:
            left = [p for p in hg.fusion(3, 3) if total in hg.fusion(p, 3)]
            right = [p for p in hg.fusion(3, 3) if total in hg.fusion(3, p)]
            blocks[total] = (left, right)
            for p, q in product(left, right):
                self.assertTrue(hg.f(3, 3, 3, total, p, q))
        self.assertEqual([blocks[x][0] for x in hg.G], [[3], [4], [5]])
        self.assertEqual([len(blocks[x][0]) for x in hg.R], [4, 3, 3])
        a, b = [hg.f(3, 3, 3, total, 3, 3) for total in (4, 5)]
        self.assertEqual((a, b), (hg.y, hg.z))
        self.assertNotEqual(a*a, b*b)
