"""Finite diagnostics of the two ways of using a Fibonacci line."""

from importlib.util import find_spec
import unittest

from scripts.golden_chain import GoldenChain, PHI, fusion_dimensions
from scripts.golden_strings import _entry, junction, loop, move, segment
from scripts.golden_wavelet import JOINT_24, Sweep, cup_insertion


@unittest.skipUnless(find_spec("numpy") and find_spec("scipy"), "NumPy and SciPy required")
class FibonacciLines(unittest.TestCase):
    def test_loop_fusion_and_disk(self):
        import numpy as np

        for n in (4, 6, 8, 10):
            ring = GoldenChain(n)
            y = loop(ring)
            unit = np.eye(len(y))
            np.testing.assert_allclose(y.T, y, atol=1e-12)
            np.testing.assert_allclose(y @ y, unit + y, atol=1e-12)
            disk = (y + unit / PHI) / np.sqrt(5.)
            np.testing.assert_allclose(disk @ disk, disk, atol=1e-12)
            self.assertAlmostEqual(disk.trace(), fusion_dimensions(n)[1])
            for i in range(n):
                p = ring.bond(i)
                np.testing.assert_allclose(y @ p, p @ y, atol=1e-12)
            _, states = np.linalg.eigh(ring.hamiltonian().toarray())
            np.testing.assert_allclose(disk @ states[:, 0], states[:, 0], atol=1e-11)

    def test_move_and_cut(self):
        import numpy as np

        ring = GoldenChain(6)
        shift = move(6)
        np.testing.assert_allclose((shift.T @ shift).toarray(), np.eye(shift.shape[0]), atol=1e-12)
        emit = junction(ring, 0)
        np.testing.assert_allclose((emit.T @ emit).toarray(), np.diag((ring.paths & 1) == 0))
        for end in range(1, 6):
            # Direct contraction with the two junctions pinned to tau.
            direct = np.zeros((len(ring.paths),) * 2)
            heights = [[(int(p) >> i) & 1 for i in range(6)] for p in ring.paths]
            for i, y in enumerate(heights):
                for j, x in enumerate(heights):
                    if x[0] or y[0] or x[end] or x[end:] != y[end:]:
                        continue
                    direct[i, j] = np.prod([_entry(x[t], x[t+1], y[t], y[t+1])
                                            for t in range(end)])
            np.testing.assert_allclose(direct, segment(ring, 0, end), atol=1e-12)
        # A pinned tube around the circle still has a junction.
        self.assertGreater(np.linalg.norm((emit.T @ (shift**6) @ emit).toarray() - loop(ring)), 1.)

    def test_move_normalisation(self):
        from itertools import product

        for a, b, c, z in product(range(2), repeat=4):
            if a*b or c*z or a*c or b*z:
                continue
            dims = (PHI, 1.)
            ratio = (dims[a]*dims[z]/(dims[b]*dims[c]))**.5
            self.assertAlmostEqual(_entry(b, z, a, c), ratio*_entry(a, b, c, z))

    def test_junction_blocks_and_boundary_fusion(self):
        import numpy as np

        for n in (4, 6, 8, 10):
            ring = GoldenChain(n)
            line = loop(ring)
            shift = move(n)
            for gap in (0, n-1):
                emit = junction(ring, gap)
                one = np.diag(((ring.paths >> gap) & 1).astype(float))
                tau = np.eye(len(one)) - one
                phi = tau @ line @ one
                pinned = (emit.T @ (shift**n) @ emit).toarray()
                q = phi @ phi.T
                np.testing.assert_allclose(one @ line @ one, 0, atol=1e-12)
                np.testing.assert_allclose(phi.T @ phi, one, atol=1e-12)
                np.testing.assert_allclose(tau @ line @ tau, pinned, atol=1e-12)
                np.testing.assert_allclose(pinned, q - (tau-q)/PHI, atol=1e-12)
                for j in range(n):
                    if j != gap:
                        bond = ring.bond(j)
                        np.testing.assert_allclose(bond @ phi, phi @ bond, atol=1e-12)

    def test_strips_through_one_step(self):
        import numpy as np

        for n in (4, 6):
            old, new = GoldenChain(n), GoldenChain(2*n)
            left, right = loop(old), loop(new)
            j, sweep = cup_insertion(old, new).toarray(), Sweep(new)
            raw = sweep.apply(j, JOINT_24)
            for i in range(n):
                anchor = 4*(i//2)+i%2
                p = np.diag((old.paths >> i) & 1)
                r = np.diag((new.paths >> anchor) & 1)
                self.assertGreater(np.linalg.norm(raw @ p - r @ raw, 2), .2)
                strip = sweep.apply(j, JOINT_24, cut=anchor)
                np.testing.assert_allclose(strip @ p, r @ strip, atol=1e-12)
                np.testing.assert_allclose(strip @ left, right @ strip, atol=1e-12)
                np.testing.assert_allclose(sweep.adjoint(strip, JOINT_24, cut=anchor),
                                           j, atol=1e-12)

    def test_endpoint_commutators_and_charge(self):
        import numpy as np

        ring = GoldenChain(8)
        y = loop(ring)
        _, vectors = np.linalg.eigh(ring.hamiltonian().toarray())
        omega = vectors[:, 0]
        for start in (0, 3, 6):
            op = segment(ring, start, 4)
            for i in range(8):
                p = ring.bond(i)
                norm = np.linalg.norm(p @ op - op @ p)
                if i in (start, (start + 4) % 8):
                    self.assertGreater(norm, .1)
                else:
                    self.assertLess(norm, 1.e-11)
            pair = op @ omega
            other = (PHI * pair - y @ pair) / np.sqrt(5.)
            self.assertAlmostEqual(other @ other, .172858453064, places=10)
        with self.assertRaises(ValueError):
            segment(ring, 0, 8)

    def test_fine_graining_including_wrapping_strings(self):
        import numpy as np

        for n in (4, 6):
            coarse, fine = GoldenChain(n), GoldenChain(2*n)
            embedding = cup_insertion(coarse, fine).toarray()
            sweep = Sweep(fine)
            refined = sweep.apply(embedding, JOINT_24)
            np.testing.assert_allclose(loop(fine) @ refined, refined @ loop(coarse), atol=1.e-12)

            def anchor(i):
                return 4 * (i // 2) + i % 2

            for start in range(n):
                for length in range(1, n):
                    old = segment(coarse, start, length)
                    new = segment(fine, anchor(start), anchor(start+length) - anchor(start))
                    np.testing.assert_allclose(new @ embedding, embedding @ old, atol=1.e-12)
                    dressed = sweep.apply(new @ sweep.adjoint(refined, JOINT_24), JOINT_24)
                    np.testing.assert_allclose(dressed, refined @ old, atol=1.e-12)
