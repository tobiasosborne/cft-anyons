"""Exact finite checks for T27a and the five-cell H21 diagnostic.

Scale the amplitude of a closed height walk by the product of sqrt(d)
over its vertices. In the new coordinates each Pasquier cap imposes a
sum with coefficient one on a backtracking fibre. The cyclic shift
preserves the scale. All eliminations below have unit pivots.
"""
from collections import defaultdict
import unittest


NEIGHBOURS = ((1,), (0, 2), (1, 3), (2, 4), (3, 5, 7), (4, 6), (5,), (4,))


def even_walks(length):
    walks = [(j,) for j in (0, 2, 4, 6)]
    for _ in range(length - 1):
        walks = [w + (k,) for w in walks for k in NEIGHBOURS[w[-1]]]
    return [w for w in walks if w[0] in NEIGHBOURS[w[-1]]]


def fibres(walks, include_seam):
    rows = defaultdict(dict)
    for column, w in enumerate(walks):
        for i in range(0 if include_seam else 1, len(w)):
            if w[i-1] == w[(i+1) % len(w)]:
                rows[i, w[:i] + w[i+1:]][column] = 1
    return list(rows.values())


def reduce_exact(rows):
    basis = {}
    for equation in rows:
        row = dict(equation)
        while row:
            k = min(row)
            c = row[k]
            if k not in basis:
                if abs(c) != 1:
                    raise ArithmeticError("non-unit pivot in closed-height check")
                basis[k] = {j: c*v for j, v in row.items()}
                break
            for j, v in basis[k].items():
                row[j] = row.get(j, 0) - c*v
                if not row[j]:
                    del row[j]
    return basis


def null_vectors(basis, size):
    vectors = []
    for free in sorted(set(range(size)) - set(basis)):
        x = [int(j == free) for j in range(size)]
        for k in sorted(basis, reverse=True):
            x[k] = -sum(v*x[j] for j, v in basis[k].items() if j != k)
        vectors.append(x)
    return vectors


class ClosedCaps(unittest.TestCase):
    def test_exact_periodic_nullities(self):
        for n, (size, nullity) in zip((4, 6, 8, 10), ((21, 1), (73, 2), (269, 1), (1022, 4))):
            walks = even_walks(n)
            self.assertEqual(len(walks), size)
            rows = fibres(walks, True)
            basis = reduce_exact(rows)
            self.assertEqual(size - len(basis), nullity)
            for x in null_vectors(basis, size):
                self.assertTrue(all(sum(x[j] for j in row) == 0 for row in rows))

    def test_five_cell_shift_has_no_invariant_zero_vector(self):
        walks = even_walks(10)
        index = {w: j for j, w in enumerate(walks)}
        self.assertEqual(len(reduce_exact(fibres(walks, False))), 1011)
        rows = fibres(walks, True)
        self.assertEqual(len(rows), 2690)
        self.assertEqual(len(reduce_exact(rows)), 1018)
        # The average over the order-five shift kills each basis vector.
        # Over Q the only remaining factor of x^5 - 1 is cyclotomic of
        # degree four. This test is invariant under reversing the shift.
        for x in null_vectors(reduce_exact(rows), len(walks)):
            for w in walks:
                self.assertEqual(sum(x[index[w[r:] + w[:r]]] for r in range(0, 10, 2)), 0)

    def test_orientation_of_neutral_highest_line(self):
        # q = exp(i pi / 30). On the cap kernel all nine B_i = q^(1/2).
        # H22 moves two strands to the back. A1 positive rotation inverts it.
        twice_bend_exponent = -3 - 9
        positive = -twice_bend_exponent % 60
        opposite = twice_bend_exponent % 60
        self.assertEqual(positive, 12)
        self.assertNotEqual(positive, opposite)
        self.assertEqual(5*positive % 60, 5*opposite % 60)


if __name__ == "__main__":
    unittest.main()
