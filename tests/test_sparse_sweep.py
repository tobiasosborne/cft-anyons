"""Finite diagnostics for the second clock path and the coherent offset of L15."""
from itertools import product
import unittest

import numpy as np


def legal_words(n, spacing, d):
    """Offset-major order, with -1 for a blank."""
    for offset in range(spacing):
        for spins in product(range(d), repeat=n):
            word = [-1] * (n * spacing)
            word[offset::spacing] = spins
            yield tuple(word)


def right_shift(words):
    ix = {word: i for i, word in enumerate(words)}
    return np.eye(len(words))[:, [ix[w[-1:] + w[:-1]] for w in words]]


def offset_matrix(n, spacing, d):
    words = list(legal_words(n, spacing, d))
    shift = right_shift(list(product(range(d), repeat=n)))
    # Use the exact cyclic group projectors to fix the sign at the branch cut.
    root = np.zeros_like(shift, dtype=complex)
    for k in range(n):
        phase = 2*np.pi*(k if 2*k <= n else k-n)/n
        spectral = sum(np.exp(-1j*phase*j)*np.linalg.matrix_power(shift, j)
                       for j in range(n))/n
        root += np.exp(1j*phase/spacing)*spectral
    embedding = np.vstack([np.linalg.matrix_power(root.conj().T, j)
                           for j in range(spacing)])/np.sqrt(spacing)
    return right_shift(words), shift, root, embedding


class SparseSweep(unittest.TestCase):
    def test_allowed_letter_cycles(self):
        for size in range(4, 12):
            # One P. Walk the legal pairs to P without assuming a head occurs.
            pairs = {("P", "G1"), ("P", "D1"), ("R", "R"),
                     ("R", "P"), (f"G{size-1}", "P")}
            for i in range(1, size-1):
                pairs.add((f"D{i}", f"G{i+1}"))
                pairs.add((f"G{i}", "R"))
                if i < size-2:
                    pairs.add((f"D{i}", f"D{i+1}"))
            words = {("P",)}
            for _ in range(size-1):
                words = {w + (b,) for w in words for a, b in pairs
                         if w[-1] == a and b != "P"}
            words = {w for w in words if (w[-1], "P") in pairs}
            self.assertEqual(words, {("P",) + tuple(f"D{i}" for i in range(1, j))
                                     + (f"G{j}",) + ("R",)*(size-1-j)
                                     for j in range(1, size)})

    def test_rejected_prefix_cost(self):
        n, spacing, d = 4, 2, 1
        size = n*spacing
        good = set(legal_words(n, spacing, d))
        prefixes = [{w[:k] for w in good} for k in range(size+1)]
        minima = []
        for word in product((-1, 0), repeat=size):
            k = next((j for j in range(2, size+1)
                      if word[:j] not in prefixes[j]), size+1)
            # One idle vector, then one vector for each legal prefix of length >= 2.
            length = k-1
            comparison = np.zeros((length-1, length))
            for j in range(length-1):
                comparison[j, j:j+2] = (-size**-2 if j == 0 else -1, 1)
            cost = comparison.T @ comparison
            self.assertEqual(np.linalg.matrix_rank(cost), length-1)
            if word in good:
                np.testing.assert_allclose(cost @ np.r_[1, np.full(length-1, size**-2)],
                                           0, atol=1e-14)
            else:
                # The last row of the inclusion square has no legal output.
                cost[-1, -1] += size**-4 if k == 2 else 1
                minima.append(np.linalg.eigvalsh(cost)[0])
        self.assertGreater(min(minima), size**-6)

    def test_shift_offset_and_heat(self):
        for n, spacing, d in ((4, 4, 2), (4, 5, 2), (5, 7, 2)):
            big, small, root, e = offset_matrix(n, spacing, d)
            np.testing.assert_allclose(e.conj().T @ e, np.eye(d**n), atol=1e-13)
            np.testing.assert_allclose(big @ e, e @ root, atol=1e-13)
            np.testing.assert_allclose(np.linalg.matrix_power(root, spacing),
                                       small, atol=1e-13)
            k = 2*np.eye(d**n)-small-small.T
            last = e @ k @ e.conj().T + (n*spacing)*(np.eye(len(e))-e @ e.conj().T)
            np.testing.assert_allclose(big @ last, last @ big, atol=2e-13)
            expected = np.r_[np.linalg.eigvalsh(k), np.full((spacing-1)*d**n, n*spacing)]
            np.testing.assert_allclose(np.linalg.eigvalsh(last), expected, atol=2e-13)

    def test_wrapped_exterior_determines_offset(self):
        n, spacing, d = 4, 4, 2
        words = list(legal_words(n, spacing, d))
        size = n * spacing
        for start in range(size):
            for j, word in enumerate(words):
                visible = [i for i in range(spacing) if word[(start+i) % size] != -1]
                self.assertEqual(visible, [(j//(d**n)-start) % spacing])
            # A shorter exterior can be blank for more than one offset.
            hidden = {j//(d**n) for j, word in enumerate(words)
                      if all(word[(start+i) % size] == -1 for i in range(spacing-2))}
            self.assertEqual(len(hidden), 2)

    def test_principal_branch(self):
        n, spacing, d = 4, 5, 2
        _, shift, root, _ = offset_matrix(n, spacing, d)
        alternating = sum((-1)**j*np.linalg.matrix_power(shift, j) for j in range(n))
        self.assertGreater(np.linalg.norm(alternating), 1)
        np.testing.assert_allclose(root @ alternating, np.exp(1j*np.pi/spacing)*alternating,
                                   atol=1e-13)


if __name__ == "__main__":
    unittest.main()
