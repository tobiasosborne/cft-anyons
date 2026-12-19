"""Exact finite checks for PR45–46 and PR53. The stability estimates are analytic."""

import unittest
from fractions import Fraction

from scripts import four_arms as graph
from scripts.order_four_modular import LABELS, apply, dot, modular_data, times


def determinant(rows):
    """Cofactor expansion in Z[sqrt(5)] for the small support minor."""
    if not rows:
        return (1, 0)
    signs = [times(((-1)**j, 0), x) for j, x in enumerate(rows[0])]
    minors = [determinant([r[:j] + r[j+1:] for r in rows[1:]])
              for j in range(len(rows[0]))]
    return dot(signs, minors)


class FieldSelectionTest(unittest.TestCase):
    def setUp(self):
        self.s = modular_data()  # 40 S
        self.n = [1, 0, 1, 0, 1, 1, 0, 0, 2] + [0]*17
        self.w = [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1] + [0]*15

    def test_support_minor(self):
        """PR45.2. The two missing rank-one coordinates determine the rest."""
        rows = ("k", "nu+0", "sigma11", "sigma2", "sigma12")
        pivots = ("1", "pi", "phi+", "sigma0", "sigma10")
        free = ("phi-", "k.phi+")
        support = {label for label, n, w in zip(LABELS, self.n, self.w) if n+w}
        self.assertEqual(support, set(pivots + free))
        self.assertTrue(support.isdisjoint(rows))
        minor = [[self.s[LABELS.index(i)][LABELS.index(j)] for j in pivots]
                 for i in rows]
        self.assertEqual(determinant(minor), (0, 160000))
        for column, expected in ((self.n, [1, 0]), (self.w, [0, 1])):
            self.assertEqual([column[LABELS.index(j)] for j in free], expected)
            self.assertEqual(apply(self.s, column), [(40*x, 0) for x in column])

    def test_closed_counts(self):
        """PR46.5. Read the odd multiplicities from the order-two row."""
        even_or_odd = zip(self.s[LABELS.index("1")], self.s[LABELS.index("k")])
        odd = [a == (-b[0], -b[1]) for a, b in even_or_odd]
        both = [a+b for a, b in zip(self.n, self.w)]
        for column, count, share in ((self.n, 8, Fraction(1, 2)),
                                     (self.w, 5, Fraction(2, 5)),
                                     (both, 13, Fraction(6, 13))):
            terms = [a*b for a, b in zip(self.n, column)]
            self.assertEqual(sum(terms), count)
            self.assertEqual(Fraction(sum(x for x, bit in zip(terms, odd) if bit), count),
                             share)


class CompressedBondTest(unittest.TestCase):
    def test_positive_compressed_bond(self):
        """PR53.4. Compute the rho update directly with three fine cups."""
        g = graph
        self.assertEqual(8*g.D*g.K*g.K, g.D-1)

        def project(vector):
            for j in (1, 3):
                removed = g.act(lambda p: g.cup(p, j), vector)
                for key, x in removed.items():
                    vector[key] = vector.get(key, g.Scalar()) - x
            return {p: x for p, x in vector.items() if x}

        # Each rho step has a distinguished fine path with positive coefficient.
        # Use the central odd vertex whenever both endpoints are inner.
        basis = {}
        for start in g.EVEN:
            for path in g.paths(start, 4):
                if all(path[j] < 4 or path[j+2] < 4 or path[j+1] == g.CENTRE
                       for j in (0, 2)):
                    vector = project({path: g.ONE})
                    if vector:
                        basis[path[::2]] = (path, vector)
        self.assertEqual(len(basis), 4 + 4*5**2)
        columns = {}
        for source, (_, vector) in basis.items():
            output = project(g.act(lambda p: g.cup(p, 2), vector))
            column = {}
            for target, (p, state) in basis.items():
                if p in output:
                    # In this metric the chosen coefficient is 1/d per returning step.
                    scale = g.D if p[0] == p[2] else g.ONE
                    scale *= g.D if p[2] == p[4] else g.ONE
                    self.assertEqual(state[p]*scale, g.ONE)
                    x = output[p]*scale
                    self.assertEqual((x.c, x.d), (0, 0))
                    # Exact sign of 2a+b+b sqrt(5).
                    u, v = 2*x.a+x.b, x.b
                    if v < 0:
                        self.assertTrue(u > 0 and u*u > 5*v*v)
                    else:
                        self.assertTrue(u > 0 or 5*v*v > u*u)
                    column[target] = x
            self.assertEqual(g.act(lambda key: basis[key][1], column), output)
            columns[source] = column

        for source, column in columns.items():
            x, y, z = source
            if y < 4:
                self.assertIn((x, y+4, z), column)
            if min(source) >= 4:
                self.assertTrue(all((x, new, z) in column for new in range(4, 8)))
            for perm in ((1, 2, 3, 0), (1, 0, 2, 3)):
                def relabel(triple):
                    return tuple(v - v % 4 + perm[v % 4] for v in triple)
                self.assertEqual(columns[relabel(source)],
                                 {relabel(key): value for key, value in column.items()})
