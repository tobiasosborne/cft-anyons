"""Readout from one loop and time. The matrices in test_projection are synthetic."""
from itertools import combinations
import math
import unittest

import numpy as np

from scripts import haagerup_defects as hj
from tests.test_haagerup_defects import central_s


def responses():
    s = central_s()
    return s/s[0]


def closest(sets):
    return min(np.linalg.norm(x-y) for x, y in combinations(sets, 2))


class Readout(unittest.TestCase):
    def test_one_loop_with_time(self):
        h = np.array(hj.WEIGHTS, float)
        time_signal = np.sin(8*np.pi*h)/3
        self.assertEqual(len(set(time_signal.round(10))), 9)
        rows = responses()
        gap = 2/3*math.sin(math.pi/26)*math.cos(7*math.pi/26)
        self.assertGreater(gap, 1/20)
        for z in hj.ALL:
            q = rows[z] + time_signal
            if z in (2, 3):
                self.assertAlmostEqual(closest(q), gap, places=13)
                self.assertAlmostEqual(q[z], 2.)
                self.assertAlmostEqual(q[5-z], -1.)
            else:
                self.assertAlmostEqual(q[2], q[3])

    def test_minimal_simple_loop_sets_without_time(self):
        rows = responses()
        for k in range(1, 5):
            good = [indices for indices in combinations(hj.ALL, k)
                    if closest(rows[list(indices)].T) > 1e-10]
            if k < 4:
                self.assertFalse(good)
            else:
                self.assertEqual(good, [a + (d,) for a in combinations(range(2, 6), 3)
                                        for d in range(6, 12)])

    def test_projection(self):
        # Sprinkle extra eigenvalues at every midpoint. The comparison
        # only tests the twelve low columns. There is no global gap.
        rng = np.random.default_rng(22)
        low = 2*np.array(hj.WEIGHTS, float)
        v = responses()[2]
        q = v + np.sin(4*np.pi*low)/3
        targets = np.sort(q)
        high = (targets[1:] + targets[:-1])/2
        h = np.diag(np.r_[low, 20 + np.arange(len(high))])
        coupling = rng.normal(size=(len(q), len(high)))
        pert = np.zeros_like(h)
        pert[:12, 12:] = coupling
        pert[12:, :12] = coupling.T
        pert /= np.linalg.norm(pert)
        self.assertGreater(np.linalg.norm(h@pert - pert@h), 1)
        for eps in (1e-2, 1e-4, 1e-6):
            probe = np.diag(np.r_[v, high]) + eps*pert
            measured = probe + np.diag(np.sin(4*np.pi*np.diag(h))/3)
            vals, cols = np.linalg.eigh(measured)
            memberships = np.argmin(abs(vals[:, None]-q), axis=1)
            total = np.zeros_like(h)
            for i, value in enumerate(q):
                sub = cols[:, memberships == i]
                p = sub@sub.T
                total += p
                e = np.eye(len(h))[:, i]
                err = np.linalg.norm(e - p@e)
                self.assertLessEqual(err, 40*np.linalg.norm(measured@e - value*e) + 1e-14)
                self.assertAlmostEqual(p.trace(), round(p.trace()), places=11)
            np.testing.assert_allclose(total, np.eye(len(h)), atol=1e-13)
