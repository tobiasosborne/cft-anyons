"""Finite checks for A31–A33 on Potts strips and small Cayley graphs."""
import itertools
import unittest

try:
    import numpy as np
except ImportError:
    np = None


def potts_ground(colours, length, field, edge, *, pinned):
    """Enumerate spin configurations in the physical colour basis."""
    sites = length - 1 if pinned else length
    words = np.array(list(itertools.product(range(colours), repeat=sites)))
    # The all-ones term changes one colour, including the diagonal.
    changes = np.count_nonzero(words[:, None, :] != words[None, :, :], axis=2)
    hamiltonian = -field * (changes == 1) - field * sites * np.eye(len(words))
    bonds = np.pad(words, ((0, 0), (1, 1))) if pinned else words
    equal = np.count_nonzero(bonds[:, :-1] == bonds[:, 1:], axis=1)
    hamiltonian[np.diag_indices(len(words))] -= colours * edge * equal
    return words, ground(hamiltonian)


def ground(hamiltonian):
    _, vectors = np.linalg.eigh(hamiltonian)
    return np.abs(vectors[:, 0])


def twist(words, omega, permutation):
    moved = words.copy()
    moved[:, :words.shape[1] // 2] = permutation[moved[:, :words.shape[1] // 2]]
    return omega @ omega[np.ravel_multi_index(moved.T, (len(permutation),) * words.shape[1])]


@unittest.skipIf(np is None, "requires NumPy")
class PottsBoundaryTests(unittest.TestCase):
    def test_partial_translation_matches_dual_pinned_centre(self):
        for colours, length in ((3, 4), (4, 4), (6, 2)):
            for field, edge in ((0.7, 1.4), (1.4, 0.7)):
                with self.subTest(colours=colours, length=length, field=field):
                    words, free = potts_ground(colours, length, field, edge, pinned=False)
                    expectations = []
                    for pinned_field, pinned_edge in ((edge, field), (field, edge)):
                        spins, pinned = potts_ground(
                            colours, length, pinned_field, pinned_edge, pinned=True
                        )
                        p_zero = np.linalg.norm(pinned[spins[:, length // 2 - 1] == 0]) ** 2
                        expectations.append((colours * p_zero - 1) / (colours - 1))
                    dual, unswapped = expectations
                    self.assertGreater(abs(dual - unswapped), 0.1)
                    for shift in range(1, colours):
                        translated = (np.arange(colours) + shift) % colours
                        self.assertAlmostEqual(twist(words, free, translated), dual, places=12)
                    identity = np.arange(colours)
                    self.assertGreater(twist(words, free, identity), dual)
                    if colours in (4, 6):
                        relabel = identity.copy()
                        relabel[[0, 1]] = relabel[[1, 0]]
                        involution = relabel[(relabel + colours // 2) % colours]
                        self.assertAlmostEqual(twist(words, free, involution), dual, places=12)
                        # One transposition and, for six colours, one 3-cycle.
                        for prime in ((2, 3) if colours == 6 else (2,)):
                            one_cycle = np.arange(colours)
                            one_cycle[:prime] = np.roll(one_cycle[:prime], 1)
                            self.assertGreater(twist(words, free, one_cycle), dual + 1e-5)

    def test_shrikhande_has_hamming_turn_and_non_hamming_neighbours(self):
        points = np.array(list(itertools.product(range(4), repeat=2)))
        generators = {(1, 0), (3, 0), (0, 1), (0, 3), (1, 1), (3, 3)}
        adjacency = np.array([
            [tuple((right - left) % 4) in generators for right in points]
            for left in points
        ], dtype=int)
        identity = np.eye(len(points), dtype=int)
        # Common-neighbour counts of H(2, 4), including all distance-two pairs.
        np.testing.assert_array_equal(adjacency @ adjacency, 4 * identity + 2)
        neighbours = np.flatnonzero(adjacency[0])
        local = adjacency[np.ix_(neighbours, neighbours)]
        np.testing.assert_array_equal(local.sum(axis=1), 2)
        self.assertEqual(np.trace(local @ local @ local), 0)  # H(2, 4) has two triangles here.
        levels, vectors = np.linalg.eigh((6 * identity - adjacency) / 4)
        np.testing.assert_allclose(levels, np.repeat([0, 1, 2], [1, 6, 9]), atol=1e-12)
        x = 0.37
        distance_two = 1 - identity - adjacency
        turned = (vectors * ((1 - x)**levels * (1 + 3*x)**(2 - levels))) @ vectors.T
        np.testing.assert_allclose(identity + x * adjacency + x*x * distance_two, turned, atol=1e-12)

    def test_d8_strips_match_spin_factors_in_both_cube_geometries(self):
        from tests.test_cube_selection import G, graph_distance, mul

        field, edge = 0.7, 1.4
        _, pinned_spin = potts_ground(2, 2, field, edge, pinned=True)
        _, free_spin = potts_ground(2, 2, field, edge, pinned=False)
        free_spin = free_spin.reshape(2, 2)
        density = free_spin @ free_spin.T
        flip = 2 * density[0, 1]
        for generators, swap, axes in (((1, 3, 4), 4, (1, 0, 2)),
                                       ((4, 5, 6), 5, (2, 1, 0))):
            with self.subTest(generators=generators):
                distance = np.array(graph_distance(generators))
                bits = (distance[:, generators] < distance[:, :1]).astype(int)
                self.assertEqual(len(set(map(tuple, bits))), 8)
                np.testing.assert_array_equal(
                    distance, np.count_nonzero(bits[:, None] != bits[None, :], axis=2)
                )
                onsite = -field * (distance == 1)
                pinned = ground(onsite + np.diag(4 * edge * distance[0]))
                self.assertAlmostEqual(pinned[0] ** 2, pinned_spin[0] ** 6, places=12)

                free = ground(
                    np.kron(onsite, np.eye(8)) + np.kron(np.eye(8), onsite)
                    + np.diag(2 * edge * distance.ravel())
                ).reshape(8, 8)
                tensor = np.prod(free_spin[bits[:, None], bits[None, :]], axis=2)
                np.testing.assert_allclose(free, tensor, atol=1e-12)
                rotation = [mul(2, g) for g in G]
                self.assertAlmostEqual(np.sum(free * free[rotation]), flip**2, places=12)

                reflection = [mul(swap, g) for g in G]
                np.testing.assert_array_equal(
                    bits[reflection] ^ bits[reflection[0]], bits[:, axes]
                )
                # The two exchanged factors test the purity of the one-spin density.
                self.assertAlmostEqual(
                    np.sum(free * free[reflection]), flip * np.trace(density @ density), places=12
                )
