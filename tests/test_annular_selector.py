"""Finite L7–L8 checks, including a nonabelian half-braiding comparison."""
from itertools import product
import unittest

import numpy as np

from scripts.crossing_input import PERMS, s3_simples


def letters(labels):
    ordinary = ["R"]
    special = []
    for q in labels:
        ordinary += ["L"+q, "H"+q]
        special += ["I"+q, "A"+q, "F"+q]
    return ordinary, special


def legal(word):
    """The actual nearest-neighbour language, including the wrap."""
    allowed = {("R", "R")}
    for label in ("0", "1"):
        left, head = "L"+label, "H"+label
        idle, active, end = "I"+label, "A"+label, "F"+label
        allowed.update([(left, left), (left, head), (head, "R"),
                        (idle, "R"), (active, left), (active, head),
                        (end, left), ("R", idle), ("R", active),
                        (head, active), (left, end)])
    return all(pair in allowed for pair in zip(word, word[1:] + word[:1]))


def legal_at_mark(n, label):
    left, head = "L"+label, "H"+label
    yield ("I"+label,) + ("R",)*n
    for i in range(n):
        yield ("A"+label,) + (left,)*i + (head,) + ("R",)*(n-i-1)
    yield ("F"+label,) + (left,)*n


def intertwiner_basis(z, q):
    """Hilbert–Schmidt orthonormal basis for Hom_G(Fz,Fq) by averaging."""
    eye = np.eye(z.dim*q.dim)
    units = eye.reshape(-1, q.dim, z.dim)
    average = sum(q.rho[g] @ units @ z.rho[g].conj().T for g in PERMS) / len(PERMS)
    values, vectors = np.linalg.eigh(average.reshape(eye.shape).T)
    return [v.reshape(q.dim, z.dim) for v in vectors[:, values > 0.5].T]


def permutation(g):
    return np.eye(3)[:, g]


def inserts(z, q, f):
    """Cup insertions into Fq x c* x c, with c the permutation representation.

    Use the literal crossed cup and then the left bend, independently of
    the simplified equation (2) in L7. Indices are in the real basis of c.
    """
    # e^q_c flips Fq and c, applying the q grade to the newly emitted c.
    emitted = np.stack([permutation(g) for g in q.grades])
    # Bend that c around the source. c* has the same real action as c.
    bent = np.stack([permutation(g) for g in z.grades])
    right = np.einsum("ab,ij->aijb", f, np.eye(3))
    left = np.einsum("aki,ab,bkj->aijb", emitted, f, bent)
    return right.ravel() / np.sqrt(3), left.ravel() / np.sqrt(3)


def clock_rows(n, first, last, delta):
    """Difference matrix of the open path with two cup boundary maps."""
    d, k = first.shape
    rows = np.zeros(((n+1)*d, 2*k+n*d), dtype=complex)
    rows[:d, :k] = -delta * first
    rows[-d:, -k:] = -last
    for i in range(n):
        col = slice(k + i*d, k + (i+1)*d)
        rows[i*d:(i+1)*d, col] = np.eye(d)
        rows[(i+1)*d:(i+2)*d, col] = (-1 if i+1 < n else 1) * np.eye(d)
    return rows


class AnnularSelector(unittest.TestCase):
    def test_all_legal_words_and_reversible_moves(self):
        ordinary, special = letters(("0", "1"))
        for n in (2, 3, 4):
            words = {(p,) + body for p in special for body in product(ordinary, repeat=n)
                     if legal((p,) + body)}
            self.assertEqual(words, set(legal_at_mark(n, "0")) | set(legal_at_mark(n, "1")))
            for word in words:
                q = word[0][-1]
                for src, dst in [(("I"+q, "R"), ("A"+q, "H"+q)),
                                 (("L"+q, "F"+q), ("H"+q, "A"+q)),
                                 (("H"+q, "R"), ("L"+q, "H"+q))]:
                    for i in range(n+1):
                        j = (i+1) % (n+1)
                        for before, after in [(src, dst), (dst, src)]:
                            if (word[i], word[j]) == before:
                                changed = list(word)
                                changed[i], changed[j] = after
                                self.assertIn(tuple(changed), words)

    def test_s3_both_cups_on_all_central_labels(self):
        # The permutation representation contains the unit and generates Rep(S3).
        simples = s3_simples()
        nonzero, recovered, repeated = 0, 0, 0
        for i, z in enumerate(simples):
            for j, q in enumerate(simples):
                basis = intertwiner_basis(z, q)
                if not basis:
                    continue
                nonzero += 1
                repeated += int(len(basis) > 1)
                maps = [inserts(z, q, f) for f in basis]
                first, last = (np.column_stack(pair) for pair in zip(*maps))
                for insert in (first, last):
                    np.testing.assert_allclose(insert.conj().T @ insert,
                                               np.eye(len(basis)), atol=1e-12)
                joint = np.column_stack((first, -last))
                kernel = joint.shape[1] - np.linalg.matrix_rank(joint, tol=1e-10)
                self.assertEqual(kernel, int(i == j), (z.name, q.name))
                recovered += kernel
        self.assertEqual(recovered, 8)
        self.assertGreater(nonzero, 8)
        self.assertGreater(repeated, 0)

    def test_cyclic_three_orientation_and_clock(self):
        # Vec(C3), c=0+1, fixed common degree. The character is invisible
        # on the underlying object. Only the wrapped insertion sees it.
        omega = np.exp(2j*np.pi/3)
        first = np.ones((2, 1)) / np.sqrt(2)
        for actual, trial in product(range(3), repeat=2):
            last = np.array([[1], [omega**trial * omega**(-actual)]]) / np.sqrt(2)
            for n in (2, 4, 8):
                delta = n**-2
                rows = clock_rows(n, first, last, delta)
                values = np.linalg.eigvalsh(rows.conj().T @ rows)
                self.assertEqual(np.count_nonzero(values < 1e-12), int(actual == trial))
                self.assertGreater(values[int(actual == trial)], 0.01 * delta**2 / (n+1)**2)
                if actual == trial:
                    eta = np.r_[1, np.tile(delta*first.ravel(), n), delta]
                    np.testing.assert_allclose(rows @ eta, 0, atol=1e-14)
                    self.assertAlmostEqual(np.linalg.norm(eta)**2, 1+(n+1)*delta**2)
        # Reversing the source phase would select the conjugate character.
        self.assertGreater(abs(omega * omega - 1), 1.0)

    def test_signed_noncommuting_program(self):
        n, delta = 3, 0.4
        cup = np.ones((2, 1)) / np.sqrt(2)
        rows = clock_rows(n, cup, cup, delta)
        eta = np.r_[1, np.tile(delta*cup.ravel(), n), delta]
        z = np.vdot(eta, eta).real
        idle = np.kron((eta / np.sqrt(z))[:, None], np.eye(2))
        terms = [np.array([[0, 1], [1, 0]]), np.diag([2, -2]),
                 np.array([[0, -1j], [1j, 0]])]
        cost = np.kron(rows.conj().T @ rows, np.eye(2))
        program = np.zeros_like(cost)
        for i, term in enumerate(terms):
            head = np.zeros(len(eta))
            head[1+2*i:3+2*i] = 1
            program += z / delta**2 * np.kron(np.diag(head), term)
        np.testing.assert_allclose(idle.conj().T @ program @ idle, sum(terms), atol=1e-12)
        self.assertGreater(np.linalg.norm(program @ idle - idle @ sum(terms)), 1.0)
        wanted = np.linalg.eigvalsh(sum(terms))
        errors = [np.linalg.norm(np.linalg.eigvalsh(scale*cost + program)[:2] - wanted)
                  for scale in (1e4, 1e5)]
        self.assertLess(errors[1], 0.12*errors[0])


if __name__ == "__main__":
    unittest.main()
