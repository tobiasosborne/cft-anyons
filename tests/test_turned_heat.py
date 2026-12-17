"""Finite sanity checks of A27 (turned-heat.md) and A28 (forced-multiplicity.md).

The analytic sequence argument and the classification for general d are not tested.
"""

from importlib.util import find_spec
from itertools import combinations, product
from math import comb, isclose, sqrt
import unittest

HAVE_NUMPY = find_spec("numpy") is not None
if HAVE_NUMPY:
    import numpy as np


def turn(T):
    """S_X of A24 section 1, composed literally from the cup R = sum e_i e_i."""
    d = round(sqrt(len(T)))
    R = np.eye(d).reshape(d * d, 1)
    middle = np.kron(np.eye(d), np.kron(T, np.eye(d)))
    return np.kron(np.eye(d * d), R.T) @ middle @ np.kron(R, np.eye(d * d))


def pair(A, B):
    """Regroup an operator on (Ubar U)(Vbar V) into one on (Xbar X) with X = UV."""
    a, b, n = round(sqrt(len(A))), round(sqrt(len(B))), len(A) * len(B)
    T = np.kron(A, B).reshape((a, a, b, b) * 2)
    return T.transpose(0, 2, 1, 3, 4, 6, 5, 7).reshape(n, n)


def cup(d):
    v = np.eye(d).reshape(d * d) / sqrt(d)
    return np.outer(v, v)


def heat(P, x, energies=None):
    return sum(x ** E * p for E, p in zip(energies or range(len(P)), P))


@unittest.skipUnless(HAVE_NUMPY, "NumPy is not installed")
class TurnedHeatTests(unittest.TestCase):

    def close(self, a, b):
        np.testing.assert_allclose(a, b, atol=1e-9)

    def identity27(self, P, x):
        """A27 (2) with the same projections on both axes."""
        r, d = len(P) - 1, round(sqrt(len(P[0])))
        eta = d ** (2 / r) - 1
        self.close(turn(heat(P, x)), sum(
            (1 - x) ** i * (1 + eta * x) ** (r - i) * Q for i, Q in enumerate(P)) / d)

    @classmethod
    def setUpClass(cls):
        p, q = cup(2), np.eye(4) - cup(2)
        cls.two = [pair(p, p), pair(q, p) + pair(p, q), pair(q, q)]
        cls.three = [pair(cls.two[0], p), pair(cls.two[1], p) + pair(cls.two[0], q),
                     pair(cls.two[2], p) + pair(cls.two[1], q), pair(cls.two[2], q)]
        cls.split = [cls.two[0], pair(q, p), pair(p, q), cls.two[2]]

    def test_turn_inverse_and_cup_values(self):
        rng = np.random.default_rng(1)
        for d in (2, 3, 4):
            T = rng.standard_normal((d * d, d * d)) + 1j * rng.standard_normal((d * d, d * d))
            F, p = turn(T), cup(d)
            self.close(turn(F.conj().T).conj().T, T)
            self.close(turn(np.eye(d * d)), d * p)
            self.close(turn(p), np.eye(d * d) / d)
            self.close(np.trace(p @ F), np.trace(T) / d)
            self.close(np.trace(F), d * np.trace(p @ T))

    def test_identity_ranks_and_width_for_r_up_to_three(self):
        singles = [[cup(d), np.eye(d * d) - cup(d)] for d in (2, 3, 4)]
        for P in singles + [self.two, self.three]:
            r, d = len(P) - 1, round(sqrt(len(P[0])))
            eta = d ** (2 / r) - 1
            self.close([np.trace(p) for p in P], [comb(r, i) * eta ** i for i in range(r + 1)])
            for x in (0.0, 0.2, 0.7, 1.0, 1.5):
                self.identity27(P, x)
            y = (1 - 0.3) / (1 + eta * 0.3)
            self.close(turn(heat(P, 0.3)), ((1 + eta * 0.3) ** r / d) * heat(P, y))
            if r == 1:
                self.assertTrue(isclose((1 / 0.3 - 1) * (1 / y - 1), d * d))

    def test_unequal_gaps_and_unequal_factor_scales_fail(self):
        for P, energies in ((self.two, (0, 1, 3)), (self.split, (0, 1, 2, 3))):
            ratios = []
            for x in (0.3, 0.6):
                values = np.linalg.eigvalsh(turn(heat(P, x, energies)))
                self.assertGreater(min(values), 0)
                values = np.unique(values.round(10))[::-1]
                logs = np.log(values[1:] / values[0])
                ratios.append(logs / logs[0])
            self.assertFalse(np.allclose(*ratios, atol=1e-3))

    def test_rank_obstructions(self):
        # d = 4 in the A28 category, where 2^r <= 16.
        self.assertFalse(isclose(3 * (16 ** (1 / 3) - 1), round(3 * (16 ** (1 / 3) - 1))))
        self.close([comb(4, i) * (16 ** 0.25 - 1) ** i for i in range(5)], [1, 4, 6, 4, 1])
        rest = (2, 3, 3, 3, 3)  # the two one-dimensional summands fill levels 0 and 4
        self.assertNotIn(4, {sum(c) for k in range(6) for c in combinations(rest, k)})
        # Haagerup has d^2 = 1 + 3d and three excited summands of dimension d.
        d = (3 + sqrt(13)) / 2
        allowed = [r for r in (1, 2, 3) for n in product(range(1, 4), repeat=r)
                   if sum(n) == 3 and np.allclose(
                       [comb(r, i) * (d ** (2 / r) - 1) ** i for i in range(1, r + 1)],
                       [k * d for k in n])]
        self.assertEqual(allowed, [1])
        self.assertTrue(2 ** 3 <= d * d < 2 ** 4)

    def test_A28_group_copies_and_solution(self):
        pauli = [np.array(m) for m in
                 ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
        generators = [(np.eye(2) + 1j * s) / sqrt(2) for s in pauli]
        group, frontier = {}, [np.eye(2)]
        while frontier and len(group) <= 48:
            g = frontier.pop()
            key = tuple(g.round(8).ravel() + 0)
            if key not in group:
                group[key] = g
                frontier += [g @ k for k in generators]
        self.assertEqual(len(group), 48)
        B = np.array([[1, -1, 0], [1, 1, -2]]).T / np.sqrt([2, 6])
        actions, us, chars = [], [], []
        for g in group.values():
            R = np.array([[np.trace(s @ g @ t @ g.conj().T).real / 2 for t in pauli]
                          for s in pauli]).round(8)
            perm, sign = np.abs(R), np.linalg.det(np.abs(R))
            u = np.kron(g, B.T @ perm @ B)
            us.append(abs(np.trace(u)) ** 2)
            actions.append(np.kron(u.conj(), u))
            chars.append([1, sign, np.trace(perm) - 1, np.trace(R), sign * np.trace(R)])
        chars, actions = np.array(chars), np.array(actions)
        self.close(chars.T @ chars / 48, np.eye(5))  # five distinct simples
        self.close(np.mean(us), 1)  # u is simple
        self.close(us @ chars / 48, [1, 1, 1, 2, 2])
        isotypic = [n / 48 * np.tensordot(chars[:, k], actions, 1)
                    for k, n in enumerate((1, 1, 2, 3, 3))]
        ranks = [round(np.trace(E).real) for E in isotypic]
        self.assertEqual(ranks, [1, 1, 2, 6, 6])
        central = [c for k in range(1, 6) for c in combinations(range(5), k)
                   if sum(ranks[i] for i in c) == 6]
        self.assertEqual(central, [(3,), (4,)])

        one, J = np.eye(2), np.array([[0, -1], [1, 0]])
        L = [2 * np.outer(v, v) / (v @ v) - one for v in B]
        X = np.kron(one, J).reshape(16)
        for k, mats in ((3, ([one] * 3, L)), (4, ([J] * 3, [J @ l for l in L]))):
            # v_C = sum_j ebar_j (C e_j) / 2
            copies = [[np.kron(s, m).T.reshape(16) / 2 for s, m in zip(pauli, ms)]
                      for ms in mats]
            V = np.array(copies[0] + copies[1]).T
            self.close(V.conj().T @ V, np.eye(6))
            self.close(V @ V.conj().T, isotypic[k])
            self.close(turn(isotypic[k]) @ X, 0 * X)
            first, second = (sum(turn(np.outer(v, v.conj())) @ X for v in vs) for vs in copies)
            self.close(first, -second)
            self.assertGreater(np.linalg.norm(first), 1)  # one copy alone does not cancel

        # The two-gap solution. Its ranks and identity are covered above.
        P = self.two
        for p, A in product(P, actions):
            self.close(A @ p, p @ A)
        self.close(turn(P[1]), (6 * P[0] + 2 * P[1] - 2 * P[2]) / 4)
        self.assertEqual(np.linalg.matrix_rank(turn(P[1])), 16)
        # Noncentral, since some equivariant operator does not commute with P_1.
        equations = np.vstack([np.kron(A, np.eye(16)) - np.kron(np.eye(16), A.T)
                               for A in actions])
        _, singular, Vh = np.linalg.svd(equations, full_matrices=False)
        commutant = [v.conj().reshape(16, 16) for v in Vh[singular < 1e-8]]
        self.assertEqual(len(commutant), 11)
        self.assertGreater(max(np.linalg.norm(M @ P[1] - P[1] @ M) for M in commutant), 0.1)
        # As matrices on u the range of P_1 is closed under commutators.
        values, vectors = np.linalg.eigh(P[1])
        matrices = [v.reshape(4, 4).T for v in vectors[:, values > 0.5].T]
        brackets = np.array([(a @ b - b @ a).T.reshape(16)
                             for a, b in combinations(matrices, 2)])
        self.close(brackets @ P[1].T, brackets)
        self.assertEqual(np.linalg.matrix_rank(brackets, tol=1e-9), 6)
        # First-order costs on the complement of the transverse cup.
        q = cup(4)
        other = np.eye(16) - q
        for bond, cost in ((P, 6), ([q, other], 15)):
            H = sum(j * p for j, p in enumerate(bond))
            self.assertEqual(np.linalg.matrix_rank(other @ turn(H) @ other, tol=1e-9), cost)


if __name__ == "__main__":
    unittest.main()
