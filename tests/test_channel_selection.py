"""Small-matrix controls of F9 (ising-strings.md) and A26 (cup-balance.md).

No circuit dressing, collar, limit or uniformity in the ring size is tested.
"""

from importlib.util import find_spec
from itertools import product
import unittest

HAVE_NUMPY = find_spec("numpy") is not None
if HAVE_NUMPY:
    import numpy as np

CHARGES = tuple(product((0, 1), repeat=2))  # (degree a, character (-1)^b)


def operator(source, target, act):
    """Matrix of |v> -> c |w>, where act(v) = (w, c)."""
    index = {w: k for k, w in enumerate(target)}
    out = np.zeros((len(target), len(source)))
    for column, v in enumerate(source):
        w, c = act(v)
        out[index[w], column] = c
    return out


def flip(word, j, a):
    return word[:j] + (word[j] ^ a,) + word[j + 1:]


def charge(basis, a, b, j=0):
    """X_j^a F^b on states (word, chi, ...)."""
    return operator(basis, basis, lambda v: ((flip(v[0], j, a), v[1] * (-1) ** b) + v[2:], 1))


@unittest.skipUnless(HAVE_NUMPY, "NumPy is not installed")
class StringTests(unittest.TestCase):

    def test_gathering_sign_character_and_first_retained_bit(self):
        n = 4
        words = list(product((0, 1), repeat=n))
        create = [operator(words, words, lambda w: (flip(w, j, 1), (1 - w[j]) * (-1) ** sum(w[:j])))
                  for j in range(n)]

        def fock(order, word):
            state = np.eye(2 ** n)[0]
            for j in reversed([j for j in order if word[j]]):
                state = create[j] @ state
            return state

        fine = [(w, chi) for w in words for chi in (1, -1)]
        for kept in ((0, 1), (0, 2), (0, 3), (0, 1, 3), (0, 2, 3)):
            details = tuple(j for j in range(n) if j not in kept)
            coarse = list(product(product((0, 1), repeat=len(kept)), (1, -1),
                                  product((0, 1), repeat=len(details))))

            def gather(v):
                w, chi = v
                x, d = tuple(w[j] for j in kept), tuple(w[j] for j in details)
                sign = (-1) ** sum(w[i] * w[j] for i in details for j in kept if i < j)
                # formula (1) is the fermionic reordering to retained, then detail
                self.assertEqual(fock(range(n), w) @ fock(kept + details, w), sign)
                # the detail-dependent character preserves the seam s * chi
                self.assertEqual((-1) ** sum(x) * chi * (-1) ** sum(d), (-1) ** sum(w) * chi)
                return (x, chi * (-1) ** sum(d), d), sign

            gathering = operator(fine, coarse, gather)
            np.testing.assert_array_equal(gathering.T @ gathering, np.eye(len(fine)))
            for a, b in CHARGES:
                np.testing.assert_array_equal(gathering @ charge(fine, a, b),
                                              charge(coarse, a, b) @ gathering)
            # Control: a retained bit with a detail before it does pick up a sign.
            if kept[1] > 1:
                self.assertGreater(np.abs(gathering @ charge(fine, 1, 0, kept[1])
                                          - charge(coarse, 1, 0, 1) @ gathering).max(), 1)

    def test_translated_charges_both_order_signs_and_full_turn(self):
        n = 4
        basis = [(w, chi) for w in product((0, 1), repeat=n) for chi in (1, -1)]
        shift = operator(basis, basis,  # right shift, the wrapped bit sees chi
                         lambda v: ((v[0][-1:] + v[0][:-1], v[1]), v[1] ** v[0][-1]))
        power = [np.linalg.matrix_power(shift, j) for j in range(n + 1)]
        at = {(q, j): power[j] @ charge(basis, *q) @ power[j].T
              for q in CHARGES for j in range(n)}
        for (q, j), t in at.items():
            a, b = q
            prefix = operator(basis, basis, lambda v: (v, (-1) ** (b * sum(v[0][:j]))))
            np.testing.assert_array_equal(t, charge(basis, a, 0, j) @ prefix @ charge(basis, 0, b))
            np.testing.assert_array_equal(t, t.T)
            for r in CHARGES:
                c, d = r
                np.testing.assert_array_equal(t @ at[r, j], at[(a ^ c, b ^ d), j])
                for k in set(range(n)) - {j}:
                    sign = (-1) ** (a * d if j < k else b * c)
                    np.testing.assert_array_equal(t @ at[r, k], sign * at[r, k] @ t)
            for h, chi in product((0, 1), (1, -1)):
                columns = [i for i, (w, x) in enumerate(basis) if x == chi and sum(w) % 2 == h]
                turn = chi ** a * (-1) ** (b * h + a * b)
                self.assertEqual(turn, (chi * (-1) ** b) ** (h + a) * chi ** h)
                np.testing.assert_array_equal((power[n] @ t @ power[n].T)[:, columns],
                                              turn * t[:, columns])


def cup_ring(vertices, n):
    """d and the cup projections on closed paths of length 2n on A_vertices, even base."""
    d = 2 * np.cos(np.pi / (vertices + 1))
    weight = np.sin(np.pi * np.arange(1, vertices + 1) / (vertices + 1))
    paths = [p for p in product(range(vertices), repeat=2 * n)
             if p[0] % 2 == 0 and all(abs(p[j] - p[j - 1]) == 1 for j in range(2 * n))]
    index = {p: k for k, p in enumerate(paths)}
    bonds = []
    for j in range(2 * n):
        bond = np.zeros((len(paths), len(paths)))
        for p, column in index.items():
            end = p[j - 1]
            for v in (end - 1, end + 1) if p[(j + 1) % (2 * n)] == end else ():
                q = p[:j] + (v,) + p[j + 1:]
                if q in index:
                    bond[index[q], column] = np.sqrt(weight[v] * weight[p[j]]) / weight[end] / d
        bonds.append(bond)
    return d, bonds


@unittest.skipUnless(HAVE_NUMPY, "NumPy is not installed")
class CupBalanceTests(unittest.TestCase):

    def test_local_bound_and_selection_on_uniform_and_biased_rings(self):
        for vertices, n in ((3, 3), (4, 4)):  # d = sqrt 2 and the golden ratio
            with self.subTest(vertices=vertices, n=n):
                d, bonds = cup_ring(vertices, n)
                lam = d ** -2
                h = (1 - lam) * lam ** 2 * lam / (2 + lam)
                floor = 4 * h ** 2 / 45
                one = np.eye(len(bonds[0]))
                for j, p in enumerate(bonds):
                    np.testing.assert_allclose(p, p.T, atol=1e-12)
                    np.testing.assert_allclose(p @ p, p, atol=1e-12)
                    for q in (bonds[j - 1], bonds[(j + 1) % (2 * n)]):
                        np.testing.assert_allclose(p @ q @ p, lam * p, atol=1e-12)
                s, diff = sum(bonds), sum(bonds[1::2]) - sum(bonds[::2])
                values, vectors = np.linalg.eigh(s)
                top, omega = values[-1], vectors[:, -1]
                self.assertGreater(top - values[-2], 1e-6)
                self.assertAlmostEqual(omega @ diff @ omega, 0, delta=1e-10)
                for i in range(0, 2 * n, 2):
                    q, left, right = bonds[i], bonds[i - 1], bonds[i + 1]
                    t = left @ right @ q @ (one - left) @ (one - right)
                    np.testing.assert_allclose(t, left @ right @ (q - lam * one), atol=1e-12)
                    self.assertGreaterEqual(omega @ t @ omega, h)

                for x in (-1, -0.3, 0.2, 1):  # strengths 1 + x and 1 - x
                    biased = s + x * diff
                    energies, states = np.linalg.eigh(biased)
                    best = energies[-1]
                    self.assertGreaterEqual(best - top, floor * n * x ** 2)
                    # The zero-bias trial has no response and pays through its excess.
                    excess = best - omega @ biased @ omega
                    self.assertGreaterEqual(excess / n, floor * x ** 2)
                    ground = np.outer(states[:, -1], states[:, -1])
                    self.assertGreaterEqual(x * np.trace(ground @ diff) / n, floor * x ** 2)
                    gibbs = (states * np.exp(3 * (energies - best))) @ states.T
                    for rho in (ground, np.outer(omega, omega), gibbs / np.trace(gibbs)):
                        e = best - np.trace(rho @ biased)
                        self.assertGreaterEqual(x * np.trace(rho @ diff) / n,
                                                floor * x ** 2 - e / n - 1e-12)


if __name__ == "__main__":
    unittest.main()
