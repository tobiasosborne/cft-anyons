"""Finite checks for the original-site 3^Z4 trial, PR22–PR31.

Only exact identities are tested. The energy and limiting estimates are
analytic arguments in research/reconstruction/.
"""

import unittest
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


def times(x, y):
    """Multiply pairs representing a + b sqrt(5)."""
    a, b = x
    c, d = y
    return a*c + 5*b*d, a*d + b*c


def dot(x, y):
    terms = [times(a, b) for a, b in zip(x, y, strict=True)]
    return tuple(map(sum, zip(*terms)))


def apply(matrix, counts):
    return [dot(row, [(n, 0) for n in counts]) for row in matrix]


def modular_data():
    """40 S, Grossman–Izumi 1501.07679, Theorem 3.8 and Example 4.3.

    Order: 1, k, pi, k pi, phi (+,-), k phi (+,-), six sigma,
    then the twelve labels in the order of the matrix on page 30.
    """
    s = [[(0, 0)] * 26 for _ in range(26)]

    def put(i, j, a, b=0):
        s[i][j] = s[j][i] = (a, b)

    sigma = [(0, 1), (2, 1)] + [(1, j) for j in range(4)]
    for i in range(8):
        shift = i % 2 if i < 4 else (i-4)//2
        for j in range(i, 8):
            if i < 4:
                put(i, j, 5, (-2 if i//2 == j//2 else 2) if j < 4 else 0)
            else:
                put(i, j, 5 + 10*(-1)**(i+j))
        for j, (g, t) in enumerate(sigma, 8):
            put(i, j, 10*(-1)**(shift*(g+t) + (i >= 4)*g))
        for j in range(14, 26):
            sign = (-1)**(shift*(j < 18 or j >= 22))
            if i < 4:
                put(i, j, 0, sign*(-1)**(i//2)*(2 if j < 18 else 4))
            elif j < 18:
                put(i, j, 10*sign*(-1)**(i + (j-14)//2))
    for i, (g, t) in enumerate(sigma, 8):
        for j, (h, u) in enumerate(sigma, 8):
            put(i, j, (20, 0, -20, 0)[(h*t + g*u) % 4])

    # Coefficients in units of 40 / sqrt(20), c_j = 2 cos(j pi / 5).
    coeff = {"+": (0, 4), "-": (0, -4), "1": (10, 2), "2": (10, -2),
             "3": (-10, 2), "4": (-10, -2)}
    corner = (
        "3214-+-++-+-", "2341-+-+-+-+", "1432-+-++-+-", "4123-+-+-+-+",
        "----33113311", "++++33112244", "----11331133", "++++11334422",
        "+-+-32142341", "-+-+32143214", "+-+-14324123", "-+-+14321432",
    )
    for i, row in enumerate(corner, 14):
        s[i][14:] = [coeff[entry] for entry in row]
    return s


class OrderFourTest(unittest.TestCase):
    def test_arrow_counts(self):
        """PR23.1. The winding count at infinite anisotropy."""
        for n in (6, 8, 10):
            counts = Counter()
            for word in product((1, -1), repeat=n):
                up_down = sum(word[i-1] == 1 and word[i] == -1 for i in range(n))
                q = n-2*up_down
                self.assertEqual(q, sum(word[i-1] == word[i] for i in range(n)))
                self.assertGreaterEqual(q, abs(sum(word)))
                counts[q] += 1
            self.assertEqual(counts, {q: 2*comb(n, q) for q in range(0, n+1, 2)})

    def test_arrow_seam(self):
        """PR24.1. Pure space winding disappears at seam angle pi/2."""
        n = 6
        q = Fraction(2)
        delta = q + 1/q

        def trace(bonds, twist):
            total = 0
            for initial in product((1, -1), repeat=n):
                states = {initial: 1}
                for i in bonds:
                    j = (i+1) % n
                    out = Counter()
                    for word, weight in states.items():
                        if word[i] == word[j]:
                            continue
                        out[word] += weight * q**word[i]
                        flip = list(word)
                        flip[i], flip[j] = word[j], word[i]
                        out[tuple(flip)] += weight * (twist if j == 0 else 1)
                    states = out
                total += states.get(initial, 0)
            return total

        pairs = (0, 2, 4)
        other = (1, 3, 5)
        for twist in (1, -1):
            self.assertEqual(trace(pairs, twist), delta**3)
            self.assertEqual(trace(other, twist), delta**3)
            self.assertEqual(trace(pairs + pairs, twist), delta**6)
            self.assertEqual(trace(pairs + other, twist), 2 + 2*twist)

    def test_strong_positive_bond(self):
        """PR25.1. Reduce the four squared-modulus columns in Q(sqrt(5))."""
        d = (2, 1)
        k = (Fraction(-1, 4), Fraction(1, 4))
        one = (1, 0)
        row = [one, d, one, d]
        columns = [row, [one, d, d, one], [(5, 0), one, one, one], [one, one, d, d]]
        common = (Fraction(5, 8), Fraction(1, 8))
        for c, column in enumerate(columns):
            diag = dot([one, k], [column[0], dot(row, column)])
            value = times(times(k, k), diag)
            expected = dot([one, (int(c == 0), 0)], [common, k])
            self.assertEqual(value, expected)
        self.assertEqual(dot([one, one], [one, k]), (Fraction(3, 4), Fraction(1, 4)))

    def test_modular_matrix(self):
        """The rank-26 table is real, symmetric and involutive."""
        s = modular_data()
        self.assertEqual(s, list(map(list, zip(*s))))
        for i, row in enumerate(s):
            for j, col in enumerate(s):
                self.assertEqual(dot(row, col), (1600*int(i == j), 0))

    def test_cellular_table(self):
        """PR28. Recover both exterior-colour vectors and the leading counts."""
        s = modular_data()
        n = [1, 0, 1, 0, 1, 1, 0, 0, 2] + [0]*17
        w = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1] + [0]*15
        for v in (n, w):
            self.assertEqual(apply(s, v), [(40*x, 0) for x in v])
        self.assertEqual(sum(a*b for a, b in zip(n, w)), 5)
        m = [a+b for a, b in zip(n, w)]
        self.assertEqual((sum(m), m.count(0)), (12, 19))
        self.assertEqual(sum(a*b for a, b in zip(n, m)), 13)
        # PR29 and PR31. One additional seam and the closed odd space.
        h = [1]*8 + [2, 2] + [0]*16
        even = [1, 0, 1, 0, 1, 1] + [0]*20
        self.assertEqual(apply(s, h), [(80*x, 0) for x in even])
        self.assertEqual(sum(a*b for a, b in zip(h, m)), 14)
        self.assertEqual(sum((a-b)*v for a, b, v in zip(n, even, m)), 6)

    def test_hidden_entries(self):
        """PR29.2. Check the last four exclusions and PR31.3's label."""
        s = modular_data()
        for row, col in ((14, 18), (14, 20), (25, 19), (23, 21)):
            a, b = [x+y for x, y in zip(s[row][0], s[row][col])]
            self.assertTrue((a <= 0 and b < 0) or (a < 0 and b >= 0 and a*a > 5*b*b))
        # Centralising sigma_0 means S[z,8] S[0,0] = S[z,0] S[0,8].
        self.assertEqual([i for i, row in enumerate(s)
                          if times(row[8], s[0][0]) == times(row[0], s[0][8])], [0])
