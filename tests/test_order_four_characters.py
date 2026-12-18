"""Exact finite certificates for PR35–38. No spectrum searches."""

import unittest
from contextlib import redirect_stdout
from io import StringIO

from flint import fmpq as Q

from scripts.order_four_characters import coefficients, verify
from scripts.order_four_modular import TWISTS
from scripts.order_four_moments import check_indicators, traces
from scripts.order_four_quartic import verify_fourth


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
            self.assertEqual(sum(table[i][k] for i in (2, 4, 5, 8, 8) for k in (1, 2)), 0)


if __name__ == "__main__":
    unittest.main()
