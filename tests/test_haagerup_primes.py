"""Diagnostics for HJ3: prime screen on complements of the Haagerup affine pairs."""

from fractions import Fraction
from itertools import combinations_with_replacement
from math import pi, sin
import unittest

from scripts.haagerup_primes import (
    TARGETS, central, enumerate_products, h_spectrum, low_weights_fit, one_seven_possible, screen,
    val, val_su2,
)

SURVIVOR = (("vir", 4), ("vir", 12), ("vir", 13), ("vir", 14))


def d2_su2(k):
    n = k + 2
    return n / (2 * sin(pi / n) ** 2)


def d2_vir_smatrix(m):
    """1/S_00^2 for M(m, m+1) from the Kac-table S-matrix."""
    p, q = m, m + 1
    return p * q / (8 * sin(pi * p / q) ** 2 * sin(pi * q / p) ** 2)


class Dimensions(unittest.TestCase):
    def test_vir_is_half_su2_pair(self):
        for m in range(3, 20):
            self.assertAlmostEqual(d2_vir_smatrix(m) / (d2_su2(m - 2) * d2_su2(m - 1) / 2), 1)

    def test_known_valuations(self):
        self.assertEqual(val_su2(3, 1), 0)              # D^2 = 2
        self.assertEqual(val_su2(13, 11), Fraction(5, 6))  # n = 13 prime
        self.assertEqual(val_su2(13, 24), 1)            # n = 26, unit cyclotomic factor
        self.assertEqual(val(2, ("vir", 3)), 2)          # Ising D^2 = 4
        self.assertEqual(val_su2(3, 3) + val_su2(3, 13), 1)

    def test_target_charges(self):
        for (k1, k2), c in TARGETS.items():
            self.assertEqual(central("su2", k1) + central("su2", k2) + c, 8)


class Enumeration(unittest.TestCase):
    def test_brute_force_agrees_up_to_five_factors(self):
        for c in TARGETS.values():
            found = {p for p in enumerate_products(c) if len(p) <= 5}
            brute = set()
            for r in range(1, 6):
                for ms in combinations_with_replacement(range(3, 31), r - 1):
                    rest = c - sum(central("vir", m) for m in ms)
                    # solve 1 - 6/(m(m+1)) = rest for the last factor
                    if not 0 < 1 - rest <= Fraction(1, 2):
                        continue
                    t = 6 / (1 - rest)
                    if t.denominator != 1:
                        continue
                    t = int(t)
                    m = int((t ** 0.5)) - 1
                    while m * (m + 1) < t:
                        m += 1
                    if m * (m + 1) == t and m >= 3:
                        brute.add(tuple(sorted(("vir", x) for x in ms + (m,))))
            self.assertTrue(brute <= found)
            self.assertTrue({p for p in found if all(x <= 30 for _, x in p[:-1])} <= brute)

    def test_single_minimal_model_survivor(self):
        survivors = [(pair, p) for pair, c in TARGETS.items()
                     for p in enumerate_products(c) if screen(pair, p)[1]]
        self.assertEqual(survivors, [((3, 13), SURVIVOR)])
        self.assertEqual(screen((3, 13), SURVIVOR)[0], {3: 3, 13: Fraction(5, 3)})

    def test_low_weights_exclude_even_the_prime_survivor(self):
        for pair, total in TARGETS.items():
            candidates = enumerate_products(total, ("vir", "su2"))
            self.assertEqual(len(candidates), {(1, 39): 3, (3, 13): 28}[pair])
            through = [p for p in candidates if screen(pair, p)[1]]
            self.assertEqual(through, [SURVIVOR] if pair == (3, 13) else [])
            self.assertFalse(any(low_weights_fit(p) for p in candidates))

    def test_counts(self):
        self.assertEqual(len(enumerate_products(TARGETS[3, 13])), 11)
        self.assertEqual(len(enumerate_products(TARGETS[1, 39])), 3)
        self.assertEqual(enumerate_products(TARGETS[1, 39], ("su2",)), [])
        self.assertEqual(len(enumerate_products(TARGETS[3, 13], ("su2",))), 2)


class OneSeven(unittest.TestCase):
    def test_survivor_has_the_weight(self):
        self.assertIn(Fraction(4, 5), h_spectrum(SURVIVOR, cap=1))
        self.assertEqual(one_seven_possible((3, 13), SURVIVOR),
                         [Fraction(4, 15), Fraction(4, 5)])


if __name__ == "__main__":
    unittest.main()
