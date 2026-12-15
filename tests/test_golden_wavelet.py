"""Finite checks of the local golden-chain wavelet and its gradient."""

import unittest
from importlib.util import find_spec

from scripts.golden_chain import GoldenChain
from scripts.golden_wavelet import (JOINT_24, R, Sweep, compare, cup_insertion, image_weight,
                                    low_states, ring_pair)


@unittest.skipUnless(find_spec("numpy") and find_spec("scipy"), "NumPy and SciPy required")
class TestGoldenWavelet(unittest.TestCase):
    def test_cup_isometry_and_seam(self):
        import numpy as np

        coarse, fine = GoldenChain(4), GoldenChain(8)
        insertion = cup_insertion(coarse, fine).toarray()
        np.testing.assert_allclose(insertion.T @ insertion, np.eye(len(coarse.paths)), atol=1e-12)
        image = np.eye(len(fine.paths))
        for site in range(3, fine.length, 4):
            np.testing.assert_allclose(fine.bond(site) @ insertion, insertion, atol=1e-12)
            image = fine.bond(site) @ image
        np.testing.assert_allclose(insertion @ insertion.T, image, atol=1e-12)

        def rotation(chain, shift):
            moved = (chain.paths << shift) & ((1 << chain.length) - 1)
            moved |= chain.paths >> (chain.length - shift)
            return np.searchsorted(chain.paths, moved)

        np.testing.assert_allclose(insertion[np.ix_(rotation(fine, 4), rotation(coarse, 2))],
                                   insertion, atol=1e-12)

    def test_compressed_bonds(self):
        import numpy as np

        coarse, fine = GoldenChain(6), GoldenChain(12)
        j = cup_insertion(coarse, fine)
        unit = np.eye(len(coarse.paths))
        for i in range(fine.length):
            observed = (j.T @ fine.bond(i) @ j).toarray()
            if i % 4 == 1:
                target = coarse.bond(i // 2 + 1).toarray()
            else:
                target = (1 if i % 4 == 3 else R**2) * unit
            np.testing.assert_allclose(observed, target, atol=1e-12)

    def test_replay_joint_fit(self):
        import numpy as np

        self.assertEqual(len(JOINT_24), 24)
        observed = compare(8, *ring_pair(8, 24), JOINT_24)
        np.testing.assert_allclose(observed, (.99982529, .99957825, .61441519, .76870150,
                                              .81314097, .55104835), atol=1e-7)

    def test_best_image_weight(self):
        import numpy as np

        insertion, sweep, coarse, fine = ring_pair(4, 20)
        angles = (.14, -.23, .36, -.41, .02)
        columns = sweep.apply(insertion.toarray(), angles)
        best = image_weight(insertion, sweep, fine, angles)
        self.assertAlmostEqual(best, np.linalg.norm(columns.T @ fine.ground)**2)
        self.assertGreaterEqual(best, abs(fine.ground @ (columns @ coarse.ground))**2 - 1e-12)
        self.assertLessEqual(best, 1 + 1e-12)
        np.testing.assert_allclose(sweep.adjoint(columns, angles), insertion.toarray(), atol=1e-12)

    def test_skew_generator_and_unitary_layer(self):
        import numpy as np

        chain = GoldenChain(8)
        sweep = Sweep(chain)
        test = np.random.default_rng(42).standard_normal(len(chain.paths))
        for residue in range(4):
            for generator, square in sweep.layers[residue]:
                np.testing.assert_allclose((square @ generator + generator).toarray(), 0, atol=1e-12)
                np.testing.assert_allclose((generator + generator.T).toarray(), 0, atol=1e-12)
            moved = sweep.rotate(test, .24, residue)
            np.testing.assert_allclose(sweep.rotate(moved, -.24, residue), test, atol=1e-12)

    def test_gradient_and_staggered_projection(self):
        import numpy as np

        coarse, fine = GoldenChain(4), GoldenChain(8)
        sweep = Sweep(fine)
        target = low_states(fine)
        np.testing.assert_allclose(target.staggered_band @ (target.staggered_band.T @ target.staggered),
                                   target.staggered, atol=1e-12)
        self.assertAlmostEqual(np.linalg.norm(target.staggered), 1.)
        source = cup_insertion(coarse, fine) @ low_states(coarse).ground
        angles = np.array([.22, -.31, .06, -.15, .12])
        loss, gradient = sweep.loss_gradient(angles, source, target.ground)
        self.assertAlmostEqual(loss, -(target.ground @ sweep.apply(source, angles))**2)
        steps = np.eye(len(angles)) * 1e-5
        differences = [
            (sweep.loss_gradient(angles + step, source, target.ground)[0]
             - sweep.loss_gradient(angles - step, source, target.ground)[0]) / 2e-5
            for step in steps
        ]
        np.testing.assert_allclose(gradient, differences, atol=1e-8)

    def test_energy_gradient_and_signed_matrix_element(self):
        import numpy as np

        pair = ring_pair(6, 20)
        insertion, sweep, coarse, fine = pair
        initial = insertion @ coarse.staggered
        angles = np.array([-.31, .07, .19, -.04])

        def loss(x):
            return sweep.loss_gradient(
                x, initial, fine.staggered_band, hamiltonian=fine.hamiltonian,
                energy=fine.ground_energy + fine.staggered_gap, scale=fine.staggered_gap)

        value, gradient = loss(angles)
        steps = np.eye(len(angles)) * 1e-5
        differences = [(loss(angles + d)[0] - loss(angles - d)[0]) / 2e-5 for d in steps]
        np.testing.assert_allclose(gradient, differences, rtol=1e-7, atol=1e-8)
        _, weight, _, error, stress, _ = compare(6, *pair, angles)
        self.assertAlmostEqual(value, -weight + (error / (12 * fine.staggered_gap))**2)
        self.assertTrue(0 <= stress <= 1 + 1e-12)
        self.assertAlmostEqual(compare(6, *pair, ())[-1], 0.25, places=10)


if __name__ == "__main__":
    unittest.main()
