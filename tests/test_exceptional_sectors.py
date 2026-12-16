"""Independent finite tests for the eighteen proposed T22–T24 targets."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import unittest

from scripts.exceptional_sectors import sectors


# Twice the free energy. Even h_14 + max(q_s) < 9, so this includes
# every magnetic monomial at or below any candidate discarded energy.
CUTOFF = 18


def merge(table, key, grade, multiplicity):
    if grade > CUTOFF:
        return
    old, count = table.get(key, (CUTOFF + 1, 0))
    if grade < old:
        table[key] = (grade, multiplicity)
    elif grade == old:
        table[key] = (grade, multiplicity + count)


@lru_cache(None)
def column_minima(charge):
    """Fill all Majorana creators of one pair, retaining minimum and count."""
    states = {(0, 0): (0, 1)}
    for r, sign, magnetic in product(range(1, CUTOFF, 2), (-1, 1), (-1, 0, 1)):
        for (c, m), (grade, count) in list(states.items()):
            merge(states, (c + sign, m + magnetic), grade + r, count)
    return {m: data for (c, m), data in states.items() if c == charge}


def magnetic_minima(weight):
    states = {0: (0, 1)}
    for charge in weight:
        out = {}
        for m, (grade, count) in states.items():
            for n, (cost, ways) in column_minima(charge).items():
                merge(out, m + n, grade + cost, count * ways)
        states = out
    return states


def determinant(weight):
    """Act by the 14 factors in right-to-left order on an exterior basis.

    Modes 0..13 are the positive magnetic creators, 14..27 the negative
    magnetic ones. Paired indices 2i and 2i+1 are bilinear duals in a column.
    """
    occupied = [2*i + int(x < 0) for i, x in enumerate(weight) if x]
    state = sum(1 << (14 + i) for i in occupied)
    coefficient = 1
    for i in reversed(range(14)):
        dual = 14 + (i ^ 1)
        bit = dual if state & (1 << dual) else i
        coefficient *= (-1) ** (state & ((1 << bit) - 1)).bit_count()
        state ^= 1 << bit
    return state, coefficient


class ExceptionalSectors(unittest.TestCase):
    def test_direct_minimum_and_unique_lines(self):
        for a in sectors()[::2]:
            q, _ = a.discarded
            minima = magnetic_minima(a.columns)
            attained = []
            for j in range(15):
                grade, count = minima.get(j, (CUTOFF + 1, 0))
                delta = F(grade, 2) - F(j*(j + 1), 30) - q
                self.assertGreaterEqual(delta, 0)
                if delta == 0:
                    self.assertEqual((grade, count), (j, 1))
                    attained.append(j)
            self.assertEqual(attained, sorted({a.spin, 14 - a.spin}))

    def test_determinant_fixed_points(self):
        signs = {}
        for a in sectors()[::2]:
            word, sign = determinant(a.columns)
            expected = sum({0: 3, 1: 1, -1: 2}[x] << (2*i)
                           for i, x in enumerate(a.columns))
            self.assertEqual(word, expected)
            signs[a.label[0]] = sign
        self.assertEqual(signs.pop("14-"), -1)
        self.assertEqual(set(signs.values()), {1})

    def test_parity_and_turn(self):
        self.assertEqual(len(sectors()), 18)
        self.assertEqual(len({a.label for a in sectors()}), 18)
        for a in sectors():
            q, r = a.discarded
            h, k = a.weights
            self.assertEqual(q + h, F(a.spin, 2))
            self.assertEqual(r + k, F(a.fundamental + a.spectator, 2))
            self.assertEqual((q + h - r - k) % 1, 0)
            self.assertEqual(a.spin_correction % 1, (h - k) % 1)
            other = F(2*(1 - a.fundamental), 5)
            self.assertNotEqual((2*(r + other)) % 1, 0)
        self.assertEqual(sectors()[2].spin_correction % 1, F(1, 15))


if __name__ == "__main__":
    unittest.main()
