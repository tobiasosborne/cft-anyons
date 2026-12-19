"""PR79 finite determinant checks in the HJ20 coefficient ring."""

import unittest
from functools import reduce
from itertools import permutations

from scripts import haagerup_lift as lift
from scripts import haagerup_overlap as hg


def determinant(matrix):
    ans = lift.ZERO
    for perm in permutations(range(len(matrix))):
        inv = sum(perm[j] > perm[i] for i in range(len(perm)) for j in range(i))
        term = reduce(lift.multiply, (matrix[i][j] for i, j in enumerate(perm)), lift.ONE)
        ans = lift.add(ans, lift.scale((-1)**inv, term))
    return ans


class TwistDeterminantTest(unittest.TestCase):
    def test_exact_row_products(self):
        rows = [determinant([[row[(i+j) % 3] for j in range(3)] for i in range(3)])
                for row in lift.TABLE]
        self.assertEqual(rows[0], lift.power(10))
        self.assertEqual(lift.multiply(rows[1], rows[2]), lift.power(7))

    def test_direct_and_bent_products(self):
        """Apply the dual crossing formula at central ends in matched bases."""
        for strand in hg.ALL:
            products = []
            for totals in (hg.G, hg.R):
                value = lift.ONE
                for t in totals:
                    left = [i for i in hg.B if t in hg.fusion(i, strand)]
                    right = [j for j in hg.B if t in hg.fusion(strand, j)]
                    new = [[lift.crossing(strand, t, i, j) for j in right] for i in left]
                    old = [[(hg.crossing(strand, t, i, j),) + lift.ZERO[1:]
                            for j in right] for i in left]
                    ratio = lift.multiply(determinant(new), lift.adjoint(determinant(old)))
                    value = lift.multiply(value, lift.multiply(ratio, ratio))
                products.append(value)
            expected = (1, 8) if strand in hg.R else (0, 0)
            self.assertEqual(products, [lift.power(p) for p in expected])

    def test_thirteenth_power(self):
        # Multiplication by one copy of alpha + rho, counting invertible and
        # noninvertible summands, with repetitions, modulo 13.
        a, b = 1, 0
        for n in range(1, 27):
            a, b = (a+b) % 13, (a+4*b) % 13
            self.assertEqual(b == 0, n % 13 == 0)
