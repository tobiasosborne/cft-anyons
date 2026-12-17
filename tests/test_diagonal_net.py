"""Finite checks for the diagonal extension and the Haagerup character.

Rep(S3) tests the normalisation of the canonical algebra object. Its
symmetric braiding does not test the DHR realisation or the analytic limit.
"""
from collections import Counter
from fractions import Fraction as F
import math
import unittest

import numpy as np


def s3_frames():
    """The trivial, sign and plane representations. Rows use product order."""
    eye = np.eye(2)
    j = np.array([[0, -1], [1, 0]])
    r = np.array([[-1, -math.sqrt(3)], [math.sqrt(3), -1]])/2
    reps = ((np.eye(1), np.eye(1)), (np.eye(1), -np.eye(1)),
            (r, np.diag([1, -1])))
    frames = {(0, i, i): np.eye(d) for i, d in enumerate((1, 1, 2))}
    frames.update({(i, 0, i): np.eye(d) for i, d in enumerate((1, 1, 2))})
    frames.update({(1, 1, 0): np.eye(1), (2, 1, 2): j, (1, 2, 2): j,
                   (2, 2, 0): eye.reshape(4, 1)/math.sqrt(2),
                   (2, 2, 1): j.reshape(4, 1)/math.sqrt(2),
                   (2, 2, 2): np.array([[1, 0], [0, -1], [0, -1], [-1, 0]])/math.sqrt(2)})
    return reps, frames


def canonical(frames, seed=None, conjugate=True):
    """x maps the six-dimensional sum into its tensor square, w into the unit."""
    dims = [1, 1, 2]
    d = math.sqrt(sum(x**2 for x in dims))
    t = [np.eye(6)[:, sl] for sl in (slice(0, 1), slice(1, 2), slice(2, 6))]
    x = np.zeros((36, 6), complex)
    rng = np.random.default_rng(seed)
    for (i, j, k), f in frames.items():
        if seed is not None:
            f = np.exp(2j*np.pi*rng.random())*f
        # Interleave the two chiral frames in i,bar i,j,bar j order.
        pair = np.einsum("abc,def->adbecf", f.reshape(dims[i], dims[j], dims[k]),
                         (f.conj() if conjugate else f).reshape(dims[i], dims[j], dims[k]))
        pair = pair.reshape((dims[i]*dims[j])**2, dims[k]**2)
        x += math.sqrt(dims[i]*dims[j]/(dims[k]*d))*np.kron(t[i], t[j])@pair@t[k].T
    return d, math.sqrt(d)*t[0], x, t


class CanonicalAlgebra(unittest.TestCase):
    def test_isometry_frames(self):
        reps, frames = s3_frames()
        for (i, j, k), f in frames.items():
            np.testing.assert_allclose(f.T@f, np.eye(f.shape[1]), atol=1e-14)
            for x, y, z in zip(reps[i], reps[j], reps[k]):
                np.testing.assert_allclose(np.kron(x, y)@f, f@z, atol=1e-14)

    def test_special_frobenius_and_unit(self):
        _, frames = s3_frames()
        d, w, x, _ = canonical(frames)
        identity, adj = np.eye(6), x.conj().T
        close = lambda a, b: np.testing.assert_allclose(a, b, atol=1e-14)
        close(adj@x, d*identity)
        close(w.T@w, [[d]])
        close(np.kron(w.T, identity)@x, identity)
        close(np.kron(identity, w.T)@x, identity)
        close(np.kron(x, identity)@x, np.kron(identity, x)@x)
        close(np.kron(identity, adj)@np.kron(x, identity), x@adj)
        close(x.reshape(6, 6, 6).swapaxes(0, 1).reshape(36, 6), x)

    def test_frame_independence_needs_conjugation(self):
        _, frames = s3_frames()
        x = canonical(frames)[2]
        np.testing.assert_allclose(canonical(frames, 7)[2], x, atol=1e-14)
        self.assertGreater(np.linalg.norm(canonical(frames, 7, False)[2]-x), 1)

    def test_charge_insertion_and_middle_projection(self):
        _, frames = s3_frames()
        d, _, x, t = canonical(frames)
        v = t[0]
        for sector in (1, 2):
            col = t[sector][:, :1]
            c = math.sqrt(d)*x.conj().T@np.kron(np.eye(6), col)
            np.testing.assert_allclose(c@v, col, atol=1e-14)
            np.testing.assert_allclose(v.T@c.conj().T@c@v, [[1]], atol=1e-14)
            np.testing.assert_allclose(v.T@c.conj().T@v@v.T@c@v, [[0]], atol=1e-14)


class HaagerupSpectrum(unittest.TestCase):
    @staticmethod
    def nonvacuum_tops():
        # HJ4 top data, leaving the equal-character pair unordered.
        tops = [(1, 80), (1, 81), (1, 81), (F(1, 3), 3), (F(2, 3), 27)]
        tops.extend((F(n, 13), dim) for n, dim in zip((6, 11, 15, 5, 7, 8),
                                                    (7, 42, 119, 5, 13, 14)))
        return tops

    def test_one_arc_image_dimensions(self):
        # L21′. The vacuum block includes *both* weight-one descendants.
        # The assertion checks the arithmetic, assuming local interpolation.
        for energy, states, full, subnet in ((F(2, 3), 10, 100, 82),
                                             (1, 96, 9216, 3276)):
            blocks = [1 + (2*6 if energy >= 1 else 0)]
            blocks.extend(d*d for h, d in self.nonvacuum_tops() if 2*h <= energy)
            self.assertEqual(sum(blocks), states)
            self.assertEqual(sum(blocks)**2, full)
            self.assertEqual(sum(w*w for w in blocks), subnet)

    def test_low_joint_characters(self):
        # Omitted descendants cannot reach energy <=1 or energy exactly 2,
        # by their fractional energy modulo the integers.
        tops = self.nonvacuum_tops()
        self.assertEqual(1+sum(d*d for h, d in tops), 36625)

        def product(left, right):
            table = Counter()
            for a, l in left:
                for b, r in right:
                    table[(a+b, a-b)] += l*r
            return table

        vacuum = list(enumerate((1, 6, 120)))
        diag = product(vacuum, vacuum)
        for top in tops:
            diag.update(product([top], [top]))
        self.assertEqual({k: d for k, d in diag.items() if k[0] <= 1}, {
            (0, 0): 1, (F(2, 3), 0): 9, (F(10, 13), 0): 25,
            (F(12, 13), 0): 49, (1, 1): 6, (1, -1): 6})
        self.assertEqual({p: d for (e, p), d in diag.items() if e == 2},
                         {-2: 120, 0: 19558, 2: 120})
        opposite = product(vacuum[:2], [(0, 1), (1, 8+4*math.comb(8, 2)+2**7)])
        self.assertEqual({k: d for k, d in opposite.items() if k[0] <= 1},
                         {(0, 0): 1, (1, 1): 6, (1, -1): 248})


if __name__ == "__main__":
    unittest.main()
