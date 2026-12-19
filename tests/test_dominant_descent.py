"""Small exact checks of the finite cover and tensorator in PR55."""

from fractions import Fraction
from itertools import permutations, product
import unittest


def compose(left, right):
    return tuple(left[i] for i in right)


def parity(word):
    return sum(a > b for i, a in enumerate(word) for b in word[i+1:]) % 2


class FiniteCoverTests(unittest.TestCase):
    def test_noncommuting_base_and_nonconstant_lifts(self):
        # Use S3, additive phases modulo 1, and its inflated sign cocycle.
        # Multiply by a coboundary so the input is not already μ_6 valued.
        group = list(permutations(range(3)))
        size = len(group)
        index = {x: j for j, x in enumerate(group)}

        def gauge(g, h):
            return Fraction(index[g] * index[h]**2, 17)

        def delta(f, g, h, k):
            return (f(h, k) - f(compose(g, h), k) + f(g, compose(h, k)) - f(g, h)) % 1

        def omega(g, h, k):
            sign = Fraction(parity(g) * parity(h) * parity(k), 2)
            return (sign + delta(gauge, g, h, k)) % 1

        root = {(g, h): (sum(omega(x, g, h) for x in group) % 1) / size
                for g, h in product(group, repeat=2)}
        t = {}
        for g, h in product(group, repeat=2):
            values = [size * ((omega(x, g, h) - delta(lambda a, b: root[a, b], x, g, h)) % 1)
                      for x in group]
            self.assertTrue(all(v.denominator == 1 for v in values))
            t[g, h] = tuple(map(int, values))

        def multiply(left, right):
            g, a = left
            h, b = right
            # Canonical representative in B/A, zero at the identity.
            lifted = [a[j] + b[index[compose(x, g)]] + t[g, h][j]
                      for j, x in enumerate(group)]
            return compose(g, h), tuple((v - lifted[0]) % size for v in lifted)

        def beta(left, right):
            # Evaluate the constant cochain in PR55.1 at x=1.
            g, _ = left
            h, b = right
            return (root[g, h] + Fraction(b[index[g]], size)) % 1

        # Probe lifts over every triple without enumerating the extension.
        lifts = [(g, tuple(((index[g]+1)*j*j + j) % size for j in range(size)))
                 for g in group]
        for a, b, c in product(lifts, repeat=3):
            ab, bc = multiply(a, b), multiply(b, c)
            self.assertEqual(multiply(ab, c), multiply(a, bc))
            self.assertEqual((beta(b, c) - beta(ab, c) + beta(a, bc) - beta(a, b)) % 1,
                             omega(a[0], b[0], c[0]))

    def test_cyclic_cover_tensorator_direction(self):
        # Use order three so a tensorator and its inverse are distinguishable.
        for n in (2, 3):
            def tensorator(a, b):
                return -(a % n) * (b // n)

            for a, b, c in product(range(n*n), repeat=3):
                assoc = (a % n) * (((b % n) + (c % n)) // n)
                left = tensorator(a, b) + tensorator((a+b) % (n*n), c)
                right = assoc + tensorator(b, c) + tensorator(a, (b+c) % (n*n))
                self.assertEqual((left-right) % n, 0)
