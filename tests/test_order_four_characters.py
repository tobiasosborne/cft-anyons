"""Exact finite certificates for the chiral four-arm candidate."""

import unittest
from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations, product

from flint import fmpq as Q, fmpz_mat

from scripts.order_four_characters import coefficients, verify
from scripts.order_four_modular import TWISTS
from scripts.order_four_moments import check_indicators, traces
from scripts.order_four_quartic import solve, verify_fourth
from scripts.order_four_weight_two import charge_pairs, vacuum_moments


class CharacterTest(unittest.TestCase):
    def test_exact_finite_certificate(self):
        with redirect_stdout(StringIO()):
            verify()

    def test_principal_parts(self):
        for x, y in ((0, 0), (1, 0), (2, 0), (0, 1)):
            data = coefficients(4, x, y)
            poles = {i: row[0] for i, row in enumerate(data) if TWISTS[i] < 7}
            expected = {0: 1, 11: 1, 14: x, 16: x, 23: y}
            self.assertEqual(poles, {i: expected.get(i, 0) for i in poles})
            self.assertEqual(data[0], [1, 4+2*x+10*y, 65+6*x+70*y, 460+14*x+310*y])
            self.assertEqual(data[1][1], 6-2*x-10*y)
            self.assertEqual(data[18][0], 5-2*x-2*y)
            self.assertEqual(data[25][0], 4-2*x-3*y)

    def test_extension_characters(self):
        for x in range(3):
            data = coefficients(6, x)
            total = [sum(data[i][n] for i in (0, 2, 4, 5, 8, 8)) for n in range(6)]
            self.assertEqual(total, [1, 248, 4124, 34752, 213126, 1057504])
            self.assertEqual([data[0][j]+data[2][j] for j in range(4)],
                             [1, 64, 1052, 8704])
            self.assertEqual([data[0][j]+data[1][j] for j in range(4)],
                             [1, 10, 123, 938])

    def test_insertion_constraints(self):
        check_indicators()
        values = traces()
        self.assertEqual(values[9], [1, 0, 0, 0, 0, 0])
        self.assertEqual([5*y for y in values[18]], [5, -3, 0, -1, 12, 12])
        self.assertEqual([5*y for y in values[19]], [1, 3, -1, 0, -12, -12])
        self.assertEqual([10*y for y in values[25]], [1, 1, -1, 1, -14, -14])
        self.assertEqual([sum(values[i][j] for i in (0, 2, 4, 5, 8, 8))
                          for j in range(6)], [60, 0, 0, 0, 0, 0])

    def test_fourth_moments(self):
        h, j = verify_fourth()
        self.assertEqual(h[9], [-28, -1, Q(1, 8)])
        self.assertEqual(h[22], [368, 0, -1])
        self.assertEqual(j[18], [34, 0, 0])
        for table in (h, j):
            for k in (1, 2):
                self.assertEqual(sum(table[i][k] for i in (2, 4, 5, 8, 8)), 0)

    def test_mixed_moments(self):
        fixed = {0: 32, 1: 544, 11: 0, 14: 0, 16: 0, 18: 34, 19: 2, 23: 0, 25: Q(41, 4)}
        mixed = solve(18, 8, 40, fixed, [12, 24])
        self.assertEqual(mixed[9], [Q(265, 4), -1, Q(1, 8)])
        self.assertEqual(mixed[20], [643, 0, Q(-1, 2)])
        self.assertEqual(mixed[2], [2442, 0, 1])
        self.assertEqual(list(vacuum_moments()), [(192, 1536), (290, 4922), (482, 10298)])
        self.assertEqual(charge_pairs(), [((0, 1, 1, 2, 3, 5), (0, 1, 2, 2, 4))])

    def test_lattice_coefficients(self):
        # L = {m in Z^8 : sum(m) = 0 mod 4}. Polynomial convolution
        # records the norm and residue, with no lattice point search.
        n = 6
        counts = {(0, 0): 1}
        for _ in range(8):
            step = {}
            for (norm, residue), count in counts.items():
                for j in range(-3, 4):
                    key = (norm+j*j, (residue+j) % 4)
                    if key[0] < 2*n:
                        step[key] = step.get(key, 0) + count
            counts = step
        series = [counts[2*i, 0] for i in range(n)]
        for _ in range(8):
            for j in range(1, n):
                for i in range(j, n):
                    series[i] += series[i-j]
        vac, _, pi = coefficients(n)[:3]
        self.assertEqual(series, [a+b for a, b in zip(vac, pi)])

    def test_forced_momenta(self):
        h = (1, -1)*4
        twice_j = (-3, -3, -1, -1, 1, 1, 3, 3)
        alpha, beta = (0, -1, 0, -1, 0, 0, 1, 1), (-1, -1, 0, 0, 1, 0, 1, 0)
        dot = lambda x, y: sum(i*j for i, j in zip(x, y, strict=True))
        possible = set()
        for sites in combinations(range(8), 4):
            for signs in product((-1, 1), repeat=4):
                v = [0]*8
                for i, a in zip(sites, signs):
                    v[i] = a
                if sum(v) % 4 == 0 and dot(v, h) == 2 and dot(v, twice_j) == 10:
                    possible.add(tuple(v))
        self.assertEqual(possible, {alpha, beta})
        gamma = [x-y for x, y in zip(alpha, beta)]
        self.assertEqual(dot(alpha, beta), 2)
        self.assertEqual(dot(gamma, gamma), 4)
        self.assertEqual(dot(gamma, [gamma[i ^ 1] for i in range(8)]), 0)
        self.assertEqual([2*(x+y) for x, y in zip(alpha, beta)],
                         [a+b for a, b in zip(h, twice_j)])

    def test_rank_four_form(self):
        gram = fmpz_mat([[2, -1, 1, 0], [-1, 2, 0, 1], [1, 0, 4, 2], [0, 1, 2, 4]])
        self.assertEqual(gram.det(), 25)
        self.assertEqual((5*gram.inv()).tolist()[2:],
                         [[-1, 0, 2, -1], [0, -1, -1, 2]])
        isotropic = [(a, b) for a, b in product(range(5), repeat=2)
                     if (a*a-a*b+b*b) % 5 == 0]
        self.assertEqual(isotropic, [(0, 0)])


if __name__ == "__main__":
    unittest.main()
