"""Finite checks for the geometry and truncation in L38–L40.

No approximation to a type III algebra is used in these tests.
"""
from fractions import Fraction
from itertools import product
from math import comb, exp
import unittest

import numpy as np


def radii(points):
    p = sorted(points)
    return {x: min((x-p[j-1]) % 1, (p[(j+1) % len(p)]-x) % 1)/16
            for j, x in enumerate(p)}


def shift_matrix(local, n):
    words = list(product(range(local), repeat=n))
    index = {x: j for j, x in enumerate(words)}
    return np.eye(len(words))[:, [index[x[-1:]+x[:-1]] for x in words]]


class NetCuts(unittest.TestCase):
    def test_poisson_splitting_and_tail(self):
        for count in range(10):
            # Conditional on the old total, send each uniform point into
            # one of two children. This gives independent Poisson masses.
            for left in range(count+1):
                right = count-left
                for intensity in (0.25, 1., 3.):
                    def mass(lam, k):
                        from math import factorial
                        return exp(-lam)*lam**k/factorial(k)
                    self.assertAlmostEqual(mass(intensity, count)*comb(count, left)*.5**count,
                                           mass(intensity/2, left)*mass(intensity/2, right))
        terms = [2*(2*(32 << k)*exp(-2*(k+1)**2))**.5 for k in range(1, 24)]
        self.assertLess(sum(terms), .5)

    def test_local_windows_and_wrapped_radii(self):
        rng = np.random.default_rng(16)
        n = 32
        # A point per half-bin guarantees goodness, independently of jitter.
        old = sorted((j+rng.random())/(2*n) for j in range(2*n))
        young = sorted(rng.random(7*n))
        final = sorted(old+young)
        before, after = radii(old), radii(final)
        for group in range(8):
            used = set()
            for parent in range(group, n, 8):
                window = {(parent+j) % n for j in range(-3, 4)}
                self.assertFalse(window & used)
                used |= window
                inside = [x for x in final if int(x*n) in window]
                partial = radii(inside)
                for j, a in enumerate(old):
                    if int(a*n) != parent:
                        continue
                    self.assertLessEqual(after[a], before[a])
                    b = old[(j+1) % len(old)]
                    for x in final:
                        if (x-a) % 1 <= (b-a) % 1:
                            self.assertEqual(partial[x], after[x])
                            self.assertLess((x-a) % 1 + after[b], 1/8)

    def test_colour_origin_and_reference_crossing(self):
        for m in (8, 16, 128):
            # Exact relative positions, including a wrapped first cell.
            x0 = Fraction(197, 200)
            points = [(x0+Fraction(j, m)+Fraction((-1)**j, 24*m)) % 1 for j in range(m)]
            old = radii(points)
            u = Fraction(1, 32)
            new = radii([(x+u) % 1 for x in points])
            self.assertTrue(all(new[(x+u) % 1] == old[x] for x in points))

    def test_polar_correction_preserves_momentum_degeneracy(self):
        # The input contains a repeated rotation eigenvalue. Compress all
        # three bins to the same subspace, without picking eigenvectors of
        # the Gram matrix consistently inside that degenerate subspace.
        n = 3
        full, small = shift_matrix(3, n), shift_matrix(2, n)
        rng = np.random.default_rng(202612)
        basis = np.eye(3)[:, :2]
        q = np.kron(basis, np.kron(basis, basis))
        t = rng.normal(size=(27, 8))+1j*rng.normal(size=(27, 8))
        t = sum(np.linalg.matrix_power(full, j)@t@np.linalg.matrix_power(small, -j)
                for j in range(n))/n

        def polar(x):
            u, s, v = np.linalg.svd(x, full_matrices=False)
            self.assertGreater(min(s), 1e-8)
            return u@v

        t = polar(q+.03*t)
        finite = polar(q.T@t)
        np.testing.assert_allclose(small@finite, finite@small, atol=1e-12)
        np.testing.assert_allclose(finite.conj().T@finite, np.eye(8), atol=1e-12)
        self.assertLess(np.linalg.norm(q@finite-t, 2),
                        2*np.linalg.norm(t-q@q.T@t, 2))


if __name__ == "__main__":
    unittest.main()
