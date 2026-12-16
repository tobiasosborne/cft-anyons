"""Exact checks for L26. The centre data are inputs, not computed crossings."""
from itertools import combinations, permutations, product
import unittest

import numpy as np


class CentralBlocks(unittest.TestCase):
    def test_half_e8(self):
        # Ad(D16) ordered 0,2,...,12,P,Q. Columns act on charge counts.
        eye = np.eye(9, dtype=int)
        m = np.diag([0, 1, 1, 1, 1, 1, 1, 0, 0])
        for i, j in list(zip(range(8), range(1, 9))) + [(6, 8)]:
            m[i, j] = m[j, i] = 1
        four = m @ m - m - eye
        self.assertTrue((four >= 0).all())
        v = eye[:, 0]
        for support in ([2], range(5), range(7), range(9)):
            v = four @ v
            self.assertEqual(list(np.flatnonzero(v)), list(support))
        fib = np.array([[0, 1], [1, 1]])
        d = np.eye(18, dtype=int) + np.kron(four, fib)
        self.assertEqual((d @ d)[0, 0], 2)
        self.assertEqual(list(np.flatnonzero((d @ d @ d)[0])), list(range(14)))
        self.assertTrue((d @ d @ d @ d > 0).all())

        # Recover the forgotten columns using x and t in the running ring.
        x = np.array([[0, 1, 0, 0], [1, 1, 1, 0], [0, 1, 2, 1], [0, 0, 1, 0]])
        t = np.array([[0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]])
        one = np.array([1, 0, 0, 0])
        cols = [one, x @ one]
        for _ in range(6):
            cols.append(x @ cols[-1] - cols[-1] - cols[-2])
        self.assertTrue((cols[-1] % 2 == 0).all())
        cols[-1:] = [cols[-1] // 2] * 2
        forget = np.stack([w for c in cols for w in (c, t @ c)], axis=1)
        np.testing.assert_array_equal(forget @ d[:, 0], x @ x @ one)
        np.testing.assert_array_equal(forget.sum(axis=1), [4, 11, 18, 6])
        v = one
        for _ in range(4):
            v = x @ v
            self.assertLess(v[0], forget[0].sum())
        np.testing.assert_array_equal(x @ v, [7, 20, 30, 10])

    def test_haagerup(self):
        # Multiplication on the left by rho, in the order alpha^i then alpha^i rho.
        flip = np.eye(3, dtype=int)[[0, 2, 1]]
        rho = np.block([[np.zeros_like(flip), flip], [flip, np.ones_like(flip)]])
        one = np.eye(6, dtype=int)[:, 0]
        orbit = np.array([0, 0, 0, 1, 1, 1])
        np.testing.assert_array_equal(rho @ rho @ one, one + orbit)
        pure = dilute = one
        for n in range(1, 17):
            pure = rho @ pure
            dilute = dilute + rho @ dilute
            self.assertEqual(pure[3] - pure[4], n % 2)
            self.assertEqual(dilute[3] - dilute[4], 2 ** (n - 1))

        # In the four equal-dimension columns, leave the 2*1+R label unnamed.
        cols = [one, one + orbit, 2 * one + orbit]
        cols += [np.ones(6, dtype=int) - one] * 3 + [orbit] * 6
        forget = np.stack(cols, axis=1)
        np.testing.assert_array_equal(forget.sum(axis=1), rho @ rho @ rho @ rho @ one)
        for i in range(1, 7):
            # Gannon et al. (5.1) and (5.4) in the cyclic labels modulo sign.
            # The unit, b and four middle columns use the §5.1 S entries.
            a = np.ones((12, 12), dtype=int)  # left multiplication by d_i
            a[0, :] = a[:, 0] = 0
            a[0, 5 + i] = a[5 + i, 0] = 1
            a[1, 5 + i] = a[5 + i, 1] = 0
            for j, k in product(range(1, 7), repeat=2):
                a[5 + j, 5 + k] -= sum((i + s * j + r * k) % 13 == 0
                                        for s, r in product((-1, 1), repeat=2))
            d = a + np.eye(12, dtype=int)
            np.testing.assert_array_equal(forget @ d, rho @ rho @ forget)
            self.assertEqual(list((d @ d)[0, :2]), [2, 0])
            self.assertEqual(sorted((d @ d @ d)[0]), [5, 7, 8, 10, 10, 10, 11] + [12] * 4 + [16])

    def test_a5_obstruction(self):
        omega = [set(x) for x in combinations(range(5), 2)]
        a = np.array([[int(len(x & y) == 1) for y in omega] for x in omega])
        incidence = np.array([[int(i in x) for i in range(5)] for x in omega])
        delta = incidence[:, 0] - incidence[:, 1]
        np.testing.assert_array_equal(a @ delta, delta)
        self.assertTrue((a.sum(axis=1) == 6).all())
        paths = a @ a
        group = [p for p in permutations(range(5))
                 if sum(s > t for s, t in combinations(p, 2)) % 2 == 0]
        matrices = []
        for p in group:
            images = [omega.index({p[i] for i in x}) for x in omega]
            matrices.append(np.eye(10, dtype=int)[:, images])
        fixed = np.stack([m.diagonal() for m in matrices])
        stabilisers = fixed.T @ fixed
        for i, j in product(range(10), repeat=2):
            k = len(omega[i] & omega[j])
            self.assertEqual(stabilisers[i, j], [2, 1, 6][k])
            self.assertEqual(paths[i, j], [4, 3, 6][k])

        by_perm = dict(zip(group, matrices))
        unused = set(group)
        spectrum = []
        while unused:
            p = next(iter(unused))
            conjugates = {tuple(g[p[g.index(i)]] for i in range(5)) for g in group}
            unused -= conjugates
            total = sum(by_perm[h] for h in conjugates)
            value = int((total @ delta)[list(delta).index(1)])
            np.testing.assert_array_equal(total @ delta, value * delta)
            self.assertEqual((len(conjugates) - value) % 3, 0)
            spectrum.append((len(conjugates), value))
            if len(conjugates) == 20:
                # The three-cycle bundle Z. Check the fibre dimensions, then
                # the virtual character for 2T on the diagonal stabiliser.
                np.testing.assert_array_equal(total, 3 * a + 2 * np.eye(10, dtype=int))
                for g in group:
                    if by_perm[g][0, 0]:
                        fixed_points = sum(i == g[i] for i in range(5))
                        fixed_cycles = sum(by_perm[h][0, 0] for h in conjugates
                                           if all(g[h[i]] == h[g[i]] for i in range(5)))
                        self.assertEqual(2 * fixed_cycles,
                                         3 * fixed_points - by_perm[g].trace() - 1)
        self.assertEqual(sorted(spectrum), [(1, 1), (12, -3), (12, -3), (15, 0), (20, 5)])


if __name__ == "__main__":
    unittest.main()
