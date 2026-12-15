"""Small path and tensor checks for the seam arguments in W57 and W58.

All paths start at the unit. Fib uses both possible final charges. The
two tensor examples use conjugate cups with opposite signs in the
antisymmetric case. These check morphism identities, never a uniform bound.
"""

from functools import lru_cache
import math
import unittest

try:
    import numpy as np
    from scipy.sparse import csr_matrix, eye, kron
except ImportError:
    np = None


@lru_cache(None)
def paths(n):
    if n == 0:
        return [(0,)]
    return [p + (b,) for p in paths(n - 1) for b in (0, 1) if p[-1] or b]


class Cups:
    def __init__(self, model):
        self.model = model
        self.d = (1 + math.sqrt(5)) / 2 if model == "Fib" else 2

    def unit(self, n):
        return eye(len(paths(n)) if self.model == "Fib" else 2**n, format="csr")

    def insert(self, n, pos):
        """One cup after pos of the n input strands, before the remainder."""
        if self.model != "Fib":
            b = np.array([1., 0, 0, 1]) if self.model == "real" else (
                (-1)**pos * np.array([0., 1, -1, 0]))
            return kron(kron(self.unit(pos), (b / math.sqrt(2))[:, None]),
                        self.unit(n - pos), format="csr")
        rank = {p: i for i, p in enumerate(paths(n + 2))}
        rows, cols, values = [], [], []
        for j, p in enumerate(paths(n)):
            a = p[pos]
            for b in (0, 1):
                if a or b:
                    rows.append(rank[p[:pos + 1] + (b, a) + p[pos + 1:]])
                    cols.append(j)
                    values.append(math.sqrt(self.d**(b - a - 1)))
        return csr_matrix((values, (rows, cols)), shape=(len(rank), len(paths(n))))

    def bond(self, n, pos):
        v = self.insert(n - 2, pos)
        return v @ v.T

    def derivative_map(self, j, prefix=0, suffix=0):
        """The F_j in the proof, with identity factors on both sides."""
        n = prefix + j + suffix
        boundary = self.insert(n, prefix + 1).T
        p = self.bond(n + 2, prefix)
        if j == 1:
            return boundary
        left = self.d * sum(self.bond(n, prefix + i) for i in range(j - 1))
        right = self.d * sum(self.bond(n + 2, prefix + 2 + i) for i in range(j - 1))
        derivative = boundary
        for _ in range(j - 1):
            derivative = left @ derivative - derivative @ right
        return boundary @ p + derivative @ (self.unit(n + 2) - p)

    def bend_last(self, j, prefix=0, suffix=0):
        stop = prefix + j + 1
        return self.derivative_map(j, prefix, suffix + 1) @ self.insert(stop + suffix, stop)


@unittest.skipIf(np is None, "NumPy and SciPy required")
class SeamDerivatives(unittest.TestCase):
    def test_triangular_map_and_last_cup(self):
        for model in ("Fib", "real", "antisymmetric"):
            c = Cups(model)
            for j in range(1, 6):
                with self.subTest(model=model, j=j):
                    bent = c.bend_last(j)
                    first, last = c.insert(j - 1, 0), c.insert(j - 1, j - 1)
                    np.testing.assert_allclose((bent @ first - last / c.d).toarray(),
                                               0, atol=1e-12)
                    # Fill the missing cup block isometrically before taking
                    # the smallest singular value on the whole space.
                    lower = ((c.unit(j + 1) - last @ last.T) @ bent
                             + last @ first.T)
                    singular = np.linalg.svd(lower.toarray(), compute_uv=False)
                    self.assertGreaterEqual(singular[-1], 1 / c.d - 1e-11)

    def test_full_bend_equals_product_of_single_bends(self):
        for model in ("Fib", "real", "antisymmetric"):
            c = Cups(model)
            k = 4 if model == "Fib" else 3
            # First build the rainbow and act by F_1, ..., F_k on its
            # upper half, destructively consuming two auxiliary legs each.
            full = c.unit(2 * k)
            for j in range(k):
                full = c.insert(2 * k + 2 * j, 2 * k + j) @ full
            for j in range(1, k + 1):
                full = c.derivative_map(j, 2 * (k - j), 2 * k - j) @ full
            factored = c.unit(2 * k)
            for j in range(1, k + 1):
                factored = c.bend_last(j, 2 * (k - j), j - 1) @ factored
            np.testing.assert_allclose(full.toarray(), factored.toarray(), atol=1e-12)
            self.assertGreater(np.linalg.svd(full.toarray(), compute_uv=False)[-1], 1e-7)

    def test_ordered_times(self):
        from scipy.linalg import expm

        # Compare two nested seam expectations directly with D(z) X_t D(z)*.
        c = Cups("antisymmetric")
        h = sum(2 * c.bond(3, i) for i in (0, 1)).toarray()
        h -= 3 * np.eye(8)
        b = c.insert(3, 1).T.toarray()
        rng = np.random.default_rng(59)
        r = rng.normal(size=(8, 8))
        x = r @ r.T
        s, u, t = .015, .034, .05

        def free(time, a):
            m = expm(time * h)
            return m @ a @ m

        def seam(a):
            return np.kron(np.eye(2) / 2, a[:4, :4] + a[4:, 4:])

        def bz(time):
            return expm(time * h) @ b @ np.kron(np.eye(4), expm(-time * h))

        expected = free(s, seam(free(u - s, seam(free(t - u, x)))))
        d = bz(s) @ np.kron(np.eye(4), bz(u))
        received = d @ np.kron(np.eye(16), free(t, x)) @ d.T
        np.testing.assert_allclose(received, expected, atol=1e-12)
        reversed_d = bz(u) @ np.kron(np.eye(4), bz(s))
        wrong = reversed_d @ np.kron(np.eye(16), free(t, x)) @ reversed_d.T
        self.assertGreater(np.linalg.norm(wrong - expected), 1e-3)

    def test_tail_conditioning_and_time_derivatives(self):
        c = Cups("real")
        # Fold a ring with three tensor factors on each side.
        h = sum(2 * c.bond(3, i) for i in (0, 1)).toarray()
        identity = np.eye(8)
        free = np.kron(h, identity) + np.kron(identity, h)

        def partials(x):
            left = np.kron(np.eye(2) / 2, x[:4, :4] + x[4:, 4:])
            right = np.kron(x[::2, ::2] + x[1::2, 1::2], np.eye(2) / 2)
            return 2 * (left + right)

        edge = np.column_stack([partials(e.reshape(8, 8)).ravel() for e in np.eye(64)])
        values, vectors = np.linalg.eigh(free + edge)
        vacuum = vectors[:, -1]
        x = vacuum.reshape(8, 8)
        if x.trace() < 0:
            x = -x
        self.assertGreater(np.linalg.eigvalsh(x)[0], 0)
        derivative = np.eye(64)
        applied = vacuum
        for _ in range(5):
            derivative = derivative @ edge + derivative @ free - free @ derivative
            applied = values[-1] * applied - free @ applied
            np.testing.assert_allclose(derivative @ vacuum, applied, atol=1e-9)

        # A two-strand event q and a noncommuting tail test p.
        p = np.kron(np.eye(4), np.diag([0., 1.]))
        q = c.bond(3, 0).toarray()
        ex = np.kron(np.eye(4) / 4, sum(x[i:i+2, i:i+2] for i in range(0, 8, 2)))
        y0 = p @ ex @ p
        y = y0 / np.linalg.norm(y0)
        self.assertGreater(np.linalg.norm(p @ x - x @ p), 1e-3)
        self.assertGreaterEqual(np.linalg.norm(y0), np.linalg.norm(p @ x)**2 / 16)
        self.assertAlmostEqual(np.trace(y @ q @ ex @ q), np.linalg.norm(y0) / 4)
        self.assertLessEqual(np.trace(y @ q @ x @ q), np.linalg.norm(p @ q @ x))


if __name__ == "__main__":
    unittest.main()
