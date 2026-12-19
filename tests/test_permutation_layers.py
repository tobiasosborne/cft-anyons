"""Small exact checks for PR56–57. No scaling estimates are inferred."""

import unittest
from fractions import Fraction
from itertools import permutations, product
from math import prod


def power(matrix, exponent):
    size = len(matrix)
    out = [[int(i == j) for j in range(size)] for i in range(size)]
    for _ in range(exponent):
        out = [[sum(x*y for x, y in zip(row, col)) for col in zip(*matrix)]
               for row in out]
    return out


def trace(matrix):
    return sum(row[i] for i, row in enumerate(matrix))


def cycle_lengths(perm):
    remaining = set(range(len(perm)))
    while remaining:
        i = min(remaining)
        length = 0
        while i in remaining:
            remaining.remove(i)
            i = perm[i]
            length += 1
        yield length


class PermutationLayerTest(unittest.TestCase):
    def test_projected_turn(self):
        """PR56 (3). A signed symmetric period and an additional swap action."""
        factor = [[1, 3], [3, 2]]
        other = [[3, -1], [-1, 3]]
        for n in (2, 4):
            one, zero = power(factor, n), power(other, n)
            projected = 0
            identity = trace(zero)*trace(one)**3
            bound = 0
            for p in permutations(range(3)):
                odd = sum(p[j] > p[k] for j in range(3) for k in range(j+1, 3)) % 2
                # Compute the trace on the four-factor basis before grouping cycles.
                marked = sum(zero[d][d ^ odd]*prod(one[a[i]][a[p[i]]] for i in range(3))
                             for d in range(2) for a in product(range(2), repeat=3))
                cycles = prod(trace(power(factor, q*n)) for q in cycle_lengths(p))
                self.assertEqual(marked, sum(zero[d][d ^ odd] for d in range(2))*cycles)
                projected += marked
                if p != (0, 1, 2):
                    bound += trace(zero)*cycles
            self.assertLessEqual(abs(projected-identity), bound)
            self.assertEqual(projected % 6, 0)

    def test_fibonacci_embeddings(self):
        """PR56.2. Basis tags for a generating iterate in the three-layer example."""
        multiplicities = (1, 0)
        for _ in range(3):
            a, b = multiplicities
            multiplicities = (a+b, a+2*b)
        for labels in product(range(2), repeat=3):
            tags = tuple((x, i) for i, x in enumerate(labels))
            self.assertTrue(all(i < multiplicities[x] for x, i in tags))
            orbit = {tuple(tags[j] for j in p) for p in permutations(range(3))}
            self.assertEqual(len(orbit), 6)

    def test_blocked_density(self):
        """PR57.3. Check all weights against spin-bond and field positions."""
        n = 6
        length = 2*n
        # Coefficients in Q[z]/(z^length - 1), where z is the spin-phase variable.
        def phase(i):
            return tuple(int(k == i % length) for k in range(length))

        def mean(a, b):
            return tuple(Fraction(x+y, 2) for x, y in zip(a, b))

        # Accumulate (4) directly. Row i is the coefficient at spin i.
        edges = [[0]*length for _ in range(length)]
        flips = [[0]*length for _ in range(length)]
        for j in range(n):
            pos = 2*j
            for offset, weight in ((-1, Fraction(1, 2)), (0, 1), (1, Fraction(1, 2))):
                edges[(pos+offset) % length][pos] += weight
            for offset in (0, 1):
                flips[pos+offset][pos] += 1
        for i in range(length):
            edge = phase(i) if i % 2 == 0 else mean(phase(i-1), phase(i+1))
            self.assertEqual(tuple(edges[i]), edge)
            self.assertEqual(tuple(flips[i]), phase(i-i % 2))
            # Compare opposite parities after removing one step of spin phase.
            adjacent = flips[(i+1) % length]
            self.assertEqual(mean(flips[i], adjacent[1:] + adjacent[:1]),
                             mean(phase(i), phase(i-1)))
