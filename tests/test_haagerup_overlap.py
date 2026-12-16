"""Exact calibration of the four-point label test in H3."""
import unittest
from fractions import Fraction as Q

from scripts import haagerup_overlap as h


class HaagerupOverlap(unittest.TestCase):
    def test_coherence(self):
        self.assertEqual(h.check_pentagons(), 46494)
        self.assertEqual(h.check_crossings(), 4275)

    def test_alpha_action_and_unit(self):
        for i in h.B:
            out = i if i == 0 else 3+(i+1) % 3
            self.assertEqual(h.crossing(1, h.fusion(i, 1)[0], i, out), h.ONE)
            self.assertEqual(h.crossing(0, i, i, i), h.ONE)
        self.assertEqual(h.S*h.S, h.scalar(13))
        self.assertEqual(h.T*h.T*h.D*h.D, h.S)
        self.assertEqual(h.U*h.U, h.D)

    def test_cup_overlaps(self):
        c, a = h.overlap(0), h.overlap(1)
        self.assertEqual(c*c, (10676-2960*h.S)/9)
        self.assertEqual(a*a, (2596-720*h.S)/9)
        # Exact separation from the midpoint threshold, using rational bounds.
        lo, hi = Q(3605551, 10**6), Q(3605552, 10**6)
        self.assertLess(lo*lo, 13)
        self.assertGreater(hi*hi, 13)
        self.assertGreater((10676-2960*hi)/9, Q(1, 5))
        self.assertLess((2596-720*lo)/9, Q(1, 5))


if __name__ == "__main__":
    unittest.main()
