"""Diagnostics for L3: the Fibonacci seam move as the A1 bend on puncture blocks."""

from importlib.util import find_spec
from math import sqrt
import unittest

from scripts.golden_chain import PHI, closed_paths
from scripts.golden_strings import _entry, move

DIM = {1: 1., 0: PHI}  # bit one is the unit, bit zero is tau


def seam_move(length):
    """T_tau of L3 item 3 in the orthonormal twisted path basis, seam d = tau."""
    import numpy as np

    paths = closed_paths(length + 1)
    rank = {p: i for i, p in enumerate(paths)}
    result = np.zeros((len(paths),) * 2)
    for col, p in enumerate(paths):
        a, b, c = p & 1, (p >> 1) & 1, p >> length
        for z in (0, 1):
            new = (p >> 1) | (z << length)
            if new in rank:
                result[rank[new], col] = (_entry(a, b, c, z)
                                          * sqrt(DIM[a] * DIM[z] / (DIM[b] * DIM[c])))
    return result, paths


def interior_bond(paths, site):
    """Vacuum projector on the height x_site, 0 < site < length, of twisted paths."""
    import numpy as np

    rank = {p: i for i, p in enumerate(paths)}
    result = np.zeros((len(paths),) * 2)
    for col, p in enumerate(paths):
        left, mid, right = (p >> (site - 1)) & 1, (p >> site) & 1, (p >> (site + 1)) & 1
        if left and right:
            result[col, col] = 1.
        elif not left and not right:
            result[col, col] = PHI**-2 if mid else PHI**-1
            result[rank[p ^ (1 << site)], col] = PHI**-1.5
    return result


def counts(length):
    unit, tau = 1, 0
    for _ in range(length):
        unit, tau = tau, unit + tau
    return unit, tau


@unittest.skipUnless(find_spec("numpy") and find_spec("scipy"), "NumPy and SciPy required")
class SeamMove(unittest.TestCase):
    def test_matches_script_and_is_unitary(self):
        import numpy as np

        for n in range(4, 9):
            t, _ = seam_move(n)
            np.testing.assert_allclose(t, move(n).toarray(), atol=1e-12)
            np.testing.assert_allclose(t.T @ t, np.eye(len(t)), atol=1e-12)

    def test_full_turn_multiplicities(self):
        import numpy as np

        for n in range(4, 9):
            t, _ = seam_move(n)
            p, q = counts(n)
            phases = np.linalg.eigvals(np.linalg.matrix_power(t, n))
            np.testing.assert_allclose(abs(phases), 1, atol=1e-9)
            k = np.round(np.angle(phases) * 5 / (2 * np.pi)).astype(int) % 5
            self.assertEqual([int((k == j).sum()) for j in range(5)], [p + q, 0, q, q, 0])

    def test_bonds_shift_left(self):
        import numpy as np

        for n in (5, 6, 7):
            t, paths = seam_move(n)
            for i in range(2, n):
                np.testing.assert_allclose(t @ interior_bond(paths, i) @ t.T,
                                           interior_bond(paths, i - 1), atol=1e-12)


if __name__ == "__main__":
    unittest.main()
