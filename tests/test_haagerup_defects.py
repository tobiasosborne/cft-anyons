"""Independent finite tests for HJ21, given the twelve chiral inputs."""
from fractions import Fraction as F
import math
import unittest

import numpy as np

from scripts import haagerup_defects as defects


def central_s():
    """Normalized S in the twist order, from (3.2) and the metric group of order 13."""
    r = math.sqrt(13)
    d = (3 + r)/2
    s = np.zeros((12, 12))
    s[:2, :2] = np.array([[1, d**2], [d**2, 1]])/(3*d*r)
    s[:2, 2:6] = 1/3
    s[:2, 6:] = np.array([[1], [-1]])/r
    s[2:, :2] = s[:2, 2:].T
    s[2:6, 2:6] = np.eye(4)[[0, 1, 3, 2]] - 1/3
    u = np.arange(1, 7)
    s[6:, 6:] = -2*np.cos(2*np.pi*np.outer(u, u)/13)/r
    return s


class Defects(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        labels = defects.ALL
        cls.m = np.array([[[defects.fusion(z, j, i) for i in labels]
                           for j in labels] for z in labels])

    def test_verlinde_in_chiral_order(self):
        s = central_s()
        twists = np.exp(2j*np.pi*np.array(defects.WEIGHTS, float))
        np.testing.assert_allclose(s@s, np.eye(12), atol=1e-14)
        np.testing.assert_allclose(np.linalg.matrix_power(s*twists, 3), np.eye(12), atol=1e-14)
        # Equivalent to Verlinde. The spectrum in the spatial channel
        # transforms to multiplication by a scalar in each time channel.
        for z in defects.ALL:
            np.testing.assert_allclose(s@self.m[z]@s, np.diag(s[z]/s[0]), atol=2e-14)

    def test_exact_fusion_and_label_ambiguity(self):
        np.testing.assert_array_equal(self.m[0], np.eye(12))
        np.testing.assert_array_equal(self.m[1, 1], np.ones(12))
        self.assertEqual(self.m.min(), 0)
        self.assertEqual(self.m.max(), 2)
        np.testing.assert_array_equal(np.einsum("ijk,klm->ijlm", self.m, self.m),
                                      np.einsum("ilk,kjm->ijlm", self.m, self.m))
        swap = [0, 1, 3, 2, *range(4, 12)]
        np.testing.assert_array_equal(self.m[np.ix_(swap, swap, swap)], self.m)
        np.testing.assert_array_equal(self.m.sum(axis=(1, 2)), [12, 121] + [132]*4 + [110]*6)

    def test_twist_and_turn_obstruction(self):
        h = defects.WEIGHTS
        for i in range(1, 7):
            self.assertEqual(h[5+i] % 1, F(6*i*i, 13) % 1)
        self.assertEqual(defects.phases(0), {0})
        full = {(a-b) % 1 for a in h for b in h}
        self.assertEqual(len(full), 27)
        self.assertEqual(math.lcm(*(x.denominator for x in full)), 39)
        for z in range(1, 12):
            self.assertEqual(defects.phases(z), full)

    def test_quantum_weighted_mean_of_turns(self):
        s = central_s()
        d = s[0]/s[0, 0]
        theta = np.exp(2j*np.pi*np.array(defects.WEIGHTS, float))
        for z in defects.ALL:
            prob = self.m[z]*d[None, :]/(d[:, None]*d[z])
            np.testing.assert_allclose(prob.sum(axis=1), 1, atol=1e-14)
            np.testing.assert_allclose((prob@theta)/theta, theta[z]/d[z]*s[z]/s[0], atol=1e-14)

    def test_ground_spaces(self):
        self.assertEqual(sum(r*r for r in defects.TOPS), 36625)
        self.assertEqual([defects.ground(z)[:2] for z in defects.ALL], [
            (0, 1), (F(2, 3), 18), (F(2, 3), 9), (F(2, 3), 9),
            (F(1, 3), 6), (F(2, 3), 63), (F(6, 13), 14), (F(2, 3), 9),
            (F(2, 3), 9), (F(5, 13), 10), (F(7, 13), 26), (F(8, 13), 28)])
        self.assertEqual(defects.ground(1)[2], [("c1", "c1", 2)])
        self.assertEqual(defects.ground(5)[2], [("0", "c2", 1), ("c1", "c1", 1), ("c2", "0", 1)])
