"""Small neutral Fibonacci rings used in the illustrated walkthrough."""
from importlib.util import find_spec
from itertools import combinations
from math import pi, sin, tan
import unittest

if find_spec("numpy") and find_spec("scipy"):
    import numpy as np
    from scripts import fibonacci_paired as fib


@unittest.skipUnless(find_spec("numpy") and find_spec("scipy"), "NumPy and SciPy required")
class FibonacciPaired(unittest.TestCase):
    def test_counts(self):
        for n, total in ((4, 13), (8, 610), (12, 28657), (16, 1346269)):
            self.assertEqual(sum(fib.dimension(n, p) for p in range(n+1)), total)
        self.assertEqual([len(fib.paths(p)) for p in range(7)], [1, 0, 1, 1, 2, 3, 5])

    def test_seam_from_reassociation(self):
        np.testing.assert_allclose(fib.right_bend(4), fib.F, atol=1e-14)
        for p in range(2, 10):
            c = fib.right_bend(p)
            identity = np.eye(len(c))
            np.testing.assert_allclose(c.T@c, identity, atol=2e-14)
            np.testing.assert_allclose(np.linalg.matrix_power(c, p), identity, atol=2e-14)
            for x in range(p-2):
                np.testing.assert_allclose(c@fib.pair(p, x)@c.T, fib.pair(p, x+1), atol=2e-14)

    def test_triple_and_dimer_kernel(self):
        for p in range(3, 10):
            qs = fib.triples(p)
            q = qs[0]
            np.testing.assert_allclose(q@q, q, atol=2e-14)
            for pair in (fib.pair(p, 0), fib.pair(p, 1)):
                np.testing.assert_allclose(q@pair, 0, atol=2e-14)
            values, vectors = np.linalg.eigh(sum(qs))
            kernel = vectors[:, values < 1e-10]
            self.assertEqual(kernel.shape[1], 0 if p % 2 else 2)
            if p % 2 == 0:
                bend = kernel.T@fib.right_bend(p)@kernel
                np.testing.assert_allclose(np.linalg.eigvalsh(bend), [-1, 1], atol=1e-13)

    def test_translation_with_seam_and_vacancies(self):
        n = 8
        for p in (2, 3, 4, 5, 6, 8):
            words = {s: i for i, s in enumerate(combinations(range(n), p))}
            c = fib.right_bend(p)
            h = fib.block(n, p).toarray()
            u = np.zeros_like(h)
            for word, j in words.items():
                i = words[tuple(sorted((x+1) % n for x in word))]
                u[i*len(c):(i+1)*len(c), j*len(c):(j+1)*len(c)] = (
                    c if n-1 in word else np.eye(len(c)))
            np.testing.assert_allclose(h.T, h, atol=1e-13)
            np.testing.assert_allclose(u@h, h@u, atol=1e-13)

    def test_bend_multiplicities_and_seam_windows(self):
        for p, count in ((4, 1), (6, 2), (8, 3), (12, 10)):
            c = fib.right_bend(p)
            self.assertEqual(np.count_nonzero(np.linalg.eigvalsh((c+c.T)/2) > 1-1e-10), count)
        for p in range(3, 10):
            qs = fib.triples(p)
            for h, (nullity, gap) in zip((sum(qs[:-2]), sum(qs)), fib.word_gaps(p)):
                values = np.linalg.eigvalsh(h)
                self.assertEqual(nullity, np.sum(values < 1e-9))
                if nullity < len(values):
                    self.assertAlmostEqual(gap, values[nullity])
                else:
                    self.assertIsNone(gap)

    def test_eight_site_near_miss(self):
        levels = fib.low_levels(8, 1, 6)
        self.assertEqual([p for e, p in levels], [4, 4, 4, 3, 5, 5])
        self.assertAlmostEqual(levels[0][0], -2/sin(pi/8))
        for index in (1, 2):
            self.assertAlmostEqual(levels[index][0]-levels[0][0], 2*tan(pi/16))
        self.assertAlmostEqual((levels[3][0]-levels[0][0])*2/pi, 0.258843358)


if __name__ == "__main__":
    unittest.main()
