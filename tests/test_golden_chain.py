"""Small finite checks of the Fibonacci path Hamiltonian and spectral probes."""

import unittest
from importlib.util import find_spec

from scripts.golden_chain import PHI, GoldenChain, closed_paths, diagnose, fusion_dimensions, probe_level


class TestPathCounts(unittest.TestCase):
    def test_closed_paths_and_total_unit_have_distinct_dimensions(self):
        for length, expected in ((4, (7, 2)), (6, (18, 5)), (8, (47, 13)), (10, (123, 34))):
            with self.subTest(length=length):
                paths = closed_paths(length)
                self.assertEqual(len(set(paths)), expected[0])
                self.assertEqual(sum(bool(path & 1) for path in paths), expected[1])
                self.assertEqual(fusion_dimensions(length), expected)
                for path in paths:
                    shifted = (path >> 1) | ((path & 1) << (length - 1))
                    self.assertFalse(path & shifted)


@unittest.skipUnless(find_spec("numpy") and find_spec("scipy"), "NumPy and SciPy required")
class TestGoldenChain(unittest.TestCase):
    def test_temperley_lieb_and_seam_rotation(self):
        import numpy as np

        length = 6
        chain = GoldenChain(length)
        bonds = [chain.bond(site).toarray() for site in range(length)]
        rotated = ((chain.paths << 1) & ((1 << length) - 1)) | (chain.paths >> (length - 1))
        permutation = np.searchsorted(chain.paths, rotated)
        for site, bond in enumerate(bonds):
            with self.subTest(site=site):
                np.testing.assert_allclose(bond.T, bond, atol=1e-12)
                np.testing.assert_allclose(bond @ bond, bond, atol=1e-12)
                for step in (1, -1):
                    np.testing.assert_allclose(bond @ bonds[(site + step) % length] @ bond,
                                               bond / PHI**2, atol=1e-12)
                for step in range(2, length - 1):
                    other = bonds[(site + step) % length]
                    np.testing.assert_allclose(bond @ other, other @ bond, atol=1e-12)
                following = bonds[(site + 1) % length]
                np.testing.assert_allclose(following[np.ix_(permutation, permutation)], bond, atol=1e-12)
        np.testing.assert_allclose(chain.hamiltonian().toarray(), -sum(bonds), atol=1e-12)
        # Fixing the cut label to 1 gives the total-unit dimension.
        # The full periodic seam bond mixes the two cut labels.
        zero = np.searchsorted(chain.paths, 0)
        one = np.searchsorted(chain.paths, 1)
        self.assertAlmostEqual(bonds[0][one, zero], PHI**-1.5)

    def test_probe_weight_uses_the_whole_degenerate_eigenspace(self):
        import numpy as np

        energies = np.array([0., 1., 1., 2.])
        probe = np.array([0., 3., 4., 1.])
        eigenbasis = np.eye(4)
        mixed = eigenbasis.copy()
        mixed[1:3, 1:3] = np.array([[3., -4.], [4., 3.]]) / 5
        for vectors in (eigenbasis, mixed):
            result = probe_level(energies, vectors, probe)
            self.assertEqual(result.multiplicity, 2)
            self.assertAlmostEqual(result.gap, 1.)
            self.assertAlmostEqual(result.weight, 25.)
        self.assertIsNone(probe_level(energies[:2], eigenbasis[:, :2], probe))

    def test_small_ring_has_distinct_resolved_probe_gaps(self):
        result = diagnose(8)
        self.assertAlmostEqual(result.ground_energy, -6.196346083, places=7)
        self.assertAlmostEqual(result.first_gap, 0.1103878, places=6)
        self.assertAlmostEqual(result.staggered.gap, 1.2801363, places=6)
        self.assertGreater(result.local_amplitude, 0)
        self.assertEqual(result.spin_two.multiplicity, 2)


if __name__ == "__main__":
    unittest.main()
