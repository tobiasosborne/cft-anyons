"""Local and finite exact checks of the PR61–62 orientation construction."""

import unittest
from collections import Counter
from fractions import Fraction
from itertools import product

from scripts.haagerup_overlap import fusion


def haagerup_product(left, right):
    return Counter(c for a, b in product(left, right) for c in fusion(a, b))


def triality_neighbors(a, b):
    return [(x, y) for x, y in ((a+1, b), (a-1, b+1), (a, b-1))
            if min(x, y) >= 0 and x+y <= 6]


class OrientationTest(unittest.TestCase):
    def test_haagerup_types(self):
        """PR61.5. Check unequal mixed blocks and the shared trivalent output."""
        positive, negative = (1, 3), (2, 3)
        forward = haagerup_product(positive, negative)
        backward = haagerup_product(negative, positive)
        equal = haagerup_product(positive, positive)
        self.assertEqual(forward, {0: 2, 3: 1, 4: 3, 5: 1})
        self.assertEqual(backward, {0: 2, 3: 1, 4: 1, 5: 3})
        self.assertEqual(equal, {0: 1, 2: 1, 3: 1, 4: 2, 5: 2})
        self.assertEqual([(i, j) for i, j in product(positive, repeat=2)
                          if 4 in fusion(i, j)], [(1, 3), (3, 3)])

    def test_tilted_turn(self):
        """PR61 (6). Compare constant and linear terms in the actual two-spin bend."""
        signs = (-1, 1)
        half = Fraction(1, 2)
        for a, b in product(map(Fraction, (-2, 0, 3)), repeat=2):
            h = a-b
            for i, j, k, l in product(signs, repeat=4):
                # Kinetic term cancels, leaving the two rank-one columns.
                out_cup, in_cup = int(i == -j), int(k == -l)
                u, v = half*j, half*l
                linear = out_cup*in_cup*(a*u-a*a/2 + b*v-b*b/2 + (u-a)*(v-b))
                # The direct matrix entry is from (-i,k) to (j,-l).
                direct = int(-i == j and k == -l)*(-u*(-v)+h*(u-v)-h*h/2)
                self.assertEqual(linear, direct)

    def test_triality_six(self):
        """PR62.4. The fundamental graph and the three-step charge grading."""
        labels = {(a, b) for a, b in product(range(7), repeat=2) if a+b <= 6}
        seen = {(0, 0)}
        for _ in range(len(labels)):
            seen |= {p for x in seen for p in triality_neighbors(*x)}
        self.assertEqual(labels, seen)
        for a, b in labels:
            for c, d in triality_neighbors(a, b):
                self.assertEqual((c-d-a+b) % 3, 1)
        for color in ((1, 0), (0, 2)):
            self.assertEqual((color[0]-color[1]) % 3, 1)
            self.assertIn((0, 1), triality_neighbors(*color))

    def test_geometric_mixture(self):
        """PR62.1. Clear the Fourier denominator in Q[z]/(z^N-1)."""
        for n in (6, 8, 10):
            for u in (Fraction(0), Fraction(2, 7), Fraction(7, 8)):
                a = [Fraction()] * n
                for j in range(1, n):
                    a[0] += 2*u**(j-1)
                    a[j] -= u**(j-1)
                    a[-j] -= u**(j-1)
                for k, value in enumerate(a):
                    lhs = (1-u)*((1+u*u)*value - u*(a[k-1]+a[(k+1) % n]))
                    rhs = (1-u**n)*(1+u)*(2*(k == 0) - (k in (1, n-1)))
                    self.assertEqual(lhs, rhs)
