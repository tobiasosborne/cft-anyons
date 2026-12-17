"""Finite checks for A19 (static links) and A20 (static chain).

None of these uses the analytic remainder estimate to obtain its answer.
"""
from fractions import Fraction
from functools import reduce
from itertools import permutations, product
import math
import unittest

import numpy as np

I2 = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])


def kron(*matrices):
    return reduce(np.kron, matrices, np.eye(1))


def cut_sum(n, edges):
    def weight(order):
        return math.prod(
            Fraction(1, sum((u in order[:j]) != (v in order[:j]) for u, v in edges))
            for j in range(1, n))
    return sum(map(weight, permutations(range(n))))


def weyl(d, a, b):
    return np.roll(np.diag(np.exp(2j*np.pi*b*np.arange(d)/d)), a, axis=0)


def letters(dims, edges, K, modulus=3, orient=-1, sign=1):
    """All a_h T_{v,h} and adjoints as (v, coefficient, spin matrix, edge moves)."""
    n = len(dims)
    moduli = tuple(d for d in dims for _ in range(2)) + (modulus,)
    result = []
    for h in product(*map(range, moduli[:-1])):
        parts = [weyl(d, *h[2*v:2*v+2]) for v, d in enumerate(dims)]
        k = np.trace(kron(*parts).conj().T @ K) / len(K)
        if abs(k) < 1e-12:
            continue
        a = complex(sign * (-1)**(n-1) * k / (2*float(cut_sum(n, edges))))**(1/n)
        for v, s in product(range(n), (1, -1)):
            spin = kron(*(parts[u] if u == v else np.eye(d) for u, d in enumerate(dims)))
            moves = tuple(
                tuple(s * e * x % m for x, m in zip(h + (1,), moduli))
                for e in (1 if v == p else orient if v == q else 0 for p, q in edges))
            result.append((v, a if s == 1 else a.conjugate(),
                           spin if s == 1 else spin.conj().T, moves))
    return result, moduli


def order_n(dims, edges, K, **options):
    """Order-n returns with no intermediate vacuum, from the explicit words."""
    n = len(dims)
    moves, moduli = letters(dims, edges, K, **options)
    zero = ((0,)*len(moduli),)*len(edges)
    total, omitted = np.zeros_like(K, dtype=complex), []

    def walk(state, word, weight):
        nonlocal total
        for letter in moves:
            after = tuple(
                tuple((x+y) % m for x, y, m in zip(old, new, moduli))
                for old, new in zip(state, letter[3]))
            longer = word + [letter]
            if len(longer) < n:
                excited = sum(any(label) for label in after)
                if excited:
                    walk(after, longer, weight/excited)
            elif after == zero:
                spin = reduce(lambda acc, x: x[2] @ acc, longer, np.eye(len(K)))
                if len({x[0] for x in longer}) < n:
                    omitted.append((spin, [x[2] for x in longer]))
                total += (-1)**(n-1) * weight * math.prod(x[1] for x in longer) * spin

    walk(zero, [], 1.0)
    return total, omitted


def traceless(matrix):
    return matrix - np.trace(matrix)/len(matrix)*np.eye(len(matrix))


def spectral(dims, edges, K, t, **options):
    moves, moduli = letters(dims, edges, K, **options)
    states = list(product(*map(range, moduli)))
    index = {state: i for i, state in enumerate(states)}

    def shift(c):
        out = np.zeros((len(states),)*2)
        for state, i in index.items():
            out[index[tuple((x+y) % m for x, y, m in zip(state, c, moduli))], i] = 1
        return out

    one = np.eye(len(states))
    occupied = np.diag(np.arange(len(states)) != 0)
    D = sum(kron(*(occupied if i == e else one for i in range(len(edges))), np.eye(len(K)))
            for e in range(len(edges)))
    V = sum(a * kron(*map(shift, c), spin) for _, a, spin, c in moves)
    H = D + t*V
    energy, vectors = np.linalg.eigh(H)
    band = vectors[:, :len(K)]
    left, _, right = np.linalg.svd(band[:len(K)].conj().T)
    U = band @ left @ right
    L = U.conj().T @ (H - energy[0]*np.eye(len(H))) @ U / t**len(dims)
    r = 1/(8*max(1, np.linalg.norm(V, 2)))
    return (np.linalg.norm(L-K, 2), np.linalg.norm(U-np.eye(len(H), len(K)), 2),
            (energy[len(K)]-energy[0])/t**len(dims), r)


class StaticLinks(unittest.TestCase):
    def test_cut_coefficients(self):
        for n in range(2, 6):
            trees = [[(v, p) for v, p in enumerate(parents, 1)]
                     for parents in product(*(range(v) for v in range(1, n)))]
            for edges in trees:  # every recursive tree: includes paths and stars
                self.assertEqual(cut_sum(n, edges), 2**(n-1))
        for n in range(3, 8):
            cycle = [(v, (v+1) % n) for v in range(n)]
            self.assertEqual(cut_sum(n, cycle), Fraction(math.comb(2*n-2, n-1), 2**(n-1)))

    def test_triangle_returns(self):
        K = (.3*kron(X, I2, I2) + .5*kron(Y, I2, I2) - .7*kron(Z, I2, I2)
             + .9*kron(X, Y, Z) - .4*kron(I2, Z, Y))
        triangle = [(0, 1), (1, 2), (2, 0)]
        total, omitted = order_n((2, 2, 2), triangle, K)
        np.testing.assert_allclose(traceless(total), K, atol=1e-12)
        for spin, _ in omitted:
            np.testing.assert_allclose(traceless(spin), 0, atol=1e-12)
        self.assertTrue(any(
            np.linalg.norm(a @ b - b @ a) > 1
            for _, factors in omitted for a, b in permutations(factors, 2)))
        # Mod two lets mixed signs return. Unoriented links lose the K words.
        for wrong in ({"modulus": 2}, {"orient": 1}):
            total, _ = order_n((2, 2, 2), triangle, K, **wrong)
            self.assertGreater(np.linalg.norm(traceless(total)-K), 1)

    def test_direct_spectrum(self):
        two = .4*kron(X, Y) + .3*kron(Y, I2) + .2*kron(Z, Z)
        one = .4*X + .3*Y - .2*Z
        for dims, edges, K, t in (((2, 2), [(0, 1)], two, 2e-3),
                                  ((2, 1, 1), [(0, 1), (1, 2)], one, 2e-3)):
            K = K - np.linalg.eigvalsh(K)[0]*np.eye(len(K))
            n = len(dims)
            error, tilt, gap, r = spectral(dims, edges, K, t)
            self.assertLess(t, r/2)
            self.assertLess(error, 2e-2)  # much sharper than 4t/r^(n+1)
            self.assertLess(error, 4*t/r**(n+1))
            self.assertLess(tilt, 2*t/r)
            self.assertGreater(gap, .75*t**-n)
            if n == 2:  # omitting (-1)^(n-1) produces -K, modulo its shift
                self.assertGreater(spectral(dims, edges, K, t, sign=-1)[0], .5)


def dirichlet(R):
    return 2*np.eye(R-1) - np.eye(R-1, k=1) - np.eye(R-1, k=-1)


class StaticChain(unittest.TestCase):
    def test_endpoint_inverse_exactly(self):
        for R in range(4, 13):
            u = [0] + [1-Fraction(i, R) for i in range(1, R)] + [0]
            self.assertEqual([2*u[i]-u[i-1]-u[i+1] for i in range(1, R)], [1]+[0]*(R-2))
            self.assertEqual((u[1], u[R-1]), (Fraction(R-1, R), Fraction(1, R)))

    def test_second_order_ring(self):
        n, R = 3, 5
        A, B = [X, Y + .5*I2], [Z + .3*X, X - Y]

        def site(m, j):
            return kron(*(m if k == j % n else I2 for k in range(n)))

        bonds = [(site(a, j), site(b, j+1)) for j in range(n) for a, b in zip(A, B)]
        L = sum(a @ b for a, b in bonds)
        W = (R-1)/2 * sum(a @ a + b @ b for a, b in bonds)
        first, last = np.eye(R-1)[:, :1], np.eye(R-1)[:, -1:]
        D = kron(np.eye(len(bonds)), dirichlet(R), np.eye(2**n))
        for sign, matches in ((-1, True), (1, False)):
            VJ = np.sqrt(R/2) * np.vstack(
                [kron(first, a) + sign*kron(last, b) for a, b in bonds])
            effective = W - VJ.conj().T @ np.linalg.solve(D, VJ)
            self.assertEqual(np.allclose(effective, L, atol=1e-11), matches)

    def test_multiple_excitations(self):
        for R, s in ((4, 2), (5, 2), (6, 1)):
            def lower(i, alpha):
                a = np.zeros((s+1, s+1))
                a[0, alpha] = 1
                return kron(np.eye((s+1)**i), a, np.eye((s+1)**(R-2-i)))

            D_R = dirichlet(R)
            D = sum(D_R[i, k] * lower(i, al).T @ lower(k, al)
                    for al in range(1, s+1) for i in range(R-1) for k in range(R-1))
            number = sum(lower(i, al).T @ lower(i, al)
                         for al in range(1, s+1) for i in range(R-1))
            self.assertGreater(np.linalg.eigvalsh(D - number/R**2)[0], -1e-12)
            energy = np.linalg.eigvalsh(D)
            self.assertAlmostEqual(energy[0], 0)
            self.assertGreaterEqual(energy[1], R**-2)


if __name__ == "__main__":
    unittest.main()
