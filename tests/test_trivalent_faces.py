"""Exact local checks for A94 and A95 in the real Haagerup gauge."""
import unittest
from itertools import combinations, product

from scripts import haagerup_overlap as h


rho = h.R[0]
channels = (0,) + h.R
X = (h.x, h.y, h.z)


def face_entry(u, p, v, new, eigenvalues):
    """Act on the middle of u,p,v by a diagonal sum of fusion channels."""
    return sum((t * h.f(u, rho, rho, v, p, q) * h.f(u, rho, rho, v, new, q)
                for t, q in zip(eigenvalues, channels)), h.ZERO)


def turn(eigenvalues):
    roots = (h.ONE, h.U, h.U, h.U)
    inverse = (h.ONE,) + (h.U * h.INV,) * 3
    return tuple(
        inverse[i] * sum((t * r * h.f(rho, rho, rho, rho, p, q)
                          for t, r, q in zip(eigenvalues, roots, channels)), h.ZERO)
        for i, p in enumerate(channels)
    )


class TrivalentFaces(unittest.TestCase):
    def test_quarter_turn(self):
        identity = (h.ONE,) * 4
        cup = (h.D, h.ZERO, h.ZERO, h.ZERO)
        merger = (h.ZERO, h.ONE, h.ZERO, h.ZERO)
        rotated = (h.ONE,) + X
        for left, right in ((identity, cup), (merger, rotated)):
            self.assertEqual(turn(left), right)
            self.assertEqual(turn(right), left)
        self.assertEqual(h.D * rotated[1], (-7 - h.S) / 6)

    def test_all_changes(self):
        # Test each non-scalar coefficient separately by linearity.
        for a, b, c in ((h.ONE, h.ZERO, h.ZERO), (h.ZERO, h.ONE, h.ZERO),
                        (h.ZERO, h.ZERO, h.ONE)):
            t = (a * h.D - c,) + tuple(-b * int(i == 0) - c * X[i] for i in range(3))
            C = turn(t)[1:]
            k = (-h.w * (b*h.z + c*h.y), -h.y*h.z * (b + c),
                 -h.w * (b*h.y + c*h.z))
            self.assertEqual(sum(k, h.ZERO), h.ZERO)
            for u, v in product(h.ALL, repeat=2):
                middle = [p for p in h.fusion(u, rho) if v in h.fusion(p, rho)]
                for p, new in combinations(middle, 2):
                    self.assertIn(u, h.R)
                    self.assertIn(v, h.R)
                    actual = face_entry(u, p, v, new, t)
                    if p in h.G:
                        self.assertEqual(u, v)
                        self.assertEqual(h.U * actual, C[(new-u) % 3])
                        continue
                    missing, = set(h.R) - {p, new}
                    m = (missing-u) % 3
                    if u != v:
                        expected = k[(1-(v-u)-m) % 3]
                    else:
                        expected = (h.w*h.w*C[m] + h.y*h.y*C[(m+1) % 3]
                                    + h.z*h.z*C[(m+2) % 3])
                    self.assertEqual(actual, expected)

    def test_negative_square_survives_cup(self):
        r, s, t = h.R
        paths = ((r, r, s, t), (r, s, s, t), (r, s, t, t), (r, r, t, t))
        value = h.ONE
        for before, after in zip(paths, paths[1:] + paths[:1]):
            i, = (i for i in range(4) if before[i] != after[i])
            args = (*before[i-1:i+2], after[i])
            self.assertEqual(face_entry(*args, (h.D, h.ZERO, h.ZERO, h.ZERO)), h.ZERO)
            value *= face_entry(*args, (h.ZERO, h.ONE, h.ZERO, h.ZERO))
        self.assertEqual(value, (h.y*h.z)*(h.y*h.z)*(h.z*h.w)*(h.y*h.w))
        # yz = (2 - sqrt(13))/9 is negative in the physical embedding.
        self.assertEqual(h.y * h.z, (2 - h.S) / 9)
        self.assertEqual(value, h.x * h.x * h.x * h.w * h.w / 27)


if __name__ == "__main__":
    unittest.main()
