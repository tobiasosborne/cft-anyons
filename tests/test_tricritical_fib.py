"""Finite checks for the native Fibonacci slots and current constraints of T4."""

import itertools
import math
import unittest
from collections import defaultdict
from fractions import Fraction

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None


UNIT, TAU = 0, 1
FUSE_TAU = ((TAU,), (UNIT, TAU))
PHI = (1 + math.sqrt(5)) / 2
TOL = 1e-10


def fusion_paths(length):
    paths = [(UNIT,)]
    for _ in range(length):
        paths = [(*path, target) for path in paths for target in FUSE_TAU[path[-1]]]
    return paths


def transfer_paths():
    paths = fusion_paths(4)
    left = [path for path in paths if path[-1] == UNIT]
    right = [path for penultimate in (TAU, UNIT) for path in paths
             if path[-2:] == (penultimate, TAU)]
    return left, right


def cyclic_bend(particles):
    """Right bend on neutral left-comb fusion paths in the real Fibonacci gauge."""
    paths = [path for path in fusion_paths(particles) if path[-1] == UNIT]
    f_move = np.array([[1 / PHI, 1 / math.sqrt(PHI)], [1 / math.sqrt(PHI), -1 / PHI]])
    bend = np.ones((len(paths), len(paths)))
    for row, new in enumerate(paths):
        for col, old in enumerate(paths):
            # Bend the last tau of the total-unit pair to the front, then move it
            # through the nested left comb. The only nonscalar F move has all
            # three inputs and the output equal to tau.
            for k in range(particles - 1, 1, -1):
                prefix = old[k - 1]
                if new[k] not in FUSE_TAU[prefix] or new[k + 1] not in FUSE_TAU[old[k]]:
                    bend[row, col] = 0
                    break
                if prefix == new[k + 1] == TAU:
                    bend[row, col] *= f_move[new[k], old[k]]
    return paths, bend


def shift_wedge(positions, shift, slots, gamma):
    turns, moved = zip(*(divmod(site + shift, slots) for site in positions))
    inversions = sum(a > b for a, b in itertools.combinations(moved, 2))
    return tuple(sorted(moved)), (-1) ** inversions * gamma ** sum(turns)


def majority_square(angle, branch, degree):
    probability = (1 + branch * math.sin(angle)) / 2
    return sum(math.comb(degree, j) * probability ** j * (1 - probability) ** (degree - j)
               for j in range(degree // 2 + 1, degree + 1)) ** 2


def relative_charges(flips, branch):
    totals = [sum(bool(flips & (1 << flavour)) for flavour in group)
              for group in ((0, 1, 3, 4), (2, 5), (0, 1, 2), (3, 4, 5))]
    z, w, up, down = (-branch * value for value in totals)
    # The spin difference is in units of 1/sqrt(2).
    return z + 2 * branch, w + branch, up - down


def integer_currents():
    """Root directions, Cartan directions and numbers span the eight complexified currents."""
    spin_raise = [(c, c + 3, 1) for c in range(3)]
    colour_raise = [(s, s + 1, 1) for s in (0, 3)]
    diagonal_values = ((1, 1, 1, -1, -1, -1), (1, -1, 0, 1, -1, 0),
                       (1, 1, 0, 1, 1, 0), (0, 0, 1, 0, 0, 1))
    return ([spin_raise, [(j, i, a) for i, j, a in spin_raise],
             colour_raise, [(j, i, a) for i, j, a in colour_raise]]
            + [[(i, i, a) for i, a in enumerate(values) if a] for values in diagonal_values])


def grade_two_current_rows():
    """Sparse integer current constraints at chiral NS energy 2 and zero number charges."""
    momenta = (-3, -1, 1, 3)  # Twice the half-integer chiral momenta.
    vacuum = (1 << 12) - 1
    words = []
    for count in (2, 4):
        for flips in itertools.combinations(range(24), count):
            if sum(abs(momenta[i // 6]) for i in flips) != 4:
                continue
            charges = [sum((1 if i >= 12 else -1) for i in flips
                           if (i % 3 == 2) == last_colour) for last_colour in (False, True)]
            if charges == [0, 0]:
                words.append(vacuum ^ sum(1 << i for i in flips))

    rows = defaultdict(lambda: defaultdict(int))
    # Higher positive currents lower energy below zero. The window contains
    # every possible flip of a zero-charge word at this energy. A lowering
    # mode with an endpoint outside it meets an empty source or a filled target.
    for mode in (0, 1, 2):
        for direction, entries in enumerate(integer_currents()):
            for k, t in enumerate(momenta):
                if t - 2 * mode not in momenta:
                    continue
                target_k = momenta.index(t - 2 * mode)
                for i, j, coefficient in entries:
                    target, source = 6 * target_k + i, 6 * k + j
                    bit = 1 << source
                    for column, word in enumerate(words):
                        if target == source:
                            sign = int(bool(word & bit)) - int(bool(vacuum & bit))
                            if sign:
                                rows[mode, direction, word][column] += coefficient * sign
                        elif word & bit and not word & (1 << target):
                            low, high = sorted((source, target))
                            between = (1 << high) - (1 << (low + 1))
                            sign = (-1) ** (word & between).bit_count()
                            moved = word ^ bit ^ (1 << target)
                            rows[mode, direction, moved][column] += coefficient * sign
    return len(words), rows.values()


def rational_rank(rows):
    pivots = {}
    for entries in rows:
        row = {i: Fraction(value) for i, value in entries.items() if value}
        while row:
            first = min(row)
            coefficient = row[first]
            if first not in pivots:
                pivots[first] = {i: a / coefficient for i, a in row.items()}
                break
            for i, value in pivots[first].items():
                reduced = row.get(i, 0) - coefficient * value
                if reduced:
                    row[i] = reduced
                else:
                    row.pop(i, None)
    return len(pivots)


class FibonacciDiscreteTests(unittest.TestCase):
    def test_native_fusion_multiplicities(self):
        for length, expected in ((2, (1, 1)), (3, (1, 2)), (4, (2, 3))):
            paths = fusion_paths(length)
            self.assertEqual(tuple(sum(path[-1] == total for path in paths)
                                   for total in (UNIT, TAU)), expected)
        left, right = transfer_paths()
        self.assertEqual((len(left), len(right)), (2, 3))
        self.assertEqual([path[-2] for path in right], [TAU, TAU, UNIT])
        for charge in (UNIT, TAU):
            prefixes = {path[:-1] for path in right if path[-2] == charge}
            self.assertEqual(prefixes, {path for path in fusion_paths(3) if path[-1] == charge})
        self.assertEqual(len(left) * len(right), 6)

    def test_even_periodic_zero_modes_need_both_numbers_and_spin(self):
        tests_when_omitted = [0, 0, 0]
        even_words = 0
        for plus, minus in itertools.product(range(1 << 6), repeat=2):
            if (plus.bit_count() + minus.bit_count()) % 2:
                continue
            even_words += 1
            right, left = relative_charges(plus, 1), relative_charges(minus, -1)
            self.assertGreaterEqual(max(map(abs, right)), 1)
            self.assertGreaterEqual(max(map(abs, left)), 1)
            for omitted in range(3):
                if all(right[i] == left[i] == 0 for i in range(3) if i != omitted):
                    tests_when_omitted[omitted] += 1
        self.assertEqual(even_words, 2048)
        self.assertTrue(all(count > 0 for count in tests_when_omitted))

    def test_periodic_number_offsets_from_filtered_seas(self):
        degree = 7  # Small finite diagnostic, independent of the asymptotic radius.
        for n in (32, 96):
            for branch in (-1, 1):
                theta = 2 * math.pi / n

                def filled_sum(offset):
                    return sum(majority_square(theta * (j + offset), branch, degree)
                               for j in range(-n // 4 + 1, n // 4 + 1))

                difference = filled_sum(0) - filled_sum(-0.5)
                for multiplicity, expected in ((4, 2 * branch), (2, branch)):
                    self.assertAlmostEqual(multiplicity * difference, expected, places=10)

    def test_exact_ns_chiral_grade_two(self):
        dimension, rows = grade_two_current_rows()
        self.assertEqual(dimension, 141)
        self.assertEqual(rational_rank(rows), dimension - 1)


@unittest.skipIf(np is None, "NumPy not installed")
class FibonacciMatrixTests(unittest.TestCase):
    def test_spin_and_colour_from_path_actions(self):
        left, right = transfer_paths()
        pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]) / math.sqrt(2)
        prefixes = {charge: [path[:-1] for path in right if path[-2] == charge]
                    for charge in (UNIT, TAU)}

        def left_action(matrix):
            return np.kron(matrix, np.eye(len(right)))

        def right_action(blocks):
            matrix = np.zeros((len(right), len(right)), dtype=complex)
            for i, source in enumerate(right):
                for j, target in enumerate(right):
                    charge = source[-2]
                    if charge == target[-2]:
                        index = prefixes[charge]
                        matrix[i, j] = blocks[charge][index.index(source[:-1]), index.index(target[:-1])]
            return np.kron(np.eye(len(left)), matrix.T)

        spin = [left_action(matrix) for matrix in pauli]
        # Precomposition is transposed on the path dual. Choose the transposed
        # input triplet so that the resulting colour triplet has standard orientation.
        colour = [right_action({TAU: matrix.T, UNIT: np.zeros((1, 1))}) for matrix in pauli]
        numbers = [right_action({TAU: a * np.eye(2), UNIT: b * np.eye(1)}) for a, b in ((1, 0), (0, 1))]
        directions = spin + colour + numbers
        for matrix in directions:
            np.testing.assert_allclose(matrix, matrix.conj().T, atol=TOL)
        gram = [[np.trace(a @ b) for b in directions] for a in directions]
        np.testing.assert_allclose(gram, np.diag([3, 3, 3, 2, 2, 2, 4, 2]), atol=TOL)
        np.testing.assert_allclose(sum(numbers), left_action(np.eye(len(left))), atol=TOL)
        for a, b in itertools.product(spin, colour + numbers):
            np.testing.assert_allclose(a @ b, b @ a, atol=TOL)
        for triplet in (spin, colour):
            for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
                np.testing.assert_allclose(triplet[a] @ triplet[b] - triplet[b] @ triplet[a],
                                           1j * math.sqrt(2) * triplet[c], atol=TOL)

    def test_neutral_cyclic_triple_penalty(self):
        # Closing the tau output of the first three leaves against a fourth
        # tau identifies its two-dimensional path space with the neutral one.
        paths, bend = cyclic_bend(4)
        cup = np.diag([path[2] == UNIT for path in paths])
        np.testing.assert_allclose(np.linalg.eigvalsh(cup + bend @ cup @ bend.T),
                                   [1 - 1 / PHI, 1 + 1 / PHI], atol=TOL)
        for particles in (5, 6, 8, 10):
            with self.subTest(particles=particles):
                paths, bend = cyclic_bend(particles)
                identity = np.eye(len(paths))
                np.testing.assert_allclose(bend.T @ bend, identity, atol=TOL)
                np.testing.assert_allclose(np.linalg.matrix_power(bend, particles), identity, atol=TOL)
                # The two cup positions span the two tau copies of tau**3.
                # The remaining unit channel is the q3 projection.
                projector = np.diag([path[3] == UNIT for path in paths])
                penalty = np.zeros_like(bend)
                for _ in range(particles):
                    penalty += projector
                    projector = bend @ projector @ bend.T
                values = np.linalg.eigvalsh(penalty)
                zeros = 0 if particles % 2 else 2
                np.testing.assert_allclose(values[:zeros], 0, atol=TOL)
                self.assertGreater(values[zeros], 0.4)

    def test_six_slot_cell_seam_on_a_nonreal_fibonacci_bend(self):
        _, bend = cyclic_bend(6)
        eigenvalues = np.linalg.eigvals(bend)
        mode = complex(-0.5, math.sqrt(3) / 2)
        self.assertLess(min(abs(eigenvalues - mode)), TOL)
        gamma = -mode  # Even occupation p=6.
        slots = 24
        for wraps in (0, 1, 2, 5, 6):
            occupied = (*range(6 - wraps), *range(slots - wraps, slots))
            shifted, phase = shift_wedge(occupied, 6, slots, gamma)
            self.assertEqual(shifted, tuple(sorted((site + 6) % slots for site in occupied)))
            self.assertAlmostEqual(phase, mode ** wraps)
            single, accumulated = occupied, 1
            for _ in range(6):
                single, factor = shift_wedge(single, 1, slots, gamma)
                accumulated *= factor
            self.assertEqual(single, shifted)
            self.assertAlmostEqual(accumulated, phase)
        occupied = (0, 1, 2, 3, 4, slots - 1)
        self.assertGreater(abs(shift_wedge(occupied, 6, slots, gamma.conjugate())[1] - mode), 1)


if __name__ == "__main__":
    unittest.main()
