"""Finite algebra checks for HJ4--5. No archive or external code required."""
from fractions import Fraction as Q
import unittest

from scripts import haagerup_tops as tops


class HaagerupTops(unittest.TestCase):
    def test_horizontal_peak(self):
        for node in (6, 7):
            size, peak, lines = tops.extremal(node)
            self.assertEqual((size, peak), (81, 6))
            self.assertEqual(lines, [tuple(int(i in (0, node)) for i in range(8))])

    def test_orthogonalised_diagonals(self):
        shared = (Q(1, 10), 0, Q(-2, 225), Q(-4, 27))
        self.assertEqual(tops.adapted(tops.RAW[0]), shared+(Q(-1, 30),))
        self.assertEqual(tops.adapted(tops.RAW[1]), shared+(Q(1, 45),))

    def test_charged_biweights(self):
        plus, minus = map(tops.top_values, tops.RAW)
        for sign, values in ((1, plus), (-1, minus)):
            self.assertEqual(values['h2'], (Q(14, 171), -sign*Q(2, 171)))
            self.assertEqual(values['h1'], (Q(101, 855), sign*Q(2, 171)))
            self.assertEqual(tuple(a+b for a, b in zip(values['h1'], values['h2'])),
                             (Q(1, 5), 0))
        self.assertEqual(tuple(a-b for a, b in zip(plus['x'], minus['x'])),
                         (Q(1, 9), Q(1, 9)))

    def test_independent_complement_formula(self):
        # f2 = (80/171)e + ((sqrt(13)-13)/114)x_C
        for i, (a, b) in enumerate(tops.X):
            self.assertEqual(tops.F2[i],
                             ((Q(80, 171) if i == 0 else 0)+Q(13, 114)*(b-a),
                              Q(1, 114)*(a-13*b)))

    def test_top_dimensions(self):
        # Dimensions computed from the horizontal types in case II, Table 2.
        a = [3, 3, 5, 7, 4, 4, 8, 8, 12, 3, 9, 15]
        rows = [[1], [3, 3, 5, 5, 4, 8, 8, 12, 9, 15, 8], a, a, [3],
                [1, 5, 4, 8, 9], [3, 4], [1, 3, 5, 4, 8, 12, 9],
                [1, 1, 3, 5, 5, 7, 4, 4, 8, 8, 12, 12, 9, 9, 15, 16],
                [1, 4], [5, 8], [3, 8, 3]]
        self.assertEqual(list(map(sum, rows)), [1, 80, 81, 81, 3, 27, 7, 42, 119, 5, 13, 14])
        self.assertEqual(sum(sum(row)**2 for row in rows), 36625)


if __name__ == "__main__":
    unittest.main()
