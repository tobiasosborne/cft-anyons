"""Small checks of the positive trivalent turn and the charged cut in PR103."""

from itertools import product
import unittest

import numpy as np

from scripts import haagerup_overlap as hg


D = (3 + np.sqrt(13))/2


def real_embedding(value):
    roots = (np.sqrt(13), np.sqrt(D), np.sqrt(6*(1+np.sqrt(13))),
             np.sqrt((11*np.sqrt(13)-39)/2))
    return sum(float(c)*np.prod([r for j, r in enumerate(roots) if mask & (1 << j)])
               for mask, c in value)


def haagerup_turn(blocks):
    """Recouple each marked four-leg coefficient by HJ10, using sphere weights."""
    dim = {0: 1, 3: D, 4: D, 5: D}
    pairs = {p: [ij for ij in product((0, 3), repeat=2) if p in hg.fusion(*ij)]
             for p in dim}
    result = {q: np.zeros_like(blocks[q]) for q in dim}
    for p, q in product(dim, repeat=2):
        for row, (k, l) in enumerate(pairs[p]):
            for col, (i, j) in enumerate(pairs[p]):
                entry = real_embedding(hg.f(i, j, l, k, p, q))
                if entry:
                    a, b = pairs[q].index((i, k)), pairs[q].index((j, l))
                    result[q][a, b] += np.sqrt(dim[p]/dim[q])*entry*blocks[p][row, col]
    return result


def vacancy_ring(bond, n, character):
    """Direct spin action for 1+g in Vec_Z2 on two halves of n sites each."""
    m = 2*n
    strings = list(product((0, 1), repeat=m))
    index = {x: j for j, x in enumerate(strings)}
    result = np.zeros((2**m, 2**m), complex)
    for col, word in enumerate(strings):
        for j in range(m):
            k = (j+1) % m
            for a, b in product((0, 1), repeat=2):
                out = list(word)
                out[j], out[k] = a, b
                phase = character**(b + word[0]) if k == 0 else 1
                result[index[tuple(out)], col] += phase*bond[2*a+b, 2*word[j]+word[k]]
    return result


def cut_data(bond, n):
    """Coefficient matrices of the two unlifted Stinespring maps in PR103 (2)."""
    turn = bond.reshape(2, 2, 2, 2).transpose(2, 0, 3, 1).reshape(4, 4)
    values, vectors = np.linalg.eigh(turn)
    assert values.min() > 0
    root = (vectors*np.sqrt(values)) @ vectors.conj().T
    cup = np.eye(2).reshape(4, 1)
    eye = np.eye(2**n)
    left_bend = np.kron(np.kron(np.eye(2), cup), np.eye(2**(n-1)))
    right_bend = np.kron(np.kron(np.eye(2**(n-1)), cup), np.eye(2))
    left = (np.kron(root, eye) @ left_bend).reshape(4, 2**n, 2**n)
    right = (np.kron(eye, root) @ right_bend).reshape(2**n, 4, 2**n).transpose(1, 0, 2)
    opened = sum(np.kron(np.kron(np.eye(2**j), bond), np.eye(2**(n-j-2)))
                 for j in range(n-1))
    return opened, left, right


class BranchingTurnTests(unittest.TestCase):
    def test_haagerup_spectrum_and_turn(self):
        s = D**(-1/4)
        w = np.array([s, s, .5])
        x, y, z = (real_embedding(a) for a in (hg.x, hg.y, hg.z))
        turned = {0: np.diag([.25, 0.]), 3: np.outer(w, w),
                  4: np.zeros((1, 1)), 5: np.zeros((1, 1))}
        physical = haagerup_turn(turned)
        expected = {0: np.array([[.25, 1.], [1., .25]]),
                    3: np.array([[0., s*s, s/2], [s*s, 0., s/2], [s/2, s/2, x/4]]),
                    4: np.array([[y/4]]), 5: np.array([[z/4]])}
        again = haagerup_turn(physical)
        for q in physical:
            np.testing.assert_allclose(physical[q], expected[q], atol=1e-14)
            np.testing.assert_allclose(again[q], turned[q], atol=1e-14)
        spectrum = np.concatenate([np.linalg.eigvalsh(matrix) for matrix in physical.values()])
        self.assertAlmostEqual(spectrum.min(), -.75)
        self.assertAlmostEqual(spectrum.max(), 1.25)
        for centred in (False, True):
            blocks = {q: mat.copy() for q, mat in physical.items()}
            if centred:
                blocks[0][0, 0] -= 1/(4*(1+D))
                blocks[3][1, 1] -= 1/(4*(1+D))
            vals, vecs = np.linalg.eigh(blocks[0])
            self.assertGreater(vals[-1], max(np.linalg.eigvalsh(blocks[q])[-1] for q in hg.R))
            projection = {q: np.zeros_like(mat) for q, mat in blocks.items()}
            projection[0] = np.outer(vecs[:, -1], vecs[:, -1])
            for mat in haagerup_turn(projection).values():
                self.assertGreater(np.linalg.eigvalsh(mat)[0], .1)

    def test_punctured_sum_of_squares(self):
        # The complex exchange phase detects transposition mistakes in the vectorisation.
        n = 3
        dim = 2**n
        cup = np.eye(2).ravel()
        a = np.array([[0, 1-.3j], [1+.3j, 0]])
        bond = np.outer(cup, cup) + .13*np.kron(a, a.conj()) + np.diag([.2, 0, 0, 0])
        opened, left, right = cut_data(bond, n)
        projections = [np.array([j for j in range(dim**2) if j.bit_count() % 2 == parity])
                       for parity in (0, 1)]
        reverse = [int(f"{j:03b}"[::-1], 2) for j in range(dim)]

        def matrix(vector, parity):
            full = np.zeros(dim**2, complex)
            full[projections[parity]] = vector
            return full.reshape(dim, dim)[reverse, :].T

        rings = {sign: vacancy_ring(bond, n, sign) for sign in (-1, 1)}
        even = projections[0]
        values, vectors = np.linalg.eigh(rings[1][np.ix_(even, even)])
        top = values[-1]
        positive = matrix(vectors[:, -1], 0)
        positive *= np.exp(-1j*np.angle(positive.trace()))
        np.testing.assert_allclose(positive, positive.conj().T, atol=1e-13)
        p, u = np.linalg.eigh(positive)
        self.assertGreater(p[0], 1e-4)
        root = (u*np.sqrt(p)) @ u.conj().T
        inverse = np.linalg.inv(root)
        for sign, parity in product((-1, 1), (0, 1)):
            seam = np.diag([1, sign]*int(dim/2))
            indices = projections[parity]
            values, vectors = np.linalg.eigh(rings[sign][np.ix_(indices, indices)])
            if (sign, parity) != (1, 0):
                self.assertLess(values[-1], top-1e-8)
            for column in (-1, -2, 0):
                b = matrix(vectors[:, column], parity)
                f = inverse @ b @ inverse
                transformed = opened @ b + b @ opened
                squares = 0.
                for out, incoming in zip([*left, *right],
                                         [*left, *(seam @ k @ seam for k in right)]):
                    transformed += out.conj().T @ b @ incoming
                    d = f @ root @ incoming @ inverse - root @ out @ inverse @ f
                    squares += np.linalg.norm(d @ positive)**2
                np.testing.assert_allclose(transformed, values[column]*b, atol=1e-12)
                expected = 2*(top-values[column])*np.linalg.norm(f @ positive)**2
                self.assertAlmostEqual(squares, expected, places=9)


if __name__ == "__main__":
    unittest.main()
