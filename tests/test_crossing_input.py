"""Diagnostic for the two finite tests in W72 (crossing-input).

All simples of the untwisted S3 double are built in a grade basis, every
fibre is conjugated by an independent unitary, and the simultaneous grade
eigenspaces, distinct tuples, group law and electric site are then recovered
from the obscured crossing matrices alone.  The C3 pointed example must pass
the first test and fail the second, as in W72 section 2.  These are finite
NumPy checks with fixed seeds. The proof of the tests is in the study.
"""
import unittest
from collections import Counter

import numpy as np

from scripts import crossing_input as ci


class S3Double(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.simples = ci.s3_simples()
        cls.dims = [s.dim for s in cls.simples]
        cls.r, cls.unitaries = ci.obscured(cls.simples)
        cls.rec = ci.recover(cls.dims, cls.r)

    def test_ground_truth_is_the_full_double(self):
        # Eight simples: classes of sizes 1, 3, 2 with centralizer irreps
        # of S3, C2 and C3.  Dimensions are |class| * dim(sigma).
        self.assertEqual(sorted(self.dims), [1, 1, 2, 2, 2, 2, 3, 3])
        for s in self.simples:
            for g in ci.PERMS:
                self.assertTrue(np.allclose(s.rho[g] @ s.rho[g].conj().T,
                                            np.eye(s.dim), atol=1e-12))
                for h in ci.PERMS:
                    self.assertTrue(np.allclose(
                        s.rho[g] @ s.rho[h], s.rho[ci.compose(g, h)], atol=1e-12))

    def test_obscuring_really_mixes_the_grade_bases(self):
        mixed = [u for u in self.unitaries if u.shape[0] >= 3]
        self.assertTrue(mixed)
        for u in mixed:
            off_diagonal = np.abs(u - np.diag(np.diag(u)))
            self.assertGreater(off_diagonal.max(), 0.1)

    def test_first_test_and_grade_blocks(self):
        rec = self.rec
        self.assertTrue(rec.passes_first)
        self.assertLess(rec.max_commutator, 1e-10)
        # Every slice is scalar on each recovered block and each crossing
        # acts as 1 (x) g_Y there, up to floating-point error.
        self.assertLess(rec.block_residual, 1e-10)
        shapes = Counter((len(blocks), tuple(q.shape[1] for q in blocks))
                         for blocks in rec.blocks)
        self.assertEqual(shapes, Counter({
            (1, (1,)): 2,        # electric trivial and sign
            (1, (2,)): 1,        # electric standard: one grade, multiplicity 2
            (3, (1, 1, 1)): 2,   # transposition class
            (2, (1, 1)): 3,      # 3-cycle class
        }))

    def test_recovered_group_is_s3_and_second_test_passes(self):
        rec = self.rec
        self.assertEqual(len(rec.tuples), 6)
        self.assertEqual(rec.sum_of_squares, 36)
        self.assertTrue(rec.passes_second)

        table, e = rec.multiplication, rec.identity
        self.assertIsNotNone(e)
        # Closure, identity, inverses and associativity of the tuple law.
        for a in range(6):
            self.assertEqual(table[e][a], a)
            self.assertEqual(table[a][e], a)
            self.assertTrue(any(table[a][b] == e for b in range(6)))
            for b in range(6):
                self.assertIsNotNone(table[a][b])
                for c in range(6):
                    self.assertEqual(table[table[a][b]][c], table[a][table[b][c]])
        # Nonabelian, with the S3 element orders and conjugacy classes.
        # (The only nonabelian group of order 6 is S3.)
        self.assertTrue(any(table[a][b] != table[b][a]
                            for a in range(6) for b in range(6)))
        orders, classes = ci.group_invariants(rec)
        self.assertEqual(Counter(orders), Counter({1: 1, 2: 3, 3: 2}))
        self.assertEqual(classes, [1, 2, 3])

    def test_grade_supports_are_conjugacy_classes(self):
        rec = self.rec
        table, e = rec.multiplication, rec.identity
        inverse_of = [next(b for b in range(6) if table[a][b] == e) for a in range(6)]
        for indices in rec.block_tuple:
            support = set(indices)
            conjugates = {table[table[g][a]][inverse_of[g]]
                          for g in range(6) for a in support}
            self.assertEqual(support, conjugates)

    def test_electric_simples_and_minimal_site(self):
        rec = self.rec
        self.assertEqual(sorted(rec.dims[x] for x in rec.electric), [1, 1, 2])
        dim_v, winners, site_dim = ci.minimal_faithful_site(rec)
        # The 2-dimensional electric simple alone is faithful; no
        # 1-dimensional one is, and the two of them still share a kernel.
        self.assertEqual(dim_v, 2)
        self.assertEqual(len(winners), 1)
        self.assertEqual([rec.dims[x] for x in winners[0]], [2])
        self.assertEqual(site_dim, 4)   # Lambda^0 V + Lambda^1 V + Lambda^2 V

    def test_recovery_does_not_depend_on_the_obscuring_seed(self):
        r, _ = ci.obscured(self.simples, seed=7)
        rec = ci.recover(self.dims, r)
        self.assertTrue(rec.passes_first)
        self.assertTrue(rec.passes_second)
        orders, classes = ci.group_invariants(rec)
        self.assertEqual(Counter(orders), Counter({1: 1, 2: 3, 3: 2}))
        self.assertEqual(classes, [1, 2, 3])
        self.assertEqual(sorted(rec.dims[x] for x in rec.electric), [1, 1, 2])


class Counterexamples(unittest.TestCase):
    def test_changing_only_the_fibre_tensorator(self):
        # W72 §2. The same nine simple objects of D(C3), with the ordinary
        # tensorator and with the unitary scalar tensorator J(x,y) = zeta^(ab').
        labels = [(a, b) for a in range(3) for b in range(3)]
        zeta = np.exp(2j * np.pi / 3)
        for twist, expected in [(0, 3), (1, 9)]:
            with self.subTest(twist=twist):
                powers = [[(a*d + twist*(a*d - c*b)) % 3 for c, d in labels]
                          for a, b in labels]
                self.assertEqual(len(set(map(tuple, powers))), expected)
                self.assertEqual([row[i] for i, row in enumerate(powers)],
                                 [a*b % 3 for a, b in labels])
                crossing = [[np.array([[zeta**e]]) for e in row] for row in powers]
                rec = ci.recover([1]*9, crossing)
                self.assertTrue(rec.passes_first)
                self.assertEqual(len(rec.tuples), expected)
                self.assertEqual(rec.passes_second, twist == 0)

    def test_c3_pointed_passes_first_test_alone(self):
        dims, r = ci.c3_pointed()
        rec = ci.recover(dims, r)
        self.assertTrue(rec.passes_first)
        self.assertEqual(len(rec.tuples), 3)
        orders, classes = ci.group_invariants(rec)
        self.assertEqual(Counter(orders), Counter({1: 1, 3: 2}))
        self.assertEqual(classes, [1, 1, 1])   # abelian: the tuples form C3
        # But 1+1+1 = 3 is not 3^2: the second test rejects it.
        self.assertEqual(rec.sum_of_squares, 3)
        self.assertFalse(rec.passes_second)

    def test_a_generic_crossing_fails_the_first_test(self):
        simples = ci.s3_simples()
        dims = [s.dim for s in simples]
        r, _ = ci.obscured(simples)
        r = [[m.copy() for m in row] for row in r]
        x = dims.index(3)          # a transposition-class simple
        y = dims.index(2)          # the electric standard simple
        rng = np.random.default_rng(99)
        r[x][y] = ci.random_unitary(rng, dims[x] * dims[y])
        rec = ci.recover(dims, r)
        self.assertFalse(rec.passes_first)
        self.assertGreater(rec.max_commutator, 1e-3)
        with self.assertRaises(ValueError):
            ci.group_invariants(rec)


if __name__ == "__main__":
    unittest.main()
