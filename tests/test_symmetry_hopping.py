"""Finite diagnostics for flavour hopping on neutral Rep(G) rings."""

import itertools
import unittest
from functools import reduce

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None


TOL = 1e-10
NAMES = ("D8", "Q8")  # The dihedral and quaternion groups of order eight.


def group(name):
    if name == "D8":
        r, s = np.array([[0, -1], [1, 0]]), np.diag([1, -1])
    else:
        r, s = np.diag([1j, -1j]), np.array([[0, 1], [-1, 0]])
    return tuple(np.linalg.matrix_power(r, k) @ f
                 for k in range(4) for f in (np.eye(2), s))


def tensor_power(a, n):
    return reduce(np.kron, [a] * n)


def site_action(g):
    # Site basis: empty, flavour 0, flavour 1, both in that order.
    action = np.eye(4, dtype=complex)
    action[1:3, 1:3] = g
    action[3, 3] = np.linalg.det(g)
    return action


def hopping_bond():
    a0 = np.zeros((4, 4))
    a1 = np.zeros((4, 4))
    a0[0, 1] = a0[2, 3] = a1[0, 2] = 1
    a1[1, 3] = -1
    parity = np.diag([1, -1, -1, 1])
    move = sum(np.kron(a.T @ parity, a) for a in (a0, a1))
    return -move - move.T


def occupations(word):
    return tuple(2 * site + a for site, mask in enumerate(word)
                 for a in range(2) if mask & (1 << a))


def signed_shift(occupied, n, seam):
    """Exterior action of a one-particle shift, in ordered occupied slots."""
    moved = tuple((mode + 2) % (2 * n) for mode in occupied)
    inversions = sum(a > b for a, b in itertools.combinations(moved, 2))
    crossings = sum(mode >= 2 * n - 2 for mode in occupied)
    return tuple(sorted(moved)), (-1) ** inversions * seam ** crossings


def lift_hopping(h, basis):
    """Apply c†_target c_source using signs in the full ordered wedge."""
    index = {occupied: i for i, occupied in enumerate(basis)}
    lifted = np.zeros((len(basis), len(basis)))
    for column, occupied in enumerate(basis):
        for source in occupied:
            for target in np.flatnonzero(h[:, source]):
                if target not in occupied:
                    low, high = sorted((source, target))
                    crossed = sum(low < mode < high for mode in occupied)
                    moved = tuple(sorted(set(occupied) - {source} | {target}))
                    lifted[index[moved], column] += (-1) ** crossed * h[target, source]
    return lifted


def slater(columns, basis):
    degree = columns.shape[1]
    return np.array([np.linalg.det(columns[list(occupied)]) if len(occupied) == degree else 0
                     for occupied in basis])


def wedge_square_character(g):
    return (np.trace(g) ** 2 - np.trace(g @ g)) / 2


@unittest.skipIf(np is None, "NumPy not installed")
class SymmetryHopping(unittest.TestCase):
    def test_group_input_and_fusion(self):
        for name, indicator in zip(NAMES, (1, -1)):
            with self.subTest(group=name):
                matrices = group(name)
                self.assertEqual(len({tuple(g.flat) for g in matrices}), 8)
                for g in matrices:
                    np.testing.assert_allclose(g.conj().T @ g, np.eye(2), atol=TOL)
                np.testing.assert_array_equal(matrices[4], -np.eye(2))
                character = np.array([np.trace(g) for g in matrices])
                self.assertAlmostEqual(np.mean(abs(character) ** 2), 1)
                self.assertAlmostEqual(np.mean([np.trace(g @ g) for g in matrices]), indicator)
                # The four characters of the quotient by the central involution.
                linear = np.array([[a ** k * b ** j for k in range(4) for j in range(2)]
                                   for a, b in itertools.product((1, -1), repeat=2)])
                np.testing.assert_allclose(character ** 2, linear.sum(axis=0), atol=TOL)
                np.testing.assert_allclose(linear * character, np.tile(character, (4, 1)), atol=TOL)
                determinants = [np.linalg.det(g) for g in matrices]
                want = linear[1] if name == "D8" else linear[0]
                np.testing.assert_allclose(determinants, want, atol=TOL)

    def test_site_rotation_and_local_hopping(self):
        n = 4
        words = list(itertools.product(range(4), repeat=n))
        basis = list(map(occupations, words))
        index = {word: i for i, word in enumerate(words)}
        # Column i maps to the row for the site word with its last site first.
        rotation = np.eye(len(words))[:, [index[word[-1:] + word[:-1]] for word in words]]
        wedge_index = {occupied: i for i, occupied in enumerate(basis)}
        odd_mismatch = False
        for i, occupied in enumerate(basis):
            moved, sign = signed_shift(occupied, n, -1)
            if len(occupied) % 2 == 0:
                self.assertEqual(rotation[wedge_index[moved], i], sign)
            else:
                odd_mismatch |= sign != rotation[wedge_index[moved], i]
        self.assertTrue(odd_mismatch)

        local = hopping_bond()
        bond = np.kron(local, np.eye(4 ** (n - 2)))
        bonds = []
        for _ in range(n):
            bonds.append(bond)
            bond = rotation @ bond @ rotation.T
        hamiltonian = sum(bonds)
        np.testing.assert_allclose(bonds[0] @ bonds[2], bonds[2] @ bonds[0], atol=TOL)
        np.testing.assert_allclose(rotation @ hamiltonian, hamiltonian @ rotation, atol=TOL)
        shift = np.roll(np.eye(n), 1, axis=0)
        h_periodic = -shift - shift.T
        shift[0, -1] = -1
        h_anti = -shift - shift.T
        anti = lift_hopping(np.kron(h_anti, np.eye(2)), basis)
        periodic = lift_hopping(np.kron(h_periodic, np.eye(2)), basis)
        even = [i for i, occupied in enumerate(basis) if len(occupied) % 2 == 0]
        odd = [i for i, occupied in enumerate(basis) if len(occupied) % 2 == 1]
        np.testing.assert_allclose(hamiltonian[:, even], anti[:, even], atol=TOL)

        momenta = np.arange(-3, 4, 2) * np.pi / 4
        orbitals = np.kron(np.exp(1j * np.outer(np.arange(n), momenta)) / np.sqrt(n), np.eye(2))
        filled = {2, 3, 4, 5}
        sea = slater(orbitals[:, sorted(filled)], basis)
        first_shell = {pair: slater(orbitals[:, sorted(filled.symmetric_difference(pair))], basis)
                       for pair in itertools.combinations(range(2 * n), 2)}
        e0, gap = -4 * np.sqrt(2), 2 * np.sqrt(2)
        np.testing.assert_allclose(rotation @ sea, sea, atol=TOL)
        np.testing.assert_allclose(hamiltonian @ sea, e0 * sea, atol=TOL)
        for name, dim, chiral_dim, first_dim in zip(NAMES, (36, 44), (1, 3), (6, 10)):
            with self.subTest(group=name):
                actions = [site_action(g) for g in group(name)]
                for action in actions:
                    pair_action = np.kron(action, action)
                    np.testing.assert_allclose(local @ pair_action, pair_action @ local, atol=TOL)
                neutral = np.mean([tensor_power(action, n) for action in actions], axis=0)
                np.testing.assert_allclose(neutral[:, odd], 0, atol=TOL)
                np.testing.assert_allclose(neutral @ sea, sea, atol=TOL)
                self.assertGreater(np.linalg.norm((periodic - hamiltonian) @ neutral), 1)
                w, eigenvectors = np.linalg.eigh(neutral)
                invariant = eigenvectors[:, w > 0.5]
                self.assertEqual(invariant.shape[1], dim)
                energies = np.linalg.eigvalsh(invariant.conj().T @ hamiltonian @ invariant)
                self.assertAlmostEqual(energies[0], e0)
                self.assertAlmostEqual(energies[1] - energies[0], gap)
                self.assertEqual(np.count_nonzero(np.isclose(energies, e0 + gap)), first_dim)
                branch_weights = np.zeros(3)
                for pair, vector in first_shell.items():
                    branch_weights[sum(mode < n for mode in pair)] += np.vdot(vector, neutral @ vector).real
                np.testing.assert_allclose(branch_weights, [chiral_dim, 4, chiral_dim], atol=TOL)

                # Filling just one orbital block transforms by det(V).
                one_block = slater(orbitals[:, [2, 3]], basis)
                np.testing.assert_allclose(neutral @ one_block,
                                           one_block if name == "Q8" else 0, atol=TOL)

    def test_low_weights_by_character_projection(self):
        for name, chiral_dim, first_dim in zip(NAMES, (1, 3), (6, 10)):
            with self.subTest(group=name):
                zero = np.zeros((2, 2))
                w = [np.block([[g, zero], [zero, g.conj()]]) for g in group(name)]
                one_branch = np.mean([wedge_square_character(action) for action in w])
                both_branches = np.mean([wedge_square_character(np.kron(np.eye(2), action))
                                         for action in w])
                self.assertAlmostEqual(one_branch, chiral_dim)
                self.assertAlmostEqual(both_branches, first_dim)

    def test_pointed_charge_control(self):
        # For a 1D charge chi, the reference sea contributes chi**(n/2).
        for order, n, vacuum_dim, chiral_dim, first_dim in (
                (2, 4, 1, 1, 6), (4, 4, 0, 0, 2), (4, 8, 1, 1, 4)):
            with self.subTest(order=order, n=n):
                vacuum_charge = n // 2
                branch = (1, -1)  # Particle and hole charges.
                self.assertEqual(int(vacuum_charge % order == 0), vacuum_dim)
                self.assertEqual(sum((vacuum_charge + sum(pair)) % order == 0
                                     for pair in itertools.combinations(branch, 2)), chiral_dim)
                self.assertEqual(sum((vacuum_charge + sum(pair)) % order == 0
                                     for pair in itertools.combinations(branch * 2, 2)), first_dim)


if __name__ == "__main__":
    unittest.main()
