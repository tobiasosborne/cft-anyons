"""Small checks of the exterior bra, bounded transforms and algebraic mode recursion."""
from fractions import Fraction
from functools import lru_cache
import math
import unittest

import numpy as np


@lru_cache(None)
def virasoro_top(word, h, c):
    """Top matrix element of the ordered stress modes on a highest weight h."""
    if sum(word) or (word and (word[0] < 0 or word[-1] > 0)):
        return 0
    for j, (m, n) in enumerate(zip(word, word[1:])):
        if (m > 0 >= n) or (m == 0 > n):
            left, right = word[:j], word[j+2:]
            result = virasoro_top(left+(n, m)+right, h, c)
            result += (m-n)*virasoro_top(left+(m+n,)+right, h, c)
            if m+n == 0:
                result += c*Fraction(m**3-m, 12)*virasoro_top(left+right, h, c)
            return result
    return h**len(word)


def flag_code(n, sector):
    """Two flag types, with distinct cyclic phases. Rows are indexed by (type, position)."""
    matrix = np.zeros((2, n), dtype=complex)
    matrix[sector] = np.exp(2j*np.pi*sector*np.arange(n)/n)/np.sqrt(n)
    return matrix


class NetSearch(unittest.TestCase):
    def test_external_flag_bra(self):
        # At one site the flag is either outside, or present with type 0 or 1.
        # Compress a general local contraction to the one-flag sector.
        rng = np.random.default_rng(16)
        n, d = 5, 3
        u = np.linalg.qr(rng.normal(size=(3*d, 3*d))
                         + 1j*rng.normal(size=(3*d, 3*d)))[0]
        a = u[:d, :d]
        for x in range(2):
            ket = flag_code(n, x)
            test = ket.copy()
            test[:, 0] = 0
            test *= n/(n-1)
            self.assertAlmostEqual(np.vdot(test, ket), 1)
            self.assertAlmostEqual(np.linalg.norm(test)**2, n/(n-1))
            internal = u[(x+1)*d:(x+2)*d, (x+1)*d:(x+2)*d]
            for v, desired in ((test, a), (ket, ((n-1)*a+internal)/n)):
                compressed = np.vdot(v[:, 1:], ket[:, 1:])*a
                compressed += np.conj(v[x, 0])*ket[x, 0]*internal
                np.testing.assert_allclose(compressed, desired, atol=1e-14)
            self.assertGreater(np.linalg.norm(internal-a), 0.1)

    def test_sector_detector_leaks(self):
        for n in (4, 8, 24):
            for x in range(2):
                psi = flag_code(n, x)
                hit = np.zeros_like(psi)
                hit[0, :n//2] = psi[0, :n//2]
                coefficient = np.vdot(psi, hit)
                self.assertAlmostEqual(coefficient, (1-x)/2)
                self.assertAlmostEqual(np.linalg.norm(hit-coefficient*psi), (1-x)/2)

    def test_real_residual_controls_resolvent_column(self):
        # Retaining only a principal block can hide a nonzero boundary residual.
        n = 20
        a = np.diag(np.arange(n, dtype=float))
        a += np.diag(np.ones(n-1), 1) + np.diag(np.ones(n-1), -1)
        rhs = np.eye(n)[:, 0]
        full = a + 1j*np.eye(n)
        exact = np.linalg.solve(full, rhs)
        for k in (1, 3, 5, 10):
            trial = np.zeros(n, dtype=complex)
            trial[:k] = np.linalg.solve(full[:k, :k], rhs[:k])
            residual = full @ trial-rhs
            self.assertLess(np.linalg.norm(residual[:k]), 1e-14)
            self.assertGreater(abs(residual[k]), 1e-9)
            self.assertLessEqual(np.linalg.norm(exact-trial), np.linalg.norm(residual)+1e-14)

    def test_stress_norm_polynomial(self):
        h, c = Fraction(15, 13), Fraction(8)
        knots = range(2, 6)
        for p in (6, 9, 17, 93):
            predicted = sum(virasoro_top((j, -j), h, c) *
                            math.prod(Fraction(p-k, j-k) for k in knots if k != j)
                            for j in knots)
            self.assertEqual(predicted, 2*p*h+c*Fraction(p**3-p, 12))

    def test_null_descendants_are_detected_exactly(self):
        h, c = Fraction(1, 2), Fraction(1, 2)
        self.assertEqual(virasoro_top((1, -1), 0, c), 0)
        # Basis L_-2, L_-1^2 in the Ising h=1/2 module.
        words = ((-2,), (-1, -1))
        gram = [[virasoro_top(tuple(-i for i in reversed(left))+right, h, c)
                 for right in words] for left in words]
        self.assertEqual(gram, [[Fraction(9, 4), 3], [3, 4]])
        self.assertTrue(all(4*row[0] == 3*row[1] for row in gram))


if __name__ == "__main__":
    unittest.main()
