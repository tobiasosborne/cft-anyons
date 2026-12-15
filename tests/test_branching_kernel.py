"""Finite Fock checks for T10: the doubly constrained chiral kernel through grade two
and the periodic (R) zero-mode obstruction.  Diagnostics only; see research/branching-kernel.md."""

import itertools
import unittest
from fractions import Fraction


def flavours(m, r):
    """Flavour (row alpha, block i, column beta) in a fixed order."""
    return [(a, i, b) for a in range(m) for i, ri in enumerate(r) for b in range(ri)]


def imposed_matrices(m, r):
    """Complexified span of the imposed currents: traceless diagonal row gl(m) (E_ab, a!=b,
    and E_aa - E_a+1,a+1, acting on every column) and the full gl(r_i) of each block."""
    fl = flavours(m, r)
    idx = {x: k for k, x in enumerate(fl)}
    mats = []
    for a in range(m):
        for b in range(m):
            if a == b and a == m - 1:
                continue
            ent = {}
            for (i, ri) in enumerate(r):
                for c in range(ri):
                    ent[(idx[(a, i, c)], idx[(b, i, c)])] = ent.get((idx[(a, i, c)], idx[(b, i, c)]), 0) + 1
                    if a == b:
                        ent[(idx[(a + 1, i, c)], idx[(a + 1, i, c)])] = -1
            mats.append(ent)
    for i, ri in enumerate(r):
        for c in range(ri):
            for d in range(ri):
                mats.append({(idx[(a, i, c)], idx[(a, i, d)]): 1 for a in range(m)})
    return mats


def zero_weight_states(m, r, grade, ramond):
    """Enumerate Cartan-zero states with an integer bit per occupied mode.

    The NS sea fills rows 0,1 of the four levels -3/2,-1/2,1/2,3/2.
    At grade <=2, total neutrality leaves k <= 2 particles and k holes.
    The periodic diagnostic only needs the level of zero modes.
    """
    assert grade in ((0,) if ramond else (0, 1, 2))
    f = m * sum(r)
    if ramond:
        for state in range(1 << f):
            if all((state & mask).bit_count() * 2 == mask.bit_count()
                   for mask in cartan_masks(m, r)):
                yield state
        return

    sea = (1 << (2 * f)) - 1
    for k in range(grade + 1):
        # Each pair costs at least one. At k=2 both have minimal cost.
        offsets = range(f * (grade - k + 1))
        holes = {}
        for indices in itertools.combinations(offsets, k):
            mask = sum(1 << ((1 - i // f) * f + i % f) for i in indices)
            key = (sum(i // f for i in indices), signature(indices, f, r))
            holes.setdefault(key, []).append(mask)
        for indices in itertools.combinations(offsets, k):
            added = sum(1 << (2 * f + i) for i in indices)
            key = (grade - k - sum(i // f for i in indices), signature(indices, f, r))
            for removed in holes.get(key, ()):
                yield (sea ^ removed) | added


def signature(indices, f, r):
    # The ordered slots in each row run through all columns.
    return (tuple(sorted((i % f) // sum(r) for i in indices)),
            tuple(sorted((i % f) % sum(r) for i in indices)))


def cartan_masks(m, r):
    for axis in (0, 1):
        for value in range((m, sum(r))[axis]):
            yield sum(1 << i for i in range(m * sum(r)) if divmod(i, sum(r))[axis] == value)


def current_actions(m, r, grade, ramond):
    """Yield the nontrivial shifts as lists of (removal, insertion, sign mask, entry)."""
    f = m * sum(r)
    for matrix in imposed_matrices(m, r):
        for shift in range(grade + 1):
            if not shift and all(i == j for i, j in matrix):
                continue  # These zero modes already selected the basis.
            action = []
            for (i, j), entry in matrix.items():
                for level in range(shift, 1 if ramond else 4):
                    x, y = i + f * (level - shift), j + f * level
                    # CAR sign is the parity strictly between the two levels.
                    between = (1 << max(x, y)) - (1 << (min(x, y) + 1))
                    action.append((1 << y, 1 << x, between, entry))
            yield action


def kernel_dimension(m, r, grade, ramond=False):
    """Rank the columns of the stacked current map by exact sparse elimination."""
    actions = list(current_actions(m, r, grade, ramond))
    pivots = {}
    nullity = 0
    for state in zero_weight_states(m, r, grade, ramond):
        col = {}
        for index, terms in enumerate(actions):
            for src, dst, between, entry in terms:
                if state & src and not state & dst:
                    row = (index, state ^ src ^ dst)
                    sign = -1 if (state & between).bit_count() % 2 else 1
                    col[row] = col.get(row, 0) + sign * entry
        col = {key: Fraction(v) for key, v in col.items() if v}
        while col:
            row = min(col)
            factor = col[row]
            if row not in pivots:
                pivots[row] = {k: v / factor for k, v in col.items()}
                break
            for key, value in pivots[row].items():
                rem = col.get(key, 0) - factor * value
                if rem:
                    col[key] = rem
                else:
                    col.pop(key, None)
        else:
            nullity += 1
    return nullity


def cartan_passes(m, r):
    """T4-type test: an m x R matrix of half-odd charges with zero row and column sums exists."""
    return m % 2 == 0 and sum(r) % 2 == 0


class BranchingKernel(unittest.TestCase):

    def test_grade_one_empty(self):
        for m, r in [(2, (1, 2)), (2, (1, 1)), (3, (1, 1))]:
            self.assertEqual(kernel_dimension(m, r, 1), 0)

    def test_grade_two_pair_count(self):
        # predicted s(s-1)/2
        self.assertEqual(kernel_dimension(2, (1, 2), 2), 1)
        self.assertEqual(kernel_dimension(2, (1, 1), 2), 1)
        self.assertEqual(kernel_dimension(2, (1, 1, 1), 2), 3)
        self.assertEqual(kernel_dimension(3, (1, 2), 2), 1)

    def test_half_e8_all_21_flavours(self):
        self.assertEqual(kernel_dimension(3, (1, 3, 3), 1), 0)
        self.assertEqual(kernel_dimension(3, (1, 3, 3), 2), 3)

    def test_single_block_trivial(self):
        self.assertEqual(kernel_dimension(2, (1,), 2), 0)

    def test_cartan_criterion(self):
        self.assertFalse(cartan_passes(2, (1, 2)))   # Fibonacci
        self.assertFalse(cartan_passes(3, (1, 3, 3)))  # half-E8
        self.assertTrue(cartan_passes(2, (1, 1)))

    def test_periodic_ground_survives_for_2_11(self):
        self.assertEqual(kernel_dimension(2, (1, 1), 0, ramond=True), 1)

    def test_periodic_excluded_when_odd(self):
        for m, r in [(2, (1, 2)), (3, (1, 1))]:
            self.assertEqual(kernel_dimension(m, r, 0, ramond=True), 0)


if __name__ == "__main__":
    unittest.main()
